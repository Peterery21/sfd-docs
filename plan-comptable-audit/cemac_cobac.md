# Audit de completude PCEMF (COBAC / CEMAC) — 2026-10-09

## 0. Limite majeure (a lire d'abord)
Le plan officiel PCEMF n'a PAS pu etre lu. Les PDF beac.int (PCEMF janvier 2010 — page de titre « PROJET » ; Annexes aux textes additifs ; tables de correspondance) renvoient HTTP 502 depuis curl et WebFetch, sans instantane web.archive.org, et aucune copie texte (studylibfr : table des matieres seule, pages en images). Consequence : **0 compte confirme par une source PCEMF** ; aucun ecart (1)-(4) ne peut etre qualifie de CONFIRME. Les constats ci-dessous sont soit **internes** (verifiables dans le YAML), soit **indicatifs** par comparaison au PCEC COBAC juillet 1998 (copie texte : https://pdfcoffee.com/pcec-pdf-free.html), plan voisin mais different du PCEMF.

Sources effectivement obtenues :
- Reglement COBAC EMF-2010/01 du 1er avril 2010 (plan comptable des EMF) : existence confirmee par visa dans COBAC R-2018/05 (beac.int), texte non lu.
- PCEC COBAC 1998 (pdfcoffee) : texte exploitable.
- Annexe PCEMF (extrait de moteur de recherche seulement) : codes d'etats AC10 « Credits sains a LT », AC11 « MT », AC12 « CT » — codes de reporting, pas des numeros de comptes.

## 1. Etat du plan en base (plan-comptable.yml, mesure)
- 1028 comptes (le « ~1038 » compte aussi les en-tetes de classes) : 85 a 2 chiffres, 369 a 3, 574 a 4, **0 a 5 chiffres**. Aucun doublon, classe coherente avec le premier chiffre.
- Extension SFD : vide (`comptes: []`).

## 2. Comptes demandes
| Compte | En base | Statut |
|---|---|---|
| 30 Credits a long terme | ABSENT (ni 301-308) | A CONFIRMER (PCEC : 30 = LT > 10 ans, 301-308) |
| 31 Credits a moyen terme | ABSENT (ni 311-318) | A CONFIRMER (PCEC : 31 = MT 2-10 ans, 311-318) |
| creances rattachees LT/MT (308/318 PCEC) | ABSENT | A CONFIRMER |
| 32 CT + 329 creances rattachees | present (3201-3294) | — |
| 33 creances en souffrance (331-337) | present ; PCEC les place en 34 (341-347) | numerotation PCEMF a verifier |
| 391, 392(1-4), 393(1-3), 394 | presents | libelles a verifier |
| 395, 396 (prov. sur creances impayees / douteuses credit-bail, PCEC) | ABSENTS (394 seul) | A CONFIRMER |
| 6913 | present « Dotations aux provisions pour depreciation des comptes de clientele » | OK |
| 69160 | ABSENT (6916 = « comptes d'EMF », 4 chiffres) | A CONFIRMER, lie a la convention 5 chiffres |
| 7913 | present | OK |
| 79910 | ABSENT (799 present, pas de sous-compte) | A CONFIRMER |
| 714 | present « Interets sur comptes debiteurs de la clientele » | OK |
| 711/712/713 interets LT/MT/CT | presents | OK ; pas de compte distinct « penalites/interets sur creances en souffrance » : A CONFIRMER |

Consequence fonctionnelle : sans 30/31, aucun credit sain LT/MT ne peut etre comptabilise ; seuls 32 (CT), 33 (souffrance) existent. Les produits 711/712 n'ont donc pas de contrepartie d'encours.

## 3. Constats internes (verifiables)
1. **Orphelins hierarchiques (11)** : 4110-4113, 4121-4123, 4191-4193 sans parents 411, 412, 419 ; 4780 sans 478.
2. **Classe 5 : compte 50 absent** (51-59 presents) — A CONFIRMER.
3. **Libelle tronque** : 6914 « …comptes de tiers et de » (suite perdue).
4. **Sens douteux** : 378 « Creances ou dettes rattachees » en CREDITEUR ; 340 « Stock de marchandises » sous 34 « Autres operations engagees pour le compte de la clientele » ; 397 « Provisions sur depreciation de stocks » rattache a 39 clientele.
5. **Trou de numerotation** : 3203 absent entre 3202 et 3204.
6. Comptes en base absents de la liste PCEC (non concluant, PCEMF different) : 331-337, 376, 388, 393, 394, 397, 460, 465, 468, 469, 471-474, 483, 490, 493, 563, 564, 672, 677, 678, 680, 694, 697-699, 740, 751-756, 763, 770, 771, 794-799, 907, 916-918, 935, 942, 961, 962, 984 — a confronter au PCEMF.
7. Comptes PCEC absents de la base (indicatif, PCEMF peut les avoir retires) : 342-347 (renumerotes 332-337), 395, 396, 411-418 (remplaces par 4110-4193), 439, 442-445, 453-454, 486, 492, 496, 523, 575, 729, 744-749, 851-852, 861, 863, 871, 875, 906, 919, 925, 969, 976-979, 992-994, 997. (La liste automatique contient du bruit : codes de devises ignores ici.)

## 4. Convention 4 vs 5 chiffres
Base = 4 chiffres maximum. Les annexes EMF affiliees (sous-comptes 5 chiffres, ex. 69160, 79910) ne sont pas lues : non verifiable. Le PCEC dit que les assujettis creent librement leurs sous-comptes au-dela du 3e ou 4e chiffre — la convention 4 chiffres en base est donc coherente avec un cadre minimal, mais 69160/79910 ne peuvent exister qu'en 5 chiffres : decision de produit, pas une erreur.

## 5. Couverture chiffree
Non calculable honnetement : denominateur officiel inconnu (PDF illisible). Seul chiffre fiable : 1028 comptes en base, 0 confirme manquant, 4-6 candidats prioritaires A CONFIRMER (30, 31, 308/318-equivalents, 395/396, 69160, 79910).

## 6. Actions
1. Obtenir le PDF PCEMF (acces beac.int retabli, ou copie fournie par l'utilisateur / COBAC) puis relancer : extraction `pdftotext`, diff automatique, alimentation de `cemac_cobac_manquants.yml`.
2. Ne rien ajouter a la base avant confirmation (regle « n'invente aucun compte »).
