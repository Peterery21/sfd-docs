# Plan comptable crédit — CEMAC / COBAC (EMF)

Date de recherche : 2026-10-09. Statut : OFFICIEL = lu dans un texte BEAC/COBAC téléchargé et extrait ; À CONFIRMER = non retrouvé dans une source officielle accessible.

## 1. Sources

| Réf | Document | URL | Accès |
|---|---|---|---|
| S1 | Règlement COBAC EMF-2010/01 instituant le PCEMF (3 p., scan, art. 1-8 ; application 1er avril 2010) | https://www.beac.int/wp-content/uploads/2016/10/REGLEMENT-COBAC-EMF-2010-01-RELATIF-AU-PCEMF.pdf | OCR lu |
| S2 | Annexes PCEMF « Etats financiers de synthèse » + tables de correspondance (103 p., libellé « PROJET », COBAC) : numéros de comptes PCEMF par ligne de bilan / résultat | https://www.beac.int/wp-content/uploads/2016/10/Annexes-aux-textes-additifs-au-plan-comptable-des-e%CC%81tablissements-de-microfinance.pdf | texte extrait |
| S3 | Règlement COBAC R-98/03 (créances en souffrance, établissements de crédit) | https://www.beac.int/wp-content/uploads/2016/10/Re%CC%80glement-COBAC-R-9803-relatif-a%CC%80-la-comptabilisation-et-au-provisionnement-des-cre%CC%81ances-en-souffrance-et-des-engagements-par-signature-douteux.pdf | texte extrait |
| S4 | Règlement COBAC R-2018/01 (classification, comptabilisation, provisionnement ; établissements de crédit, remplace R-98/03) | https://www.beac.int/wp-content/uploads/2016/10/reglement_cobac_r_2018-01_relatif_a_la_classification_a_la_comptabilisation_et_au_provisionnement_des_creances.pdf | texte extrait |
| S5 | Règlement COBAC EMF R-2017/07 du 24/10/2017 (classification, comptabilisation, provisionnement des créances des EMF) | Non trouvé en ligne (absent des pages BEAC « Règlements de la Microfinance » et du recueil cesttoutdroit). Existence confirmée par sources secondaires (cosumaf/bvm-ac promote_2019, kalieu-elongo.com) | TEXTE NON LU |
| S6 | Page BEAC règlements microfinance | https://www.beac.int/supervision-bancaire/microfinance/reglements-de-microfinance/ | listée |
| S7 | Dépôt : `sfd-comptabilite-service/.../accounting-norms/cemac/cobac/plan-comptable.yml` (PCEMF janvier 2010, 1037 comptes) | local | lu |

Le plan complet annoté PCEMF (liste de tous les comptes avec libellés) n'est pas publié en PDF texte sur beac.int. Seules les références de comptes citées dans S2 sont OFFICIELLES. Les libellés du plan du dépôt (S7) sont cohérents avec S2 mais ne peuvent pas être vérifiés compte par compte.

## 2. Structure

- Les crédits EMF sont en **classe 3** (« opérations avec la clientèle »), pas en classe 2 (classe 2 = immobilisations ; 25 = dépôts et cautionnements). Source S2 (EG07, EG09-EG16).
- Numérotation : 30 = crédits à **long terme** ; 31 = **moyen terme** ; 32 = **court terme** (sains) ; 33 = **créances en souffrance** ; 39 = **provisions** pour dépréciation clientèle. OFFICIEL (S2, lignes EG10 à EG16 + provisions).
- **Les EMF ont des crédits MT et LT** : bilan EMF 2e/3e catégorie : « Crédits sains à long terme / moyen terme / court terme » (EG10-EG12), mêmes lignes pour l'organe faîtier (EF10-EF12) et les EMF 1ère catégorie (EP10-EP12). OFFICIEL (S2).
- Seuils de terme CT/MT/LT (durée) : non trouvés dans S2. À CONFIRMER (S5 / plan annoté).

## 3. Tableau des comptes (OFFICIEL = référence présente dans S2 tables de correspondance)

| Terme / usage | Compte PCEMF | Libellé | Statut | Source |
|---|---|---|---|---|
| Crédit sain LT | 30 (hors 30139 à 30939) | Crédits à long terme (EG10) | OFFICIEL | S2 p.55 |
| Crédit sain MT | 31 (hors 31139 à 31939) | Crédits à moyen terme (EG11) | OFFICIEL | S2 p.55 |
| Crédit sain CT | 32 (hors 32019 à 32949) | Crédits à court terme (EG12) | OFFICIEL | S2 p.55 |
| Détail CT (dépôt) | 322 trésorerie, 323 équipement, 325 campagne, 326 consommation, 328 autres CT | sous-comptes du 32 | À CONFIRMER (libellés issus de S7 seulement) | S7 |
| Créances rattachées (intérêts courus) | 329 (CT) ; 30/31 : x9 non vérifié | Créances rattachées aux crédits à CT ; S7 : 3291-3294 par catégorie de bénéficiaire | À CONFIRMER (329 absent de S2 ; S2 exclut des tranches « 3xxx9 », sous-comptes EMF affiliés) | S7, S2 |
| Souffrance : impayés | 331 (hors 33119), 336 (crédit-bail impayé) | Créances impayées (EG14) | OFFICIEL | S2 |
| Souffrance : immobilisés | 332 (hors 33219) | Créances immobilisées (EG15) | OFFICIEL | S2 |
| Souffrance : douteux | 333 garantie Etat, 334 sûretés réelles, 335 autres, 337 crédit-bail | Créances douteuses (EG16) | OFFICIEL | S2 |
| Provisions bilan | 391 (garantie Etat), 392 (sûretés réelles), 393 (autres douteux), 394 (crédit-bail) | Provisions pour dépréciation clientèle | OFFICIEL (n°) | S2 EG16 |
| Provisions par ancienneté | 3921-3924 (sûretés), 3931-3933 (autres) | < 1 an, 1-2 ans, 2-3 ans, > 3 ans (sûretés) ; < 1, 1-2, > 2 ans (autres) | À CONFIRMER (S7 seul) | S7 |
| Intérêts crédits LT / MT / CT | 711 / 712 / 713 | Intérêts sur crédits LT / MT / CT clientèle (YG03-YG05) | OFFICIEL | S2 p.67 |
| Intérêts comptes débiteurs | 714 | YG06 | OFFICIEL | S2 |
| Commissions crédit | 715 (7151 LT, 7152 MT, 7153 CT) | Commissions sur opérations clientèle | OFFICIEL pour 715 (YG09) ; sous-comptes À CONFIRMER | S2, S7 |
| Pénalités / intérêts de retard | Aucun compte dédié trouvé. Candidats : 716 « autres produits… », 719 « autres produits » (S7) ; YG09 cite 715/716/7140 | — | À CONFIRMER, ne pas inventer | S2, S7 |
| Intérêts sur souffrance non perçus | Hors bilan, 9841 « Intérêts sur créances en souffrance » (S7) ; règle : pas en produits (R-98/03 art. 8-4) | Hors bilan | Règle OFFICIELLE (S3) ; n° 9841 À CONFIRMER | S3, S7 |
| Dotation provisions clientèle | 6913 et 69160 | Dotations aux provisions créances clientèle (XG29) | OFFICIEL | S2 p.66 |
| Reprise provisions clientèle | 7913 et 79910 | Reprises de provisions créances clientèle (YG20) | OFFICIEL | S2 p.67 |
| Perte sur créances irrécouvrables | 692 (6921 couvertes, 6922 non couvertes, 6923 EMF) | Pertes sur créances irrécouvrables | Compte 69/692 : À CONFIRMER (S2 ne cite que 6913/69160 pour la clientèle ; XG30 inclut « 69 sauf 69169, 69239, 6971, 6913, 6916 » donc 692 fait partie du poste « autres dotations ») ; libellé « DOTATIONS AUX PROVISIONS ET PERTES SUR CREANCES IRRECOUVRABLES » issu de S7 | S2, S7 |
| Récupération sur créances abandonnées | 792 | (S7) ; S2 YG17 le range en « autres produits exceptionnels » | À CONFIRMER | S2, S7 |

Observation : les numéros 5 chiffres de S2 (30139, 31139, 32019 …) désignent des sous-comptes « EMF affiliés / organe faîtier » exclus du poste clientèle. La clé précise des 4e/5e chiffres n'est pas documentée dans S2.

## 4. Classification des risques

- **Textes EMF applicables : R-2017/07** (S5, texte non obtenu). Sources secondaires : catégories « saines », « sensibles », « douteuses » (comme pour les banques depuis R-2018/01) ; entrée en vigueur 1er juillet 2018 avec 24 mois de transition ; décision COBAC D-2020/104 (suspension du reclassement Covid). À CONFIRMER dans le texte.
- **Cadre bancaire de référence (non applicable tel quel aux EMF)** :
  - R-98/03 (S3) : souffrance = immobilisées + impayées + douteuses ; immobilisée : échue > 3 mois, recouvrement non compromis ; impayée : <= 3 mois (<= 6 mois crédit immobilier) ; douteuse : une échéance impayée > 3 mois (6 mois immobilier), contentieux ; effet de contagion ; irrécouvrable = perte estimée certaine.
  - R-2018/01 (S4) : saines / sensibles / souffrance (immobilisées, impayées, douteuses), seuils en jours : 90 j (180 j crédit immobilier) ; douteuse entièrement provisionnée > 5 ans passée en irrécouvrable ; période probatoire 180 j après restructuration, remboursement préalable >= max(20 % créance négociée, intérêts arriérés).
- Le terme « litigieux » n'existe pas dans la nomenclature COBAC retrouvée (le cadre COBAC dit « douteux », avec « caractère contentieux » comme motif de classement douteux).

## 5. Taux de provisionnement

| Texte | Taux | Applicable EMF ? |
|---|---|---|
| R-98/03 art. 9 (S3) | Immobilisées, impayées, douteuses garanties Etat : facultatif. Douteux sans garantie réelle : cumul >= 25 % an 1, 75 % an 2, 100 % an 3. Douteux avec garantie réelle : >= 15 % an 1, 45 % an 2, 75 % an 3, 100 % an 4. Crédit-bail douteux : 100 % | Non (établissements de crédit), remplacé par R-2018/01 |
| R-2018/01 art. 17-18 (S4) | Provision générale : dotation >= 0,5 %/an de l'encours jusqu'à 2 % des créances brutes. Spécifiques : douteux sans garantie éligible : 50 % an 1, 100 % an 2 ; avec garanties éligibles (tirets 3-5 art. 19) : 25 % / 75 % / 100 % sur 3 ans ; garanties tirets 1-2 : 0 % ; immobilisées/impayées/Etat : facultatif | Non (établissements de crédit) |
| R-2017/07 | NON LU | À CONFIRMER, ne pas reprendre les taux bancaires comme si EMF |

## 6. Écarts avec le plan du dépôt

Plan du dépôt : `cemac/cobac/plan-comptable.yml` (PCEMF janvier 2010). Fichier crédit : `.worktrees/credit-norme/sfd-credit-service/src/main/resources/config/accounting-schemas-credit/cemac/cobac/schema-comptable-systeme.yml` (`compteCreanceSain: "32"`, `compteCreanceSouffrance: "33"`, `compteCreanceRattachee: "329"`, `compteInteret: "713"`, `comptePerte: "692"`, seul COURT_TERME).

1. **Groupes 30 (LT) et 31 (MT) absents du plan en base** (aucun compte 30, 300, 31, 310). Or S2 les cite explicitement (EG10, EG11, EF10, EF11, EP10, EP11). Le commentaire du schéma « le plan n'a pas de groupe crédits MT/LT » est donc exact pour la base, mais le plan officiel les prévoit : **écart plan base vs PCEMF**. Les crédits MT/LT ne peuvent être configurés sans ajouter 30 et 31 (et leurs sous-comptes, rattachées éventuelles). À CONFIRMER : liste officielle des sous-comptes 30x / 31x.
2. **Comptes 32 et 33 sont bien des regroupements à 2 chiffres** (S7 : 32 titre, 33 titre ; sous-comptes 320-329, 331-337). Le schéma pointe vers des comptes de regroupement, pas des comptes détail utilisables en écriture si la base impose des comptes feuilles. S2 aussi cite « 32 » et « 33 » comme préfixes. À vérifier côté moteur : `mandataire`/feuille dans le plan.
3. **Un seul compte souffrance « 33 »** dans le schéma. Le PCEMF sépare impayé (331, 336), immobilisé (332), douteux (333, 334, 335, 337) : un schéma complet doit viser ces sous-comptes (affectation selon ancienneté et garantie).
4. **Créances rattachées 329** : présent dans le plan base (329, 3291-3294) mais non cité dans S2. Existence OFFICIELLE non démontrée ; équivalents LT/MT absents du plan base.
5. **Provisions 39x non référencées par le schéma** (dotation 6913/69160 et reprise 7913/79910 officiels, bilan 391-394) ; le schéma n'a ni dotation, ni reprise, ni provision.
6. **Perte 692** : le libellé du plan base est cohérent avec le PCEMF ; S2 ne fournit pas le n° pour irrécouvrables, À CONFIRMER. Les dotations de S2 citent 6913/69160 (le plan base a 6913, mais pas de 69160 à 5 chiffres, sauf à vérifier).
7. **Pénalités** : pas de compte dédié PCEMF trouvé ; le schéma ne les paramètre pas (cohérent). Ne pas utiliser 719 / 716 sans validation.
8. **Numérotation EMF affiliés** : S2 utilise des numéros à 5 chiffres (x9) pour crédits aux EMF affiliés ; le plan base utilise 4 chiffres (xx4). Écart de convention, sans impact pour les crédits aux membres, À CONFIRMER.
9. **Intérêts sur souffrance** : règle COBAC (S3 art. 8-4 ; reprise en S4) = contre-passer et suivre en hors bilan (plan base : 9841). Le schéma ne gère pas ce transfert.

## 7. SYSCOHADA / SYCEBNL dans le dépôt (documentation seulement)

- `cemac/syscohada/plan-comptable.yml` (95 comptes, extrait) : 411 Clients, 416 Clients douteux ou litigieux, 417 Dépréciations sur clients, 651 Dotations aux dépréciations. Pas de 41x détaillé, pas de 27 (prêts).
- `cemac/syscohada/plan-comptable-sfd-extension.yml` (59 comptes, extension SFD, non officielle SYSCOHADA) : 4111 Crédits à CT, 4112 MT, 4113 LT, 412 Crédits en souffrance, 771 Intérêts sur crédits (sous-comptes CT/MT/LT présents, numéros non relevés), 773 Intérêts de retard, 791 Reprises de provisions, 491 Provisions créances douteuses. **Comptes SFD inventés par le projet, non issus du SYSCOHADA officiel.**
- Comptes du SYSCOHADA révisé usuels pour entreprises (connaissance générale, NON vérifiée dans une source ici) : 411 clients, 416 clients douteux ou litigieux, 49 dépréciations (491 clients), 27 autres immobilisations financières (274 prêts), 659 / 691 / 791 dotations et reprises. À CONFIRMER avant usage pour les institutions non-SFD.
- `cemac/sycebnl/plan-comptable.yml` : placeholder vide (`comptes: []`).
