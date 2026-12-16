# Plan comptable des crédits — UEMOA / RCS-SFD

Source officielle unique exploitée (texte intégral lu, extraction PDF + OCR des pages « Contenu et fonctionnement des comptes ») :
**Référentiel comptable spécifique des systèmes financiers décentralisés de l'UMOA** (BCEAO / Commission Bancaire UMOA, 1re édition, Instructions n°025-02-2009 et n°026-02-2009, 201 p., PDF modifié 2022).
URL : https://www.cb-umoa.org/sites/default/files/2022-05/R%C3%A9f%C3%A9rentiel%20comptable%20sp%C3%A9cifique%20des%20SFD_1.pdf
(références de pages ci-dessous = numérotation imprimée du référentiel : plan de comptes p.31-40, fonctionnement classe 2 p.57-65, classe 6 p.102-103, classe 7 p.107, 113).

Statut : OFFICIEL = confirmé dans ce PDF. À CONFIRMER = non présent dans ce PDF (autre source ou absent).

## 1. Structure des numéros (classe 2)

| Rubrique | Libellé officiel | Statut |
|---|---|---|
| 20 | Crédits aux membres, bénéficiaires ou clients | OFFICIEL (p.31) |
| 202 | Crédits à court terme : 2022 crédits ordinaires (sous-compte 20227 créances rattachées), 2023 découverts (20237 créances rattachées, détaillé p.58) | OFFICIEL |
| 203 | Crédits à moyen terme : 2031 crédits à moyen terme, 2037 créances rattachées | OFFICIEL |
| 29 | Comptes de crédits en souffrance (et immobilisés) : 291 à 294, 299 | OFFICIEL |
| 25 / 27 | Comptes des membres (dépôts) / emprunts — hors périmètre crédit | OFFICIEL |

Subdivision par terme (définitions p.58) :
- 2022 : durée initiale, différé inclus, ≤ 12 mois (court terme).
- 203 : durée initiale > 12 mois et ≤ 36 mois (moyen terme).
- **Aucun compte « crédit à long terme » (204) dans le plan.** Le texte cite pourtant « crédits à court, moyen et long termes » (7021, 20227/2037, provision 521) sans ouvrir de compte 204 : OFFICIEL (absence). Le traitement des crédits > 36 mois reste À CONFIRMER (aucune règle trouvée).
- Subdivision par type : 2022 ordinaires / 2023 découverts (découverts accordés aux agents salariés). Pas d'autre type.

## 2. Tableau par terme (comptes à utiliser pour le schéma crédit)

| Terme | Saine | Souffrance | Rattachées | Intérêts | Pénalités / retard | Dotation | Reprise | Perte | Statut |
|---|---|---|---|---|---|---|---|---|---|
| Court (≤12 m) | 2022 (rubrique 202) | 291/292/293/294 selon âge impayé (voir §3) | 20227 | 7021 | 7028 | 664 (6641, 66411, 66412, 6642, 6643) | 764 | 669 | OFFICIEL |
| Moyen (12-36 m) | 2031 (rubrique 203) | 291/292/293/294 (mêmes comptes, non distingués par terme) | 2037 | 7021 | 7028 | idem | idem | idem | OFFICIEL |
| Long (>36 m) | aucun compte | — | aucun | 7021 (cité « long terme ») | 7028 | idem | idem | idem | À CONFIRMER (pas de compte 204/2047) |

Notes :
- La souffrance n'est PAS subdivisée par terme (court/moyen/long) mais par ancienneté de l'impayé. Le rapprochement « 292 = court, 293 = moyen, 294 = long » du dépôt est faux.
- Pénalités : 7028 « Autres intérêts » — contenu : « notamment intérêts de retard et intérêts moratoires » (p.107). OFFICIEL.
- Commissions/frais de dossier de crédit : 7029 (p.108). OFFICIEL.
- Provision : comptes de bilan 299 (2991/2992/2993) en contrepartie de 664 (débit) ; reprise 764 (crédit) en débitant 299. OFFICIEL.
- Perte : 669 (« Pertes sur créances irrécouvrables »), débit en contrepartie du crédit des comptes 19, 29, 3319 (provisionnés) ou 16, 20, 3311 (non provisionnés). Les écritures de la classe 2 citent aussi « 6691 » et 769 cite « 6691 et 6692 » : ces sous-comptes ne figurent pas dans le plan p.38 — incohérence interne du référentiel, À CONFIRMER (utiliser 669).
- Récupération sur créances amorties : 769 (classe 7). OFFICIEL.

## 3. Régime de classification des risques (p.64-65, 102-103, 113)

| Classe de risque | Compte | Critère | Provision (sur solde restant dû = encours − dépôts de garantie) | Statut |
|---|---|---|---|---|
| Saine | 2022 / 2031 | aucune échéance impayée | aucune | OFFICIEL |
| Impayé 0-3 mois | 292 (ou maintien en compte d'origine) | déclassement **facultatif**; provisionnement facultatif | facultatif | OFFICIEL |
| Souffrance ≤ 6 mois | 292 | ≥ 1 échéance impayée ≤ 6 mois | 40 % → 2991 | OFFICIEL |
| Souffrance > 6 à 12 mois | 293 | échéance impayée > 6 à 12 mois | 80 % → 2992 | OFFICIEL |
| Souffrance > 12 à 24 mois | 294 | échéance impayée > 12 à 24 mois | 100 % → 2993 | OFFICIEL |
| Immobilisé (restructuré) | 291 | crédits redevenus sains après remboursement des retards, rééchelonnés, ou sous concordat respecté | à confirmer dans le référentiel (renvoi à la règle de provisionnement minimal) | OFFICIEL (compte), taux À CONFIRMER |
| Irrécouvrable | 669 | impayé > 24 mois (ou 100 % provisionné sans espoir de recouvrement avant 24 mois) | provisions reprises (764), solde passé en perte | OFFICIEL |

Règles : la totalité de l'encours (échu ou non) est déclassée dès qu'une échéance est impayée ; les intérêts cessent d'être comptabilisés dès le déclassement (suivi extra-comptable ; intérêts perçus ensuite = produits exceptionnels) ; créances rattachées : maintenues 3 mois dans leur compte d'origine, puis reclassées au compte principal et provisionnées (p.21). Le référentiel n'utilise pas les catégories « douteuse / litigieuse / contentieuse / compromise » (propres au plan comptable bancaire) : la classification officielle SFD est uniquement par ancienneté de l'impayé. Une éventuelle révision postérieure (alignement sur le dispositif bancaire de 2018) n'a pas été trouvée : À CONFIRMER.

## 4. Écarts avec le plan du dépôt

Plan en base : `sfd-comptabilite-service/src/main/resources/config/accounting-norms/uemoa/rcs_sfd/plan-comptable.yml`. Schéma crédit : `.worktrees/credit-norme/src/main/resources/config/accounting-schemas-credit/uemoa/rcs_sfd/schema-comptable-systeme.yml`.

| # | Constat | Gravité |
|---|---|---|
| 1 | Schéma crédit : `204` (sain long terme) et `2047` (rattachées long terme) n'existent ni dans le plan officiel ni dans le plan en base : à supprimer ou remplacer (ex. rattacher le long terme à 203/2031/2037 ou refuser le type, À CONFIRMER). | Bloquant |
| 2 | Schéma crédit : `compteCreanceSain` = 202, 203 sont des rubriques (agrégat) ; l'officiel affecte les crédits ordinaires à 2022, moyen terme à 2031 (comptes mouvementés). À confirmer si le service accepte les comptes de rubrique. | Moyen |
| 3 | Schéma crédit : souffrance 292/293/294 attribuée par terme (court/moyen/long). Officiel : par ancienneté de l'impayé et commun à tous les termes (291 immobilisés inclus). Modèle à corriger. | Bloquant |
| 4 | Schéma crédit : aucune dotation/reprise (664/66xx, 764), ni compte de provision 2991/2992/2993, ni 291 immobilisé, ni 769 récupération. | Manquant |
| 5 | Plan en base : manque `20237` (créances rattachées des découverts, p.58). | Manquant |
| 6 | Plan en base : `20227` placé après 2023 (même indentation que le PDF p.31) alors que le fonctionnement (p.58) le rattache à 2022. Vérifier le parent hiérarchique. | Mineur |
| 7 | Plan en base : manque `6691`/`6692` cités dans le texte (absents aussi du plan officiel p.38) : ne pas créer sans confirmation. | À CONFIRMER |
| 8 | Extension `plan-comptable-sfd-extension.yml` : `773` « Produits divers — pénalités / intérêts de retard » n'existe pas (77 = 771 produits exceptionnels, 772 profits exercices antérieurs). Pénalités = `7028`. Idem `471` et `458100` hors référentiel (471 : classe 4 = valeurs immobilisées dans le RCS-SFD). | Bloquant |
| 9 | `metadata.yml` : note « Classe 25 … (≠ SYSCOHADA) » incomplète ; les crédits sont en classe 20. | Mineur |
| 10 | Libellés 202/203/2022/2023/20227/2031/2037/291-294/299/2991-2993/664*/669/7021/7028/764 : identiques à l'officiel (conformes). Libellé 29 : officiel « Comptes de crédits en souffrance » (p.31) / « …et immobilisés » (p.64). | OK |

## 5. Points à confirmer
1. Existence d'un compte pour les crédits > 36 mois (aucun dans cette édition) ; édition postérieure à 2009 à vérifier sur bceao.int.
2. Taux de provision du compte 291 (immobilisés) et traitement des créances rattachées > 3 mois.
3. Sous-comptes 6691/6692 (cités sans être listés).
4. Acceptation par le moteur comptable des comptes de rubrique (202/203) comme comptes d'imputation.
