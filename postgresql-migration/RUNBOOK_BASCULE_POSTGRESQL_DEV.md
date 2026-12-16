# Runbook — bascule du VPS dev (services SFD) de SQL Server vers PostgreSQL

Statut : **préparé, NON exécuté**. Aucune commande de ce document n'a été lancée sur le VPS. Aucun secret n'y figure : les mots de passe
sont saisis au moment de l'exécution ou générés sur le VPS dans un fichier `chmod 600` hors dépôt.

## 0. État constaté (lecture seule)
- VPS dev (hôte : `VPS_HOST` de `~/.jenkins-vps.env`, jamais écrit dans ce dépôt public). Conteneurs applicatifs `sfd-<service>-dev` (21 services + `sfd-angular-dev`, `sfd-angular-monolith-dev`, portails Angular), réseau `dev-network`.
- SQL Server : conteneur `sql-server-dev` (2019), réseau `dev-network`, données `/home/ubuntu/pierre/sqlserver/sql-server` (volume hôte). **Il n'est jamais arrêté ni modifié.**
- PostgreSQL : un conteneur `pg_container` (postgres:15.2, port 5432) + `pgadmin4_container` **existent déjà** sur le VPS (réseau `postgres_default`, données `/home/ubuntu/pierre/postgres/data/postgresql`). Il n'y a donc **rien à installer** : on y crée un rôle applicatif et la base `sfd`, et on le rattache à `dev-network`.
- Le moteur d'un service est choisi par `DATABASE_URL` (le dialecte Hibernate est détecté, les `application-dev.yml` ont pour défaut SQL Server). Les Jenkinsfiles ne fixent pas la base ; le déploiement fait `docker run` avec `springEnv` + `--network dev-network`.
- Le backend du monolithe n'apparaît pas parmi les conteneurs en marche (seul `sfd-angular-monolith-dev:49-SNAPSHOT`, ancien).

## 1. Conditions d'entrée (toutes obligatoires)
1. Libs publiées : `security-oauth2` **3.11.1** (corrige `users.enabled bit` : sans cela aucune connexion sur PostgreSQL), `notification-api`, `chat-api` ; poms des services alignés (agora 3.7.0 → 3.11.1) ; builds Jenkins + Sonar verts.
2. P4 + 4 renommages d'index (`rh`, `suivi-evaluation`, `epargne`, `client`) + monolithe poussés, builds verts.
3. **Recette P7 verte en local** (voir §6).
4. Fenêtre de bascule validée par l'utilisateur ; aucune démo en cours.

## 2. Séquence (chaque étape : ce qu'elle fait / ce qu'elle risque / comment annuler)
Tous les scripts sont dans `scripts/`, en **simulation par défaut** (`--apply` pour agir), idempotents, et n'affichent jamais de secret.

| # | Commande (depuis le VPS) | Effet | Destructif ? | Annulation |
|---|---|---|---|---|
| 0 | `./scripts/00-preflight.sh` | contrôles en lecture seule (docker, conteneurs, réseau, ≥ 20 Go) | non | — |
| 1 | `SQLSERVER_SA_PASSWORD=… ./scripts/01-backup-sqlserver.sh` | `BACKUP DATABASE sfd` (COMPRESSION, CHECKSUM) + `RESTORE VERIFYONLY` + copie hors conteneur dans `/opt/sfd/backups/pre-pg/<horodatage>/` + SHA256 | non (crée des fichiers) | supprimer le dossier |
| 2 | `PG_ADMIN_PASSWORD=… ./scripts/02-prepare-postgres.sh` puis `… --apply` | rattache `pg_container` à `dev-network`, crée le rôle `sfd_app` et la base `sfd`, écrit `/opt/sfd/env/sfd-pg-dev.env` (600) | non (additif) | `DROP DATABASE sfd; DROP ROLE sfd_app; docker network disconnect dev-network pg_container` |
| 3 | `./scripts/03-switch-services-to-postgres.sh` puis `… --apply` | **première action intrusive** : pour chaque service, sauvegarde sa configuration d'exécution, arrête l'ancien conteneur, le renomme `<nom>-old`, lance le nouveau (même image, mêmes ports/volumes/réseau/limites) avec l'environnement PostgreSQL, attend `/actuator/health` = UP puis supprime l'ancien. Ordre : commun, compta, client, épargne, crédit, caisse, puis le reste. Arrêt au premier échec ; si le lancement échoue l'ancien conteneur est restauré | oui (recrée les conteneurs ; **aucune donnée supprimée**) | `./scripts/99-rollback.sh --apply` |
| 4 | `./scripts/04-verify.sh` | santé de chaque service et moteur utilisé (lecture seule) | non | — |
| 5 | Setup de la nouvelle institution (§6) | création des données de référence dans PostgreSQL | additif | recréer la base `sfd` (script de reset PG) |
| 6 | Persistance Jenkins (§5) | évite qu'un prochain déploiement Jenkins ne ré-aiguille un service vers SQL Server | oui (config CI) | revert du commit |

Notes :
- Durée estimée de l'étape 3 : ~21 services × 1–2 min (création du schéma au premier démarrage), **commun d'abord** (il crée `pays`, `institution`… et le démarrage concurrent des autres services pouvait provoquer des courses de création).
- `ddl-auto: update` crée le schéma ; les créations d'index en doublon (noms globaux sous PostgreSQL) ont été supprimées par les renommages ; le test de garde `EntityIndexNamesUniqueTest` du monolithe l'empêche de revenir.
- Rien n'est migré depuis SQL Server : la base PostgreSQL démarre **vide** (décision utilisateur). Les anciennes données restent dans SQL Server pour comparaison.

## 3. Retour arrière
`./scripts/99-rollback.sh --apply` recrée chaque conteneur depuis la configuration enregistrée à l'étape 3 (donc **sans** l'environnement PostgreSQL : retour aux valeurs par défaut `application-dev.yml`, c'est-à-dire SQL Server). SQL Server n'ayant jamais été arrêté, aucune restauration de données n'est nécessaire. La sauvegarde `.bak` n'est un filet que si SQL Server lui-même était endommagé (`RESTORE DATABASE … FROM DISK`). Le monolithe n'est pas concerné (il reste sur SQL Server avec ses données).

## 4. Garde-fous
- Un seul service à la fois, arrêt au premier échec, ancien conteneur conservé (`-old`) tant que le nouveau n'est pas sain.
- Aucun `rm`/`stop` sur `sql-server-dev`, `pg_container`, volumes ou répertoires de données.
- Mots de passe : saisis à l'exécution (`SQLSERVER_SA_PASSWORD`, `PG_ADMIN_PASSWORD`) ou générés (rôle applicatif) ; fichiers en `chmod 600` sous `/opt/sfd/env/` ; jamais dans git, journaux ou réponses.
- Les scripts ont été testés sur un conteneur factice local : sauvegarde de configuration, recréation avec surcharge d'environnement sans doublon de clé, rollback, garde-fou sur configuration absente, restauration de l'ancien conteneur en cas d'échec de lancement.

## 5. Persistance côté Jenkins (en place)
Sans cette étape, le prochain build d'un service redéploie avec les valeurs par défaut du Jenkinsfile (SQL Server) et annule la bascule.
- **Mise en œuvre** : `jenkins-blueprints` (`DockerUtils.runContainer`) ajoute `--env-file /opt/sfd/env/sfd-pg-dev.env` pour les conteneurs `sfd-*-dev` des jobs `Nexora/*` (hors monolithe, hors angular) et retire du `docker run` les `DATABASE_*` / `SPRING_DATASOURCE_*` du Jenkinsfile (un `-e` l'emporterait sur `--env-file`). Aucun secret dans git.
- **Piège constaté le 2026-10-09** : les builds s'exécutent sur `vps-agent` (hôte du VPS, utilisateur `ubuntu`), PAS dans le conteneur Jenkins. Le client `docker` lit `--env-file` sur l'agent : le fichier doit donc être au chemin **hôte** `/opt/sfd/env/sfd-pg-dev.env` (600, propriétaire `ubuntu`). Une première version pointait `/var/jenkins_home/sfd-pg-dev.env` (jenkins_home du contrôleur, invisible de l'agent) : le garde `test -f` sautait en silence et caisse, client et épargne ont été redéployés sur SQL Server. Le blueprint affiche maintenant `ATTENTION` si le fichier est absent. `scripts/05-install-jenkins-env.sh` (copie dans jenkins_home) est **obsolète**.
- **Contrôle après chaque déploiement d'un service** : `/actuator/health` doit contenir `"database":"PostgreSQL"` (le health global `UP` ne le prouve pas) ; `scripts/04-verify.sh` ne contrôle que `UP`.
- Test hors Jenkins : `test/DockerUtilsDatabaseEnvFileTest.groovy` (jenkins-blueprints), Groovy 4 + picocli, voir l'en-tête du fichier.

## 6. Recette « institution vierge » (P7) — à dérouler d'abord en local, puis sur le VPS
1. Base vide (`sfd` PostgreSQL) ; démarrer commun puis les autres services (ou `./dev.sh start <module>`).
2. Navigateur : assistant de démarrage → Institution, pays/zones, devises, agences, administrateur et rôles, plan comptable + schémas comptables, paramétrage des modules (`Setup*Loader`).
3. e2e : connexion, puis une opération par module central (client, épargne, crédit, caisse, comptabilité).
4. Reset de démo : `scripts/reset-database-pg.sh` (dropdb/createdb avec sauvegarde `pg_dump`) puis ressaisie de la démo IFOD.
Le compte initial est celui du setup ; ne jamais écrire son mot de passe dans le dépôt.

## 7. Monolithe
Reste sur SQL Server **avec ses données** (option B de l'utilisateur) : voir `monolithe-sqlserver-donnees-existantes.md` pour le nettoyage facultatif des CHECK d'enum existants (non exécuté sans accord). Il démarre sur PostgreSQL en changeant seulement `DATABASE_URL/USER/PASSWORD/DRIVER`.

## 8. Retour d'expérience de la bascule du 2026-10-09 (VPS dev)
- Étapes 0-2 : préflight 5/5 OK ; sauvegarde `sfd` (15 090 pages, valide) dans `/opt/sfd/backups/pre-pg/20261009-000105/` ; PostgreSQL préparé (`pg_container` rattaché à `dev-network`, rôle `sfd_app`, base `sfd`).
- **Saturation des connexions PostgreSQL** : `max_connections = 100` (partagé avec sonar, n8n…) ; 21 services × pool Hikari par défaut (20 max / 5 inactifs) ont saturé le serveur (`remaining connection slots are reserved…`) et fait échouer workflow puis commun. Correctif : `SPRING_DATASOURCE_HIKARI_MAXIMUM_POOL_SIZE=3` et `SPRING_DATASOURCE_HIKARI_MINIMUM_IDLE=1` dans `/opt/sfd/env/sfd-pg-dev.env` (écrits désormais par `02-prepare-postgres.sh`). Après bascule : 31 connexions sur `sfd`, 58 au total sur 100.
- **max_connections relevé à 300** (2026-10-09, décision utilisateur) : `ALTER SYSTEM SET max_connections=300` + `docker restart pg_container` (coupure brève sonar/services ; 21 services UP et sonar UP ensuite). État précédent : 100 (défaut, `postgresql.auto.conf` vide) ; retour arrière : `ALTER SYSTEM RESET max_connections` puis restart. Les pools Hikari restent plafonnés à 3 (marge). Attention : `pg_container` est limité à 512 Mo de mémoire (VPS : 32 Go, ~5 Go disponibles) ; surveiller si l'usage réel dépasse une centaine de connexions.
- **Défaut du script 03 corrigé** : l'arrêt au premier échec n'était pas effectif (`cmd && autre` n'arrête pas `set -e`) ; deux passes se sont chevauchées. Désormais : arrêt réel (`ARRÊT: …`), verrou `flock` (`/tmp/sfd-pg-switch.lock`), nettoyage des conteneurs `-old` résiduels. En cas de saturation : arrêter d'abord les services (libère les connexions) puis relancer 03.
- Résultat : 21/21 services UP sur PostgreSQL (482 tables dans `sfd`), SQL Server non interrompu.
- **Monolithe sur SQL Server** (base `sfd` restaurée, conteneur `sql-server-dev` 2019) : 3 colonnes `NOT NULL` sans défaut que Hibernate ne pouvait pas ajouter sur des tables remplies (`depot_collecteur.date_operation`, `ecriture_en_attente_contrepartie.version`, `famille_article.ordre`) ont été ajoutées à la main (sauvegarde avant). Le wizard se relançait parce que les lectures publiques de référentiels (`/api/preference/institutions/**`…) répondaient 401 (chaîne de sécurité équivalente à `ReferenceDataSecurityConfig` absente du monolithe, corrigée).
- **Collision de ressources classpath dans le monolithe** : épargne, caisse et client publiaient le même chemin `config/accounting-schemas/{org}/{norme}/schema-comptable-systeme.yml` avec des structures différentes ; un seul gagnait et le démarrage échouait après « Started » dès qu'une institution existait. Chaque module a désormais `config/accounting-schemas-<module>/`. Règle : un chemin de ressource classpath doit être propre au module.
- **Préfixes et websockets du monolithe** : `MonolithWebConfig` préfixe les contrôleurs par package (`/api/agora`, `/api/chat` ajoutés) ; les `WebSocketConfig` des services (packages `config`, exclus du scan) ne sont pas repris : `MonolithWebSocketConfig` déclare `/api/workflow/ws`, `/api/chat/ws`, `/api/chat/ws-native`, avec contrôle JWT sur la trame STOMP `CONNECT` (le front envoie `Authorization: Bearer` dans `connectHeaders`) et `nginx-monolith.conf` proxifie `Upgrade`/`Connection`. Les microservices n'ont aucun contrôle STOMP (identique avant) : limite connue.
- **Hot patch d'un conteneur** (à éviter, volatil) : jar éclaté sous `/application/BOOT-INF/{lib,classes}` ; archiver avec `COPYFILE_DISABLE=1` et supprimer les `._*` (sinon ASM échoue au démarrage).

## 9. `pg_container` du VPS : `/dev/shm` à 1 Go (2026-10-20, décision utilisateur)
Constat : `pg_container` (compose `/home/ubuntu/pierre/postgres/docker-compose.yml`, projet `postgres`, service `db`) tournait avec `/dev/shm` = 64 Mo et `--memory 512m` (posé par `docker update`, absent du compose). Les imports/annulations de migration en volume échouent alors (« could not resize shared memory segment »). Bases hébergées : `sfd` (21 services `sfd-*-dev`, rôle `sfd_app`), `sonar` (SonarQube, réseau `postgres_default`), `n8n`, `test_db`.

Procédure (conteneur partagé : sonar et les 21 services perdent la base pendant l'opération) :
1. Fenêtre : aucun build Jenkins (`/computer/api/json` busyExecutors=0, file vide) ni lot de migration en cours.
2. Inventaire : `docker inspect pg_container` → `/opt/sfd/backups/pg-shm/<ts>/inspect.json` (bind `/home/ubuntu/pierre/postgres/data/postgresql`, port 5432, réseaux `postgres_default` (alias `db`) + `dev-network`, `restart=always`).
3. Arrêter les services connectés à `sfd` (adresses de `pg_stat_activity` → noms sur `dev-network`) **avant** la sauvegarde finale : sinon les écritures entre sauvegarde et restauration sont perdues et les comptages divergent.
4. Sauvegarde dans le même répertoire : `pg_dump -Fc` de chaque base, `pg_dumpall --globals-only`, contrôle `pg_restore --list`, `count(*)` des 30 plus grosses tables de `sfd` → `avant.txt`.
5. Mémoire : relever la limite à 2 Go (`free -m` : ~5,8 Go disponibles le 2026-10-20) ; `--memory-swap` = limite + 512 Mo comme avant.
6. `docker stop pg_container && docker rename pg_container pg_container_old` (pas de `rm` avant validation), puis `docker run -d --name pg_container --restart always --shm-size 1g --memory 2g --memory-swap 2560m --network postgres_default --network-alias db -p 5432:5432 -v /home/ubuntu/pierre/postgres/data/postgresql:/var/lib/postgresql/data --env-file <env extrait de inspect.json, 0600> postgres:15.2` puis `docker network connect dev-network pg_container`.
7. Vérifier : `df -h /dev/shm` = 1,0G dans le conteneur, `SHOW max_connections` = 300 (persisté par `ALTER SYSTEM` dans le répertoire de données), `count(*)` identiques.
8. Restauration de `sfd` : `DROP DATABASE sfd` / `CREATE DATABASE sfd OWNER sfd_app`, `pg_restore -d sfd` de la sauvegarde finale, `count(*)` = `avant.txt`, redémarrer les services arrêtés, `/actuator/health` UP avec `"database":"PostgreSQL"`, SonarQube UP.
9. Validation → `docker rm pg_container_old` ; échec → `docker rm -f pg_container && docker rename pg_container_old pg_container && docker start pg_container`.

Compose du VPS (`/home/ubuntu/pierre/postgres/docker-compose.yml`, contient des secrets, non versionné) : aligner le service `db` sur le conteneur, sans le relancer.
1. Sauvegarde horodatée du fichier dans le répertoire de sauvegarde (`docker-compose.yml.<ts>.bak`, 0600).
2. Service `db` : `shm_size: 1gb`, `mem_limit: 2g`, et `networks: [default, dev-network]` ; en fin de fichier `networks: { dev-network: { external: true } }`. Sans `dev-network`, un `docker compose up` couperait les 21 services `sfd-*-dev` (rattachement fait à la main en 2026-10-09).
3. `docker compose config` doit sortir en 0 ; comparer avec `docker inspect pg_container` (bind, port 5432, réseaux `postgres_default` + `dev-network`, shm, mémoire).
4. Ne pas relancer : le conteneur actuel a été créé par `docker run` (sans labels compose) ; un `docker compose up` échoue tant qu'il existe (nom pris). Pour revenir sous compose : fenêtre de maintenance, `docker stop pg_container && docker rename pg_container pg_container_old`, `docker compose up -d db`, vérifications du point 7 ci-dessus, puis `docker rm pg_container_old`.
Écart toléré : `memory-swap` non fixé par compose (défaut Docker = 2 × `mem_limit`, contre 2560m posé par `docker run`).
Référence versionnée sans secret : `docker-compose.postgres.yml` de ce répertoire (`shm_size`, `mem_limit`).


Résultat du 2026-10-20 (≈ 05:00 VPS) : sauvegarde `/opt/sfd/backups/pg-shm/20261020-044947/` (`sfd-final.dump` pris services arrêtés) ; nouveau conteneur `/dev/shm` = 1,0G, limite 2 Go, `max_connections` = 300 ; `sfd` restaurée avec `pg_restore -C` (propriétaire, encodage, collation identiques) ; comptages des 30 plus grosses tables + nombre de tables identiques avant/après ; 21/21 services UP avec `"database":"PostgreSQL"` ; SonarQube reconnecté seul (santé GREEN) ; `pg_container_old` supprimé. Coupure ≈ 8 min.
