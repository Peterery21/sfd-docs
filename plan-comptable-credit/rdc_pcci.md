# RDC / PCCI — comptes crédit (recherche du 2026-10-09)

## 1. Nom réel du référentiel et sources

| Élément | Constat | Statut |
|---|---|---|
| « PCCI » | Plan Comptable des Coopératives d'épargne et de Crédit et des Institutions de micro finance (RDC, BCC). Cohabite avec le GCEC (Guide Comptable des Etablissements de Crédit) pour banques. | OFFICIEL (nom) |
| Liste des comptes PCCI | Seule source trouvée : « Cadre des comptes des institutions financières » (BNL PACAI, B. D. Nzoimbengene Luyindula), fichier local `~/Downloads/PLAN-COMPTABLE-BANQUES-ET-IMF.pdf` (47 p., section « LISTE DES COMPTES SUIVANT LE PCCI », classe 3 = « Opérations avec la clientèle »). Compilation d'un éditeur, **pas** le texte BCC. Le plan du dépôt en est la copie fidèle. | À CONFIRMER (texte BCC non obtenu) |
| Instruction BCC n°16 (modif. 3, 01/09/2021) « Règles prudentielles relatives à la classification et au provisionnement des créances » | S'applique aux banques, caisses d'épargne, IFS, sociétés financières ; **exclut expressément COOPEC et IMF** (art. 2). https://resources.bcc.cd/publications/documents-surveillance-if/instruction_ndeg_16_modification_3_2.pdf (PDF scanné, lu par OCR) | OFFICIEL (mais hors champ COOPEC/IMF) |
| Instruction n°003 BCC aux COOPEC et IMF « relative à la classification et au provisionnement des crédits » | Citée par la grille de sanctions (art. VI.2) du Recueil BCC Microfinance (19/08/2019) et par des mémoires. Texte non trouvé en ligne (absent de https://www.bcc.cd/operations-et-marches/reglementation/instructions). Mémoires : classification « saines / litigieux » ; numéro du plan comptable cité 004 ou 006 selon la source. | À CONFIRMER (texte, taux, numéro) |
| Recueil des textes réglementaires Microfinance, BCC, août 2019 | https://legalrdc.com/wp-content/uploads/2020/06/Recueil_des_textes_reglementaires_Microfinance_19_08_2019_12H.pdf : ne contient ni plan comptable ni taux de provisionnement (instructions 15, 24, 29, 34-41, 19). | OFFICIEL (absence vérifiée) |
| Loi n°11/020 du 15/09/2011 (microfinance) | Cadre légal IMF ; pas de taux. | OFFICIEL |

Les règlements COBAC (CEMAC), BCEAO/UMOA et OHADA/SYSCOHADA trouvés par la recherche ne s'appliquent pas à la RDC (non utilisés).

## 2. Structure et comptes (classe 3 = opérations avec la clientèle/membres)

Source URL (tous les comptes) : liste PCCI, BNL PACAI (fichier local ci-dessus) — statut global À CONFIRMER contre le texte BCC.

| Terme | Saine | Souffrance (retard) | Rattachées (intérêts courus) | Intérêts | Pénalités / intérêts retard | Dotation | Reprise | Perte |
|---|---|---|---|---|---|---|---|---|
| Long terme | 30 (en-tête) → 300 invest. immo., 301 habitat, 302 équipement, 303 consolidés, 304 crédit-bail, 306 autres | 390 (en-tête) → 3900 à 3904 | 305 | 710 → 7100 habitat, 7101 autres LT | 717 → 7170 à 7174 | 6902 | 7902 | 691 → 6910 (couverte), 6911 (non couverte) |
| Moyen terme | 31 → 310, 311, 312, 313 rééchelonnés/moratoires, 314 crédit-bail, 316 autres | idem 390 / 3900-3904 | 315 | 711 → 7110, 7111, 7119 | idem 717 | idem | idem | idem |
| Court terme | 32 → 320 trésorerie, 321 campagne, 322 conso, 323 consolidés, 324 AGR, 326 autres CT | idem | 325 | 712 → 7120, 7121, 7122, 7123, 7124, 7129 | idem | idem | idem | idem |

Sous-classes souffrance (par ancienneté du retard) :

| Retard | 390 Crédits en retard | 380 Provisions sur créances en retard (bilan) | 717 Intérêts et commissions sur crédits en retard |
|---|---|---|---|
| 1-30 j | 3900 | 3800 | 7170 |
| 31-60 j | 3901 | 3801 | 7171 |
| 61-90 j | 3902 | 3802 | 7172 |
| 91-180 j | 3903 | 3803 | 7173 |
| 181 j et plus | 3904 | 3804 | 7174 |

Autres comptes liés : 38 « Provisions pour dépréciation des comptes de la classe 3 » (380, 381 consolidées, 382 crédit-bail, 383 sur créances rattachées, 384 autres) ; 39 « Créances litigieuses ou en retard » (390, 391 consolidées/immobilisées, 392 crédit-bail, 393 créances rattachées) ; 69 « Dotation aux provisions et pertes sur créances irrécouvrables » (690 dotations : 6900 risques et charges, 6901 immobilisations, 6902 « autres comptes de la clientèle », 6903 tiers, 6904 trésorerie ; 691 pertes ; 699 exercices antérieurs) ; 79 (790 reprises : 7902 « comptes de la clientèle » ; 791 « Rentrées sur créances irrécouvrables ») ; 715 commissions sur crédits (7150 LT, 7151 MT, 7152 CT).

Statut par colonne : numéros ci-dessus = présents dans la liste PCCI (À CONFIRMER contre BCC). Le mapping dotation 6902 / reprise 7902 vers les crédits est une **inférence** (libellé « clientèle ») : À CONFIRMER. Aucun compte 3-chiffres/4-chiffres de dotation spécifique « crédits » n'existe dans la liste.

## 3. Classification des risques et taux

| Catégorie | Seuil de retard (échéance impayée) | Taux min. | Source | Statut |
|---|---|---|---|---|
| Saines | aucun retard | 1 % | Instr. 16 art. 7, 22 | OFFICIEL banques/IFS ; **non confirmé pour COOPEC/IMF** |
| À surveiller | < 90 j | 3 % | art. 10, 22 | idem |
| Pré-douteuses | 90 à 179 j | 20 % | art. 12, 22 | idem |
| Douteuses | 180 à 359 j | 50 % | art. 13, 22 | idem |
| Compromises | >= 360 j (ou déchéance du terme) ; totalité des concours de la contrepartie et des personnes liées | 100 % | art. 14, 15, 22 | idem |

Garanties déductibles de la base de provision : 100 %, 80 %, 50 %, 30 %, 25 %, 20 % selon nature (art. 22 s., détail non repris). Termes demandés par l'ERP : « saines, à surveiller, douteuses, litigieuses, compromises » ; l'Instruction 16 emploie pré-douteuses (pas « litigieuses »). « Litigieuses » apparaît dans l'Instruction n°003 COOPEC/IMF (mémoires : sains/litigieux). Les tranches du PCCI (1-30, 31-60, 61-90, 91-180, 181+) ne coïncident pas avec les seuils de l'Instruction 16 (90/180/360) : À CONFIRMER via l'Instruction n°003.

## 4. Écarts avec le plan du dépôt

Fichier : `sfd-comptabilite-service/.../accounting-norms/rdc/pcci/plan-comptable.yml` ; schéma crédit : `.worktrees/credit-norme/sfd-credit-service/src/main/resources/config/accounting-schemas-credit/rdc/pcci/schema-comptable-systeme.yml`.

| # | Constat | Gravité |
|---|---|---|
| 1 | Le plan en base reproduit fidèlement la liste PCCI du PDF (30/31/32, 305/315/325, 38/380/3800-3804, 39/390/3900-3904, 69/691/6910-6911, 71/710-712/717/7170-7174, 79/7902). Aucun compte inventé ni manquant parmi ceux cités. | OK |
| 2 | Le schéma utilise des comptes à 2-3 chiffres **en-têtes (regroupements)** : 30, 31, 32 (parents de 300-306 etc.), 390 (parent de 3900-3904), 710/711/712 (parents de 7100…7129), 717 (parent de 7170-7174), 691 (parent de 6910/6911). Seuls 305, 315, 325 sont des feuilles. Le fichier YAML n'a pas de drapeau d'imputabilité : à vérifier côté comptabilité si les en-têtes sont refusés. Feuilles à utiliser : p. ex. 302/312/320..326, 3900-3904, 7101/7119/7120-7129, 7170-7174, 6910/6911. | Majeur |
| 3 | 390 unique pour tous les termes : la norme impose 5 tranches 3900-3904 selon l'ancienneté, et 390 n'est pas imputable. | Majeur |
| 4 | Pénalité = 717 : bon compte (« Intérêts et commission sur crédits en retard ») mais en-tête ; il faut la tranche 7170-7174 selon l'ancienneté. | Majeur |
| 5 | Perte = 691 : en-tête ; utiliser 6910 (couverte par provision) ou 6911 (non couverte). | Majeur |
| 6 | Dotation/reprise absentes du schéma : plan propose 6902 (libellé tronqué dans le YAML : « …des autres comptes de ») et 7902 ; les provisions de bilan sont 3800-3804 (par tranche), 383 (sur rattachées). | Moyen |
| 7 | Libellés : 711 « Intérêts su r crédits à moyen terme » (coquille issue du PDF) ; 6901/6902/6903/6904 tronqués (« …des comptes de »). 4 comptes « 7xx » intérêts/commission OK. | Mineur |
| 8 | Comptes 305/315/325 libellés « Créances rattachées » : conformes. Compte 3370/393 (créances rattachées épargne / souffrance) non utilisés. | Info |
| 9 | Aucun lien établi entre les tranches du plan (1-30…181+) et les catégories prudentielles (90/180/360 de l'Instruction 16) ; taux 1/3/20/50/100 % non encodés. | À décider |

## 5. Points à confirmer

1. Obtenir auprès de la BCC (Direction supervision COOPEC/IMF) le texte de l'Instruction n°003 (classification/provisionnement COOPEC-IMF) et de l'instruction « plan comptable » (n°004 ou 006 selon mémoires), avec taux et seuils.
2. Confirmer si les taux 1/3/20/50/100 % de l'Instruction 16 sont applicables par analogie.
3. Confirmer que 6902 / 7902 sont les comptes de dotation/reprise pour créances clientèle.
