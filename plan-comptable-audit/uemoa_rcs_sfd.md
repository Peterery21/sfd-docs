# Audit de complétude — plan comptable RCS-SFD UEMOA (2026-10-09)

Source : « Référentiel comptable spécifique des SFD de l'UMOA », 1re édition, **version allégée** (201 p., PDF cb-umoa.org). Pages citées = numéros imprimés (page PDF - 2). Le plan de comptes officiel est aux p.27-40 ; le contenu et fonctionnement des comptes aux p.41-113 (couche texte du PDF illisible sur ces pages, lues par OCR : libellés accentués dégradés, numéros fiables).
Base : `sfd-comptabilite-service/.../uemoa/rcs_sfd/plan-comptable.yml` (366 comptes) + `plan-comptable-sfd-extension.yml` (3 comptes).

Note de périmètre : le référentiel allégé ne contient que les classes 1 à 7. Il n'existe **ni classe 8 ni classe 9 ni comptes de hors-bilan** dans cette source (la version développée n'est pas dans ce PDF). Aucun écart de ce type n'est donc constatable ; à confirmer avec la version développée si elle est visée.

## 5. Chiffres

| Mesure | Valeur |
|---|---|
| Comptes officiels, liste du plan (p.27-40) | 372 (cl.1: 84, cl.2: 45, cl.3: 33, cl.4: 23, cl.5: 39, cl.6: 98, cl.7: 50) |
| Comptes officiels définis seulement dans le texte de fonctionnement | 8 (115, 1151, 1156, 1157, 20237, 4128, 512, 7041) |
| Total officiel exploitable | 380 |
| Comptes en base (plan-comptable.yml) | 366 |
| dont conformes à l'officiel | 363 |
| dont hors référentiel (3311, 3321, 3322) | 3 |
| Extension (hors RCSFD) | 3 (471, 458100, 773) |
| Couverture vs liste du plan | 363 / 372 = **97,6 %** |
| Couverture vs total (liste + texte) | 363 / 380 = **95,5 %** |
| Libellés divergents | 1 (253, abrégé) |
| Structure | classeComptable cohérente avec le 1er chiffre pour 366/366 ; nature BILAN/GESTION cohérente 366/366 |

## 1. Comptes officiels ABSENTS de la base

### 1a. Dans la liste du plan officiel (9) — statut OFFICIEL
| Code | Libellé officiel | Page |
|---|---|---|
| 602511 | Intérêts sur comptes ordinaires créditeurs | p.36 (et p.93) |
| 602512 | Intérêts sur comptes ordinaires sur livrets créditeurs | p.36 (et p.93) |
| 766 | Reprises de provisions pour dépréciation des autres éléments d'actif | p.40 |
| 767 | Reprises de provisions pour risques et charges | p.40 |
| 768 | Reprises de provisions réglementées | p.40 |
| 769 | Récupération sur créances amorties | p.40 |
| 77 | Produits exceptionnels et profits sur exercices antérieurs | p.40 |
| 771 | Produits exceptionnels | p.40 |
| 772 | Profits sur exercices antérieurs | p.40 |

Impact : sans 77/771/772, la classe 7 n'a pas de compte de produits exceptionnels ; sans 769, pas de récupération sur créances amorties.

### 1b. Définis dans le texte de fonctionnement mais absents de la liste du plan (8) — statut OFFICIEL (texte)
| Code | Libellé | Page |
|---|---|---|
| 115 | Etablissements financiers | p.45 |
| 1151 | Etablissements financiers | p.45 |
| 1156 | Dettes rattachées | p.45 |
| 1157 | Créances rattachées | p.45 |
| 20237 | Créances rattachées (rattaché à 2023 Découverts) | p.58 |
| 4128 | Ecarts de conversion (sens À CONFIRMER) | p.76 |
| 512 | Provisions couvrant les risques d'exécution d'engagements par signature | p.84 |
| 7041 | Produits sur les immobilisations financières | p.108 |

### 1c. Comptes cités dans les écritures sans libellé ni définition — À CONFIRMER (non générés dans le YAML)
- Détail 6011x : 60113, 60114, 60115, 60116, 60117 (p.44-47) ; 60154, 60156, 60157 (p.50-51) ; 70114-70117 (p.46-47) ; 70126-70128 (p.48) ; 70131, 70133 (p.49) ; 70154, 70156, 70157 (p.50-51). Le référentiel allégé les cite comme comptes de contrepartie d'intérêts courus mais ne les liste pas dans le plan : la version développée est nécessaire pour leurs libellés.
- 6691, 6692 (p.49, 65, 113) : pertes sur créances irrécouvrables (détail de 669, libellé non fourni).
- 7031 (p.68) : produits sur titres de placement (libellé exact non fourni).
- 76321 (p.77) : cité avec le libellé « Dotations aux provisions pour dépréciation des immobilisations incorporelles d'exploitation » en position de reprise : incohérence interne de la source.
- 324 (p.97) : groupé avec 321-323 dans les stocks, sans définition.
- 3311 (p.101-103) : cité parmi les postes de créances (voir 2b).
- Anomalie interne de la source : 4127 est « Créances rattachées » dans le plan (p.34) mais « Dividendes à recevoir » dans le texte (p.76). La base suit le plan.

## 2. Comptes en base ABSENTS du référentiel

| Code | Libellé en base | Fichier | Diagnostic |
|---|---|---|---|
| 773 | Produits divers — pénalités / intérêts de retard | extension | Inexistant : le 77 ne contient que 771 et 772 (p.40). Rattachement officiel plausible : 7029 ou 7028 (À CONFIRMER) |
| 471 | Comptes de régularisation — opérations épargne | extension | Inexistant : la classe 4 officielle = 41, 42, 43, 44 (p.34). La régularisation est en 38 (381/382). Style SYSCOHADA |
| 458100 | Associés — dividendes à payer | extension | Inexistant : 6 chiffres hors structure ; dividendes à payer relèvent de 332 Créditeurs divers (À CONFIRMER) |
| 3311 | TVA déductible sur achats | plan | Code cité par le référentiel (p.101-103, créances) mais libellé « TVA » inventé ; le plan officiel de 331 ne comporte que 3319. À CONFIRMER |
| 3321 | TVA collectée sur ventes | plan | Absent (332 n'a pas de sous-comptes) |
| 3322 | Avances et acomptes reçus sur commandes | plan | Absent (idem) |

## 3. Libellés divergents

| Code | Officiel | Base |
|---|---|---|
| 253 | Comptes d'épargne à régime spécial (livrets d'épargne, comptes d'épargne-logement, plan d'épargne-logement) | Comptes d'épargne à régime spécial |

Les 362 autres libellés sont identiques (comparaison hors accents et ponctuation).

## 4. Hiérarchie et sens

### Hiérarchie
Aucun compte de la base n'a de parent manquant (parent = plus long préfixe existant). Les cas où l'indentation du PDF diverge du préfixe (156, 157, 162, 165, 178, 179, 193, 194, 199, 294, 299, 432, 442, 602-609, 612, 666-669, 702-709, 728, 729, 25316) sont des artefacts de mise en page du PDF, pas des règles. Le cas cité en exemple :
- **20227** : la liste du plan l'imprime sous 2023 (p.31), mais le texte de fonctionnement (p.58) le place sous **2022 Crédits ordinaires** ; la base (20227 sous 2022) est correcte. Le vrai défaut est l'absence de **20237** (rattaché à 2023).
- 25316 (Dettes rattachées) est enfant de 2531 par le code, imprimé sous 253 : cohérent avec la base.

### Sens (débiteur/créditeur) — le plan ne porte pas de sens ; déduit des écritures du texte officiel
| Code(s) | Base | Attendu d'après le texte | Source |
|---|---|---|---|
| 1136, 1146, 1166, 1176 (Dettes rattachées) | DEBITEUR | CREDITEUR (crédité des intérêts courus) | p.44, 46, 47 |
| 1547, 1567, 1577 (Créances rattachées) | CREDITEUR | DEBITEUR (débité des intérêts courus) | p.50-51 |
| 25117 (Créances rattachées) | CREDITEUR | DEBITEUR (débité par le crédit de 7025) | p.54 |
| 3811, 3812, 3814, 3815, 381 (régularisation actif) | CREDITEUR | DEBITEUR (3811 et 3815 « débité ») | p.103 |
| 3792 (attente passif) | DEBITEUR | CREDITEUR — À CONFIRMER | p.101 |
| 4319, 4329 (provisions pour dépréciation) | DEBITEUR | CREDITEUR — À CONFIRMER (par analogie avec 4129, 4419, 4429) | p.74-76 |
| 6119, 6219, 6229 (rabais obtenus) | DEBITEUR | CREDITEUR — À CONFIRMER (contre-passation de charges) | p.36-37 |
| 3311/3321/3322, 471, 458100, 773 | n/a | hors référentiel | — |

Les comptes de classes 5 (créditeur), 6 (débiteur) et 7 (créditeur) sont cohérents, hors les rabais ci-dessus et 7119 (rabais accordés, base CREDITEUR, attendu DEBITEUR — À CONFIRMER).

## Recommandations (pas appliquées, aucun fichier du dépôt modifié)
1. Ajouter les 17 comptes de `uemoa_rcs_sfd_manquants.yml` (9 du plan + 8 du texte).
2. Retirer ou remapper 773, 471, 458100 vers des comptes officiels (voir §2), et décider du sort de 3311/3321/3322 (TVA : le référentiel n'en prévoit pas).
3. Corriger les sens listés en §4 (lot OFFICIEL : 1136/1146/1166/1176, 1547/1567/1577, 25117, 38x).
4. Obtenir la version développée du référentiel pour les sous-comptes de 6011x/7011x (§1c) et pour d'éventuels comptes de hors-bilan.
