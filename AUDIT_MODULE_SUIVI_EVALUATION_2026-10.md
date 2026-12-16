# Audit module Suivi & Évaluation — octobre 2026

Test complet navigateur (menus, formulaires, rapports, i18n, intégrations) + correction des bugs trouvés + fermeture des 3 écarts business identifiés en amont (comptabilisation, gardes de statut, cycle Collecte). Conduit en deux passes : exploration/correction initiale (2026-10-10 → 2026-10-13), puis "corrige tout ce qui n'est pas traité" (2026-10-13).

## Cartographie

**Backend** `sfd-suivi-evaluation-service` (port 4608, `/api/suivi-evaluation`) : `Programme`, `Projet`/`Composante`/`Activite`, `CadreLogique`, `Indicateur`/`CibleIndicateur`, `Collecte`/`Frequence`/`Source`, `PlanTravailBudgetAnnuel`/`LignePTBA`/`BudgetAnnuelProjet`, `JalonProjet`/`TacheProjet`, `DecaissementProjet`, `ConventionBailleur`, `Beneficiaire`/`VisiteBeneficiaire`, `Zone`, `RisqueProjet`.

**Frontend** `sfd-angular/features/suivi-evaluation` : Tableau de bord, Programmes, Projets (11 onglets détail), Indicateurs, Bénéficiaires (+ QR code), Collecte de données, Rapports (15 rapports en hub accordéon + 3 pages dédiées), Cartographie, Paramétrage (Zones, Composantes, Paramètres généraux, Comptabilisation), Toutes les activités.

## Bugs trouvés et corrigés (17)

### Création/validation (400/500)
1. Indicateur — champs DTO non alignés avec le formulaire → 400.
2. Bénéficiaire — idem → 400.
3. Collecte — DTO manquant `code`/`periode` + `actif` NOT NULL → 400 puis 500.
4. **`actif` NOT NULL systémique** (découvert en 2e passe) — même classe de bug que #3, présente sur **9 autres entités** (Composante, Zone, Fréquence, Source, Indicateur, Activité, Programme, Projet, CadreLogique, Bénéficiaire, DecaissementProjet) : MapStruct `dtoToEntity` écrasait `actif` à `null` sur chaque `create()`. Corrigé partout avec `if (e.getActif() == null) e.setActif(true);`.
5. Composante — code > 20 caractères provoquait une 500 ("Database error occurred") au lieu d'une 400 propre (`@Size(max=20)` manquant sur le DTO, répliqué sur les 11 DTOs concernés).

### Écrans orphelins (composants existants, jamais câblés)
6-9. Onglets Cadre logique, Conventions, Risques, Budget annuel absents de `projet-detail` (`standalone:false` + absent de la liste d'onglets) → écrans morts, invisibles depuis l'UI.

### Gardes métier manquantes
10. Aucune entité n'avait de garde de transition de statut — un PATCH acceptait n'importe quelle valeur. Ajout de `StatutXxx` enums (pattern `StatutDossierCredit` répliqué) + `transitionnerVers()` sur 7 entités (Collecte, DecaissementProjet, PTBA, Programme, Projet, Activite, Beneficiaire), mappé en 409 côté HTTP.
11. Le PUT générique (`update()`) contournait ces gardes via MapStruct (`statut` modifiable en PUT direct) → ajout de `@Mapping(target="statut", ignore=true)` sur les 4 `entityUpdater` concernés + contrôle dédié "Changer le statut" sur les fiches détail Programme/Projet.
12. Cycle Collecte documenté BROUILLON→SOUMIS→VALIDE n'avait pas d'étape SOUMIS implémentée (endpoint, UI) → ajoutée (`PATCH /collectes/{id}/soumettre` + bouton UI).
13. PTBA — rejet manquant (soumettre/approuver existaient, pas rejeter) → ajouté avec motif.

### Données et rendu
14. QR code bénéficiaire jamais affiché — `<img [src]>` brut sur endpoint protégé JWT (401) + handler `onerror` masquant définitivement l'image. Fix : récupération en blob via `HttpClient` + `*ngIf`.
15. Démo seed — bénéficiaires créés sans `qrCodeToken` (seed bypassait le service qui l'auto-génère) → QR impossible à générer, 409 permanent.
16. Dashboard — KPIs/graphiques entièrement hardcodés (`[120,180,250...]`, `+12%` statiques) → recalculés depuis les données réelles (12 mois de décaissements/bénéficiaires cumulés, taux d'exécution budget, etc.). Bonus : `tauxRealisationMoyen` affichait `48,767%` au lieu de `48.8%` (arrondi manquant).
17. Hub Rapports — 12/15 rapports étaient des stubs statiques → remplacés par des tableaux dynamiques alimentés par le store NgRx (12 rapports inline + 2 redirections vers pages dédiées existantes avancement/financier). Le 15e rapport (achèvement) avait tout son backend+NgRx prêts mais aucun écran : créé.

## Comptabilisation décaissement (gap business #1)

Réplication du pattern `sfd-epargne-service` (`SchemaComptableOperation`) : l'utilisateur configure lui-même les comptes débit/crédit par type d'opération, aucun numéro codé en dur.

Livré : entité/repository/service/controller `SchemaComptableOperationSuiviEval` (CRUD paramétrable, écran dédié), `LignesComptablesPublisherService` (résout le schéma, construit 2 lignes équilibrées, publie vers `sfd.comptabilite`/`comptabilite.lignes.suivi-evaluation`), garde `VALIDE→COMPTABILISE`.

**3 bugs supplémentaires découverts en vérifiant la comptabilisation EN LIVE (pas seulement en test unitaire), qui empêchaient la fonctionnalité de marcher réellement en production malgré des tests tous verts :**

- **`@ConditionalOnBean` structurellement cassé** — `RabbitMqSeConfig` et `LignesComptablesPublisherService` étaient gardées par `@ConditionalOnBean(ConnectionFactory.class)` sur des classes `@Configuration`/`@Service` scannées par composant. Spring traite ces classes **avant** les auto-configurations Boot (`RabbitAutoConfiguration` incluse) → la condition était **toujours fausse**, même avec RabbitMQ réellement configuré et joignable (health check `"rabbit":"UP"`). Résultat : `lignesComptablesPublisherService` était `null` en production, la comptabilisation échouait silencieusement avec "RabbitMQ non configuré". Fix : `RabbitMqSeConfig` déclarée en auto-configuration réelle (`META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports` + `@AutoConfigureAfter(RabbitAutoConfiguration.class)`), exclue du `@ComponentScan` applicatif.
- **Catégorie `""` vs `null`** — le formulaire Angular envoyait une chaîne vide pour "toutes catégories" au lieu de `null`, cassant la requête de résolution de schéma (`categorie = :c OR categorie IS NULL`). Normalisé côté service, avec un sous-piège MapStruct : `entityUpdater` ignore les valeurs null (mise à jour partielle) donc normaliser le DTO ne suffisait pas — il fallait forcer `entity.setCategorie(...)` explicitement après le mapping.
- **Donnée corrompue** — un schéma comptable existant avait `numeroCompteCredit = "521000521000"` (dupliqué), propagé jusque dans le message RabbitMQ publié. Corrigé.

**Preuve de fonctionnement réel** (pas une simple absence d'erreur) : cycle complet BROUILLON→SOUMIS→VALIDÉ→COMPTABILISÉ exécuté deux fois dans le navigateur sur l'environnement de démo `sfd_se_final_qa` ; confirmé via l'API management RabbitMQ qu'un message équilibré atterrit réellement sur `q.comptabilite.lignes` (vhost `/sfd`) :

```json
{
  "correlationId": "corr-decaissement-projet-...",
  "moduleSource": "SUIVI_EVALUATION", "typeOperation": "DECAISSEMENT_PROJET",
  "lignes": [
    {"sens": "D", "numeroCompte": "604100", "montant": 10000.0},
    {"sens": "C", "numeroCompte": "521000", "montant": 10000.0}
  ]
}
```

## i18n

3 clés brutes affichées dans les toasts décaissement (`LABELS.SOUMISSION_EFFECTUEE_AVEC_SUCCES`, `VALIDATION_EFFECTUEE_AVEC_SUCCES`, `COMPTABILISATION_EFFECTUEE_AVEC_SUCCES`) + plusieurs clés manquantes trouvées pendant la première passe (NIVEAU_VALEUR, TYPE_VALEUR, GENRE_VALEUR, etc.). `check-i18n-sync.js` : fr/en strictement synchronisés (23747 = 23747 clés).

## Pages redondantes / incohérences notées (non modifiées, confirmation requise)

- "Toutes les activités" (vue globale) vs activités par projet — complémentaires (filtre global vs scope projet), pas redondant : conservés tels quels.
- Rapports "Avancement" et "Financier bailleur" ont des pages dédiées séparées du hub générique plutôt que d'être inline comme les 12 autres — volontaire (ces 2 ont des visualisations propres : barres de progression, groupement par bailleur), documenté dans le code (`routesDediees`).

## État de l'intégration comptable après correction

Fonctionnelle et vérifiée en conditions réelles (section ci-dessus). Règle métier respectée : compte manquant = exception levée **avant** toute publication RabbitMQ, statut reste `VALIDE`, aucune ligne orpheline possible (`SchemaComptableSuiviEvalIntrouvableException` → 422, vérifié par test e2e).

## Régression

- Backend : **544/544** tests, 0 régression, à chaque étape de correction (baseline → après systématiquement vérifié).
- Angular : `tsc --noEmit` — 0 nouvelle erreur introduite (erreurs pré-existantes non liées au module : `features/transfert`, `help-toc-hierarchical`).
- E2E (`npm run e2e:suivi`, Playwright) : **30/30** verts — CRUD Programme/Composante/Indicateur/Bénéficiaire, cycle Collecte avec gardes 409, cycle Décaissement+comptabilisation avec gardes 409, transition de statut Programme, validation longueur code, QR code + visite terrain, chargement de toutes les routes (dont le nouveau rapport d'achèvement).

## KL Summary (protocole IAE)

| Type | Occurrences | Prévention |
|---|---|---|
| NULL_PTR (NOT NULL violation via mapper) | 10 entités | Toujours vérifier qu'un champ `@Builder.Default` avec `@Column(nullable=false)` est forcé après un `dtoToEntity` MapStruct, pas seulement laissé au défaut Java — un DTO qui transporte le champ (même absent du payload) l'écrase à `null`. |
| BUILD_DEP (ordre de bean cassé) | 1 (RabbitMqSeConfig) | Ne jamais mettre `@ConditionalOnBean` sur une `@Configuration`/`@Service` scannée par composant — toujours un vrai mécanisme d'auto-configuration Boot (`AutoConfiguration.imports` + `@AutoConfigureAfter`) si la condition dépend d'un bean fourni par une autre auto-configuration. |
| TYPE_MISMATCH (chaîne vide traitée comme valeur, pas comme absence) | 1 (catégorie schéma comptable) | Toute requête JPA avec `OR x IS NULL` pour un champ "optionnel" doit être doublée d'une normalisation stricte `"" → null` côté service au moment de l'écriture, jamais laissée au client. |
| I18N_MISSING | 3 (toasts décaissement) + ~6 (1ère passe) | `check-i18n-sync.js` détecte les clés manquantes entre fr/en mais pas les clés référencées dans le code et absentes des deux — à ajouter au script si récurrent. |
| ROUTE_404 (écran prêt côté store/backend, jamais exposé) | 5 (4 onglets projet + rapport achèvement) | Avant de déclarer un module "testé", vérifier que chaque `action`/`selector` NgRx exporté a un composant+route qui l'utilise réellement — un store complet n'est pas une preuve d'UI accessible. |

**Next** : étendre `check-i18n-sync.js` pour détecter les clés `| translate` référencées dans le code mais absentes des deux fichiers i18n (pas seulement désynchronisées entre eux).
