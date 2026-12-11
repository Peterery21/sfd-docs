# Format des fichiers de réglementation (à respecter par tous les rédacteurs)

Chaque fichier thème (`comptabilite.md`, `epargne.md`, `credit.md`, `parts-sociales.md`, `clotures.md`, `prudentiel.md`, `lbc-ft.md`, `taux-usure.md`, `dormants-conservation.md`) d'une zone contient :

1. En-tête : zone, thème, date de rédaction, rédacteur.
2. Une table de règles, une ligne par règle :

| id | règle (résumé fidèle, ≤ 3 phrases) | source (titre, n°, date, article) | URL | confiance | vérification |
|----|----|----|----|----|----|

- `id` : `<ZONE>-<THEME>-NNN` (ex. `UEMOA-CPT-003`). ZONE ∈ UEMOA, CEMAC, RDC, OHADA.
- `confiance` : HAUTE (texte primaire lu par le rédacteur) / MOYENNE (source secondaire reconnue, ou texte primaire non relu en entier) / BASSE (rapporté, à confirmer).
- `vérification` : toujours `?` à la rédaction (rempli par les agents de vérification).
- Règle sans source = INTERDIT. Si rien trouvé : ligne `NON TROUVÉ` dans la section « Lacunes ».
- Citations : ≤ 15 mots, entre guillemets, avec lien. Pas de longs extraits.
3. Section « Choix de produit (hors réglementation) » : ce qui n'est PAS imposé par un texte.
4. Section « Lacunes / à confirmer ».

Aucun compte déduit par analogie : si un compte est cité, il vient d'un plan comptable précis (nom du plan, numéro de compte, libellé).

## Enrichissement pendant les implémentations (depuis le 2026-12-10, skill `reglementation`)

Tout agent peut ajouter du contenu, jamais en supprimer. `index.json`, la table de chiffres d'`INDEX.md` et `site/index.html` sont **générés** (`python3 outils/build_index.py`) : ne jamais les modifier à la main ; en cas de conflit git, les régénérer.

5. **Règles** : ligne ajoutée **en fin** de la table « Règles » du fichier thème, au format ci-dessus. Prochain id : `python3 ../../scripts/claude/regles.py --prochain <zone>/<thème>.md`. `URL` = lien `http(s)` vers le texte (ou référence `[CLE]` déjà définie dans le README de la zone). Renvois admis, résolus par `build_index.py` : `idem` = URL de la règle précédente du même tableau ; `idem <id>` = URL de cette règle ; `S1`, `S2`… = clé du tableau de sources du fichier. Nouvelle règle : `vérification` = `?`.
   - Règle modifiée par un texte plus récent : ne pas réécrire l'ancienne. Ajouter la nouvelle avec `[remplace <id>]` à la fin du résumé, et ajouter `[abrogée par <id>]` à la fin du résumé de l'ancienne.
   - Correction d'une erreur (mauvais article, mauvaise date) : corriger dans la ligne, remettre `vérification` à `?`, ajouter l'id à `corriges_apres_verif` de `_config.yml` si c'était un ✘.
6. **Décisions produit / instructions EDIP** (choix ou interprétation retenus là où le texte laisse le choix ou se tait), table « Décisions produit (instructions EDIP) » du fichier thème :

| id | décision | règles liées | ticket | date | statut |
|----|----|----|----|----|----|

   - `id` : `DEC-<ZONE>-<THEME>-NNN` (ex. `DEC-UEMOA-CRE-001`) ; `statut` : `en vigueur` ou `remplacée par DEC-…`.
   - Une décision ne cite pas de texte comme s'il l'imposait : elle s'appuie sur des règles (`règles liées`) ou constate un silence.
   - Les puces historiques « Choix de produit (hors réglementation) » restent ; elles sont indexées sans id stable (`CHX-…`, non citables).
7. **Questions ouvertes** (point non tranché qui bloque ou risque de fausser une implémentation), table « Questions ouvertes (suivi) » du fichier thème :

| id | question | règles liées | qui tranche | statut | date |
|----|----|----|----|----|----|

   - `id` : `Q-<ZONE>-<THEME>-NNN` ; `qui tranche` : `utilisateur`, `client (<nom>)`, `autorité (<nom>)`, `texte à lire` ; `statut` : `ouverte` ou `tranchée → DEC-…`.
8. **Traçabilité règle → code**, table « Implémentation dans EDIP » du fichier thème (une ligne par implémentation) :

| règles | ticket | code | date | note |
|----|----|----|----|----|

   - `règles` : ids séparés par des virgules (règles ou décisions) ; `code` : `<service>` + `Classe#méthode` ou chemin Angular, ou test qui prouve la règle.
9. **Textes** (catalogue), fichier `<zone>/textes.md`, table « Textes » :

| id | titre | numéro | date | autorité | statut | URL | lecture |
|----|----|----|----|----|----|----|----|

   - `id` : `TXT-<ZONE>-NNN` ; `statut` : `en vigueur`, `abrogé par <titre/id>`, `projet` ; `lecture` : `lu`, `lu en partie (<articles>)`, `non lu`.
   - Les tables de textes des README historiques sont indexées telles quelles (ids générés `TXT-<ZONE>-Lnn`, non citables).
10. **Nouvelle zone / nouveau pays** (ex. paie Côte d'Ivoire) : entrée dans `_config.yml` (`prefixe` = code ISO pays), dossier `<pays>-<autorité>/` ou `pays-<iso>/`, fichier thème au format ci-dessus. Thèmes paie, RH, fiscalité : codes `PAI`, `RHU`, `FIS`.
11. Avant d'enregistrer : `python3 outils/build_index.py` → 0 erreur (régénère aussi les fichiers générés ; `--check` contrôle sans écrire). Hook git conseillé : `outils/pre-commit.sh` (installation en tête du fichier). Le script refuse une règle sans source ni URL, un id en double, un id hors préfixe de zone, une référence vers un id inconnu, une confiance hors HAUTE/MOYENNE/BASSE.
