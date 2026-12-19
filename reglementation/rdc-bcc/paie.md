# RDC — Paie (rémunération, cotisations CNSS, IPR) : éléments utiles au 13ᵉ mois

Zone : RDC · Thème : paie · Rédigé le 2026-12-18 · Rédacteur : analyste EDIP-1011 (Claude). Périmètre volontairement limité au « 13ᵉ mois / gratification de fin d'année » ; le reste de la paie RDC (taux CNSS, INPP, ONEM, barème IPR complet) n'est pas encore sourcé dans ce fichier.

## Règles

| id | règle (résumé fidèle) | source (titre, n°, date, article) | URL | confiance | vérification |
|----|----|----|----|----|----|
| RDC-PAI-001 | Le Code du travail ne prévoit aucun « treizième mois » obligatoire : le texte consolidé relu ne contient aucune occurrence de « treizième » ; le mot « gratification » n'apparaît qu'aux art. 7 (définition de la rémunération) et 66 (préavis). Un 13ᵉ mois existe donc par contrat, convention, accord ou usage, pas par la loi. | Loi n° 015/2002 du 16/10/2002 portant Code du travail, modifiée par la loi n° 16/010 du 15/07/2016 (texte consolidé relu : recherche des termes « treizi… » et « gratification ») | https://faolex.fao.org/docs/pdf/cng207533.pdf | MOYENNE | ? |
| RDC-PAI-002 | La rémunération comprend notamment « les sommes versées à titre de gratification ou de mois complémentaires » ; ces sommes sont donc de la rémunération (et non une libéralité hors salaire) dès qu'elles sont dues par accord, contrat ou usage. | Loi n° 015/2002 du 16/10/2002 (Code du travail), art. 7 point 8 (rémunération) | https://legalrdc.com/wp-content/uploads/2019/12/Code_du_travail_LegalRDC-1.pdf | HAUTE | ? |
| RDC-PAI-003 | Pour le préavis, les montants des commissions, primes, gratifications et participations aux bénéfices entrent dans la rémunération et sont calculés sur la moyenne des éléments payés pendant les douze mois précédents. | Loi n° 015/2002 (Code du travail), art. 66 | https://faolex.fao.org/docs/pdf/cng207533.pdf | HAUTE | ? |
| RDC-PAI-004 | Les cotisations de sécurité sociale sont assises sur l'ensemble de la rémunération au sens de l'art. 7 du Code du travail, sans être inférieures au salaire minimum légal : un 13ᵉ mois dû (gratification ou « mois complémentaire ») entre donc dans l'assiette CNSS. Le texte relu ne fixe pas de plafond d'assiette. | Loi n° 16/009 du 15/07/2016 fixant les règles relatives au régime général de sécurité sociale, art. 13 | https://faolex.fao.org/docs/pdf/cng207540.pdf | HAUTE | ? |
| RDC-PAI-005 | L'IPR est assis sur les traitements, salaires, indemnités (hors remboursement de frais réels), « gratifications, primes » et autres rétributions fixes ou variables, quelle qu'en soit la qualification : le 13ᵉ mois est imposable à l'IPR. | DGI RDC, fiche « IPR et IERE » (août 2025), rubrique « assis sur » | https://dgi.gouv.cd/wp-content/uploads/2025/10/IPR.pdf | HAUTE | ? |
| RDC-PAI-006 | Barème annuel IPR : 3 % de 0 à 1 944 000 FC, 15 % jusqu'à 21 600 000, 30 % jusqu'à 43 200 000, 40 % au-delà ; l'IPR ne peut excéder 30 % du revenu imposable ni, après charges de famille, être inférieur à 2 500 FC par mois. | DGI RDC, fiche « IPR et IERE » (août 2025) | https://dgi.gouv.cd/wp-content/uploads/2025/10/IPR.pdf | HAUTE | ? |

## Décisions produit (instructions EDIP)

| id | décision | règles liées | ticket | date | statut |
|----|----|----|----|----|----|

## Questions ouvertes (suivi)

| id | question | règles liées | qui tranche | statut | date |
|----|----|----|----|----|----|
| Q-RDC-PAI-001 | Le 13ᵉ mois d'IFOD est-il contractuel, conventionnel ou d'usage ? Quelle base (salaire de base du mois de décembre, moyenne de l'année, éléments inclus), quel prorata (entrée, sortie, absences, congés sans solde), quelle date de paiement ? Aucun texte du Code du travail ne l'impose. | RDC-PAI-001, RDC-PAI-002 | client (IFOD) | ouverte | 2026-12-18 |
| Q-RDC-PAI-002 | Mode de calcul de l'IPR sur le mois où est payé le 13ᵉ mois : cumul avec le salaire du mois dans le barème (effet de tranche, plafond de 30 %) ou traitement séparé ? Les pages DGI relues décrivent l'assiette et le barème annuel, pas le traitement d'une prime exceptionnelle versée en un mois. | RDC-PAI-005, RDC-PAI-006 | autorité (DGI RDC) | ouverte | 2026-12-18 |

## Implémentation dans EDIP

| règles | ticket | code | date | note |
|----|----|----|----|----|

## Choix de produit (hors réglementation)

- Aucun choix arrêté : l'analyse EDIP-1011 propose des options (paramétrage, période spéciale, bulletin dédié), à trancher par Pierre.

## Lacunes / à confirmer

- NON TROUVÉ : convention collective applicable au secteur des institutions de microfinance en RDC prévoyant un 13ᵉ mois (une page sur « banques, assurances » trouvée concerne le Congo-Brazzaville, pas la RDC : écartée).
- NON TROUVÉ : traitement fiscal IPR d'une prime unique versée en un mois (voir Q-RDC-PAI-002).
- Plafond éventuel d'assiette CNSS : l'article 13 relu n'en fixe pas ; le décret n° 18/041 du 24/11/2018 (taux, art. 8 sur le salaire minimum) n'a pas été relu à la source.
