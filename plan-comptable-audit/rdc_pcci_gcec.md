# Audit de complétude — plans comptables RDC (PCCI / GCEC) — 2026-10-09

Périmètre : `sfd-comptabilite-service/src/main/resources/config/accounting-norms/rdc/{pcci,gcec}/` (plan-comptable.yml, *-sfd-extension.yml, journaux.yml, metadata.yml). Aucun fichier du plan ni la base n'ont été modifiés.

## 0. Limite des sources (à lire d'abord)

| Source | Résultat | Statut |
|---|---|---|
| `~/Downloads/PLAN-COMPTABLE-BANQUES-ET-IMF.pdf` (BNL PACAI, « Cadre des comptes des institutions financières », B. D. Nzoimbengene Luyindula, 47 p., section GCEC p.1-25, section PCCI p.26-47) | Extrait intégralement (pdftotext) et comparé code par code. C'est la source déclarée dans `metadata.yml` des deux plans ; les plans du dépôt en sont une copie. | COMPILATION ÉDITEUR, pas le texte BCC |
| Recueil des textes réglementaires Microfinance 19/08/2019 (legalrdc.com, 165 p.) | Téléchargé et lu : **ne contient pas** l'annexe PCCI ni de liste de comptes. Il confirme seulement que la conformité au PCCI est exigée (tableau des sanctions, p.70/165 : « états financiers non conformes au PCCI — art. 2 de l'Instruction n° 006 ») et que le plan d'affaires doit suivre le PCCI (p.135/165). | OFFICIEL (obligation d'usage uniquement) |
| Instruction BCC n°006 « utilisation du plan comptable (PCCI) » + annexe PCCI (juillet 2009, JO 2012/2013) | Non obtenue : bcc.cd renvoie une page HTML au lieu du PDF, microfinance.bcc.cd injoignable, copies Scribd (161 p.) et StudyLib (Cloudflare) inaccessibles. | À CONFIRMER |
| GCEC / GCEC-IFRS (BCC, IFRS depuis 2012) | Aucun PDF BCC trouvé en ligne. | À CONFIRMER |

Conséquence : « manquant » ci-dessous = présent dans la compilation BNL PACAI et absent du YAML (écart de transcription CONFIRMÉ vs la source du dépôt). L'exactitude de la compilation elle-même vs BCC reste À CONFIRMER : la compilation contient des coquilles propres (cf. §4).

## 1. Chiffres de couverture (vs compilation BNL PACAI)

| | PCCI (IMF/COOPEC) | GCEC (banques) |
|---|---|---|
| Comptes dans la source (codes distincts, libellé lisible) | 615 | 941 |
| Comptes dans le YAML | 598 | 923 |
| Présents et libellé identique | 571 | 886 |
| Présents, libellé tronqué (coupé à la fin de la 1re ligne PDF) | 17 | 37 |
| Présents, libellé faux/collé | 4 | 0 |
| ABSENTS du YAML (confirmés dans la source) | 23 | 18 |
| Dans le YAML mais absents de la source | 6 | 0 |
| Couverture codes | 96.3 % | 98.1 % |
| Couverture par classe (source présents/total) | 1:74/75 2:73/73 3:71/71 4:55/55 5:31/31 6:143/144 7:86/86 8:11/11 0:48/69 | 1:88/88 2:72/73 3:87/87 4:114/114 5:157/157 6:166/167 7:133/133 8:14/14 0:92/108 |

Les écarts se concentrent sur la classe 0 (hors bilan) et sur des branches tronquées ; classes 3, 4, 7, 8 complètes dans les deux plans. Deux comptes parents ont un libellé vide dans la source elle-même (GCEC « Compte 21 : », PCCI « Compte 58 : ») : non comptés, À CONFIRMER.

## 2. Comptes ABSENTS (fichiers machine-lisibles)

`rdc_pcci_manquants.yml` (23 comptes) et `rdc_gcec_manquants.yml` (18 comptes), même format que plan-comptable.yml. Sens : défaut de classe (hors bilan DÉBITEUR ; 13 et 283 CRÉDITEUR comme leurs frères).

### PCCI absents
| Code | Libellé (source) | Page PDF |
|---|---|---|
| 13 | Résultat net | p.26 |
| 062 | Litiges et contentieux en cours | p.46 |
| 063 | Autres engagements internes | p.46 |
| 064 | Valeurs en consignation et / ou en dépôts | p.47 |
| 083 | Engagements internes douteux | p.47 |
| 093 | Compte général des engagements internes | p.47 |
| 0400 | Redevances de crédit-bail mobilier | p.46 |
| 0601 | Certificats d'enregistrement | p.46 |
| 0611 | créances sur Trésor public | p.46 |
| 0612 | Autres créances à recouvrer | p.46 |
| 0613 | Autres actifs en souffrance annulés | p.46 |
| 0620 | Latences fiscales | p.46 |
| 0621 | Assignations judiciaires en cours | p.46 |
| 0622 | Condamnations judiciaires non exécutées | p.46 |
| 0623 | Autres litiges en cours | p.46 |
| 0624 | Autres passifs en souffrance | p.46 |
| 0630 | Intérêts courus non perçus sur créances annulées provisoirement | p.46 |
| 0631 | Intérêts non courus à payer sur emprunts | p.46 |
| 0632 | Opérations fermes d'affectation ou fonds commun du personnel | p.47 |
| 0641 | Valeurs en consignation pour compte de l’organe faîtier et autres intermédiaires financiers | p.47 |
| 0642 | Valeurs en consignation pour compte de la clientèle | p.47 |
| 0643 | Valeurs en consignation pour compte des tiers divers | p.47 |
| 6020 | Intérêts sur emprunts à plus d'un an | p.38 |

Notes PCCI : toute la branche 062/063/064 (litiges, autres engagements internes, valeurs en consignation) et 0611-0613 manquent : le YAML s'arrête à 0610. Parent 13 « Résultat net » absent alors que 130/131 existent (orphelins) ; 083 et 093 absents. Dans la source, 0400/0601 sont collés à la ligne précédente et 6020 n'a pas de « : » (d'où l'omission probable).

### GCEC absents
| Code | Libellé (source) | Page PDF |
|---|---|---|
| 08 | Engagements douteux | p.25 |
| 09 | Comptes généraux des engagements hors bilan | p.25 |
| 63 | Autres charges bancaires | p.16 |
| 011 | Engagements de garantie reçus | p.23 |
| 080 | Engagements donnés douteux | p.25 |
| 081 | Engagements reçus douteux | p.25 |
| 082 | Engagements douteux sur titres | p.25 |
| 084 | Engagements douteux sur crédit bail et assimilés | p.25 |
| 085 | Engagements douteux sur instruments financiers à terme | p.25 |
| 086 | Engagements internes douteux | p.25 |
| 090 | Compte général des engagements donnés | p.25 |
| 091 | Compte général des engagements reçus | p.25 |
| 092 | Compte général des engagements sur titre | p.25 |
| 094 | Compte général des engagements de crédit-bail | p.25 |
| 095 | Compte général des engagements sur instruments financiers à terme | p.25 |
| 096 | Compte général des engagements internes | p.25 |
| 283 | Provisions pour dépréciation des valeurs immobilisées | p.6 |
| 0643 | Valeurs en consignation P/C des tiers divers | p.25 |

Notes GCEC : tout le hors-bilan 08 « Engagements douteux » (080-086) et 09 « Comptes généraux » (090-096) manque ; 63 « Autres charges bancaires » absent alors que 630-633 existent (orphelins) ; 283 collé en fin de ligne 282 dans le PDF ; 011 « Engagements de garantie reçus » collé en fin de 0104 (écrit « 011. »).

## 3. Comptes PRÉSENTS mais absents de la source (PCCI) — erreur de référentiel

Le bloc hors-bilan 08/09 du YAML PCCI est la version GCEC (banques), pas PCCI :
- 084, 085, 086, 094, 095, 096 : n'existent pas dans le PCCI (source PCCI 08 = 080, 081, 082, 083 ; 09 = 090, 091, 092, 093). À retirer du PCCI (ou marquer extension) — À CONFIRMER vs BCC.
- 082 « Engagements douteux sur titres » et 092 « Compte général des engagements sur titre » : en PCCI ce sont « Engagements douteux sur crédit-bail et assimilés » et « Compte général des engagements de crédit-bail » (libellés faux).
- Inversement le GCEC YAML n'a pas ces blocs : il semble qu'ils aient été placés dans le mauvais plan.
- Aucun compte du GCEC YAML n'est absent de la source.

Extensions SFD (`PCCI_EXT` : 758, 4321, 5604 ; `GCEC_EXT` : vide) : aucun des trois codes n'est dans la source PCCI (correct : ajouts SFD). Remarques : 758 et 4321 n'ont pas de parent 75 / 432 cohérent dans la source (75 absent des deux plans ; 432 présent) ; 5604 existe déjà comme compte officiel du GCEC mais pas du PCCI.

## 4. Libellés tronqués / coquilles

Cause racine : l'import n'a gardé que la 1re ligne PDF de chaque libellé (retour à la ligne du PDF) ; 6901-6904 « …des comptes de » en sont un cas. Coquilles héritées du PDF (à confirmer vs BCC) : PCCI 711 « Intérêts su r crédits à moyen terme » (source p.42, même coquille) ; 0600 GCEC « Imprimés et fournitures de … » ; PCCI 0604 « cases postales », 0610 « créances assorties » (minuscules) ; 62221 (devrait être 60221 par la hiérarchie : « 62221 » sous 6022) ; codes doublons dans la source : GCEC 0611 deux fois (« Créances sur trésor public », « Autres créances à recouvrer »), PCCI 658 (« Provisions congés du personnel » / « Charge sur exercices antérieurs ») et 7791 (« Dédits… » / « Dégrèvement d'impôts reçus ») : seule la 1re occurrence est dans le YAML, la 2e est À CONFIRMER (code probable différent, non inventé). PCCI 040 et 0600 contiennent le texte d'un autre compte collé (« …0400 Redevances de crédit-bail », « …0601Certificats »).

### PCCI — libellés à corriger (YAML | source complète)
| Code | YAML | Source | Page |
|---|---|---|---|
| 244 | Avances et acomptes sur commandes de matériel et mobilier destinés au crédit– bail ou | Avances et acomptes sur commandes de matériel et mobilier destinés au crédit– bail ou à la location avec option d’achat. | p.30 |
| 4610 | Valeurs à payer | Valeurs à payer - Sociétés d’assurances - CNSS (cotisations) - INPP (cotisations) - ONEM (Cotisations) - Fonds de promotion culturelle - Société Générale de Surveillance (SGS) | p.35 |
| 60220 | Intérêts sur dépôts à plus d’un an de l’organe faîtier et | Intérêts sur dépôts à plus d’un an de l’organe faîtier et autres intermédiaires financiers | p.38 |
| 62221 | Intérêts sur dépôts à moins d’un an de l’organe faîtier | Intérêts sur dépôts à moins d’un an de l’organe faîtier et autres intermédiaires financiers | p.38 |
| 6091 | Charges sur exercices antérieurs des autres intermédiaires | Charges sur exercices antérieurs des autres intermédiaires financiers | p.38 |
| 6800 | Dotations aux amortissements des valeurs incorporelles | Dotations aux amortissements des valeurs incorporelles immobilisées d'exploitation | p.41 |
| 6801 | Dotations aux amortissements des valeurs incorporelles | Dotations aux amortissements des valeurs incorporelles immobilisées hors exploitation | p.41 |
| 6813 | Dotations aux amortissements du matériel et mobilier | Dotations aux amortissements du matériel et mobilier d'exploitation | p.41 |
| 6814 | Dotations aux amortissements du matériel et mobilier hors | Dotations aux amortissements du matériel et mobilier hors exploitation | p.41 |
| 6819 | Dotations aux amortissements des autres immobilisations | Dotations aux amortissements des autres immobilisations corporelles | p.41 |
| 6901 | Dotations aux provisions pour dépréciation des comptes de | Dotations aux provisions pour dépréciation des comptes de valeurs Immobilisées | p.42 |
| 6902 | Dotations aux provisions pour dépréciation des autres comptes de | Dotations aux provisions pour dépréciation des autres comptes de la clientèle | p.42 |
| 6903 | Dotations aux provisions pour dépréciation des autres comptes de | Dotations aux provisions pour dépréciation des autres comptes de tiers | p.42 |
| 6904 | Dotations aux provisions pour dépréciation des comptes de | Dotations aux provisions pour dépréciation des comptes de trésorerie | p.42 |
| 7791 | Dédits (remise,ristourne, rabais) pénalités fiscales et libéralités | Dédits (remise,ristourne, rabais) pénalités fiscales et libéralités reçues | p.44 |
| 862 | Dégrèvement sur exercices antérieurs (solde | Dégrèvement sur exercices antérieurs (solde créditeur) | p.45 |
| 0000 | Engagements en faveurs de l’organe faîtier et autres intermédiaires | Engagements en faveurs de l’organe faîtier et autres intermédiaires financiers | p.45 |
| 040 | Redevances de crédit-bail restant à courir 0400 Redevances de crédit-bail | Redevances de crédit-bail restant à courir | p.46 |
| 0600 | Imprimés et fournitures de bureau 0601Certificats | Imprimés et fournitures de bureau | p.46 |
| 082 | Engagements douteux sur titres | Engagements douteux sur crédit-bail et assimilés | p.47 |
| 092 | Compte général des engagements sur titre | Compte général des engagements de crédit-bail | p.47 |

### GCEC — libellés à corriger (YAML | source complète)
| Code | YAML | Source | Page |
|---|---|---|---|
| 244 | Matériel et mobilier destinés au crédit bail en location avec option | Matériel et mobilier destinés au crédit bail en location avec option d’achat | p.5 |
| 2800 | Immeubles d’exploitation | Immeubles d’exploitation - sur valeur d’origine - compléments d’amortissements - suppléments d’amortissements | p.5 |
| 2801 | Immeubles hors exploitation | Immeubles hors exploitation - sur valeur d’origine - compléments d’amortissements - suppléments d’amortissements | p.5 |
| 281 | Amortissements sur matériel et mobilier | Amortissements sur matériel et mobilier - sur valeur d’origine - compléments d’amortissements - suppléments d’amortissements | p.6 |
| 282 | Amortissements sur autres immobilisations | Amortissements sur autres immobilisations - sur valeur d’origine - compléments d’amortissements - suppléments d’amortissements | p.6 |
| 335 | Loyers de crédit-bail ou de location avec option d’achat en instance de | Loyers de crédit-bail ou de location avec option d’achat en instance de recouvrement | p.7 |
| 3820 | Provisions sur créances douteuses couvertes par des sûretés réelles | Provisions sur créances douteuses couvertes par des sûretés réelles ou la garantie de l’Etat | p.8 |
| 3821 | Provisions sur créances douteuses non couvertes par des sûretés | Provisions sur créances douteuses non couvertes par des sûretés réelles ou par la garantie de l’Etat | p.8 |
| 4610 | Valeurs à payer | Valeurs à payer - Sociétés d’assurances - CNSS (cotisations) - INPP (cotisations) - ONEM (Cotisations) - Fonds de promotion culturelle - Société Générale de Surveillance (SGS) | p.10 |
| 4712 | Loyer de crédit-bail et opérations assimilées perçus ou | Loyer de crédit-bail et opérations assimilées perçus ou comptabilisés d’avance | p.10 |
| 480 | Provisions pour dépréciation des avances aux fournisseurs des biens | Provisions pour dépréciation des avances aux fournisseurs des biens et services | p.10 |
| 484 | Provisions pour dépréciation des comptes de débiteurs et créditeurs | Provisions pour dépréciation des comptes de débiteurs et créditeurs divers | p.11 |
| 54 | Prêts et emprunts au jour le jour des | Prêts et emprunts au jour le jour des correspondants | p.13 |
| 56 | Dépôts ordinaires ou à vue des correspondants | Dépôts ordinaires ou à vue des correspondants NOSTRI/LORI | p.14 |
| 58 | Provisions pour dépréciation des comptes | Provisions pour dépréciation des comptes de trésorerie | p.14 |
| 581 | Provisions pour dépréciation des prêts et avoirs sur comptes Nostri | Provisions pour dépréciation des prêts et avoirs sur comptes Nostri chez les correspondants | p.14 |
| 59 | Créances litigieuses ou en souffrance sur les | Créances litigieuses ou en souffrance sur les correspondants | p.14 |
| 6163 | Dotations aux provisions pour risques de non perception | Dotations aux provisions pour risques de non perception de loyers | p.15 |
| 6230 | Commissions et frais sur engagements donnés en faveur des | Commissions et frais sur engagements donnés en faveur des Etablissements de Crédit | p.16 |
| 6231 | Commissions et frais sur engagements donnés en faveur de la | Commissions et frais sur engagements donnés en faveur de la clientèle | p.16 |
| 6602 | Impôts sur la superficie des concessions minières et | Impôts sur la superficie des concessions minières et d'hydrocarbure | p.18 |
| 6800 | Dotations aux amortissements des valeurs incorporelles | Dotations aux amortissements des valeurs incorporelles immobilisés d'exploitation | p.18 |
| 6801 | Dotations aux amortissements des valeurs incorporelles | Dotations aux amortissements des valeurs incorporelles immobilisées hors exploitation | p.18 |
| 6813 | Dotations aux amortissements du matériel et mobilier | Dotations aux amortissements du matériel et mobilier d'exploitation | p.18 |
| 6814 | Dotations aux amortissements du matériel et | Dotations aux amortissements du matériel et mobilier hors exploitation | p.18 |
| 6815 | Dotations aux amortissements des autres immobilisations | Dotations aux amortissements des autres immobilisations corporelles | p.18 |
| 6901 | Dotations aux provisions pour dépréciation des valeurs | Dotations aux provisions pour dépréciation des valeurs immobilisées | p.19 |
| 6902 | Dotations aux provisions pour dépréciation des autres comptes | Dotations aux provisions pour dépréciation des autres comptes de la clientèle | p.19 |
| 6903 | Dotations aux provisions pour dépréciation des autres comptes | Dotations aux provisions pour dépréciation des autres comptes de tiers | p.19 |
| 6904 | Dotations aux provisions pour dépréciation des comptes de | Dotations aux provisions pour dépréciation des comptes de trésorerie | p.19 |
| 7240 | Commissions sur engagements donnés en faveur des | Commissions sur engagements donnés en faveur des Etablissements de Crédit | p.20 |
| 7901 | Reprises de provisions pour dépréciation des valeurs | Reprises de provisions pour dépréciation des valeurs immobilisées | p.22 |
| 7902 | Reprises de provisions pour dépréciation des comptes | Reprises de provisions pour dépréciation des comptes de la clientèle | p.22 |
| 7903 | Reprises de provisions pour dépréciation des comptes | Reprises de provisions pour dépréciation des comptes d'autres tiers | p.22 |
| 7904 | Reprises de provisions pour dépréciation des comptes | Reprises de provisions pour dépréciation des comptes de trésorerie | p.22 |
| 0000 | Engagements en faveurs des Etablissements de Crédit | Engagements en faveurs des Etablissements de Crédit et assimilés | p.23 |
| 0641 | Valeurs en consignation P/C des Etablissements de Crédit et | Valeurs en consignation P/C des Etablissements de Crédit et assimilés | p.25 |

Note : plusieurs libellés GCEC de la source contiennent des fragments parasites (2800, 2801, 281, 282, 4610 : listes « - sur valeur d'origine - compléments… » ou liste d'organismes) : garder le début, ne pas copier le reste.

## 5. Hiérarchie

- Orphelins (parent absent) : GCEC 630-633 (parent 63) ; PCCI 130, 131 (parent 13), 580-582 (parent 58, libellé vide dans la source). Corrigés si les manquants §2 sont chargés, sauf 58 (À CONFIRMER).
- `classeComptable` cohérente avec le 1er chiffre du code et `natureCompte` avec la classe : 0 incohérence dans les deux plans.
- Sens : comptes de provisions/dépréciation en classes 2-3 CRÉDITEUR mais en classes 4-5 DÉBITEUR (GCEC : 48, 480-485, 58, 580, 581 ; PCCI : 48, 480-484, 580-582) : incohérent, devraient être CRÉDITEUR (compte de contrepartie d'actif) — À CONFIRMER (non précisé par la source). PCCI 121 « Déficits ou pertes non compensées » CRÉDITEUR (probablement DÉBITEUR).
- Les classes (libellés) sont identiques dans les deux plans (copie GCEC) ; le titre PCCI de la classe 1 est « Fonds propres et emprunts à plus d'un an » (source p.26), et classe 5 PCCI « Comptes de trésorerie », classe 3 GCEC « Opérations avec la clientèle ».

## 6. Quel référentiel pour quelle institution

- PCCI : Plan comptable des COOPEC et des IMF (Instruction BCC n°006, annexe PCCI, juillet 2009) — obligatoire pour les coopératives d'épargne et de crédit et les institutions de microfinance (Recueil, art. 2 Instr. 006 : états non conformes au PCCI sanctionnés ; plan d'affaires des IMF établi selon le PCCI). OFFICIEL.
- GCEC (GCEC-IFRS depuis 2012) : guide comptable des établissements de crédit, c.-à-d. banques (et caisses d'épargne/établissements assimilés sous loi bancaire) — pas les COOPEC/IMF. OFFICIEL côté usage, texte À CONFIRMER.
- Défaut ERP pour une IMF/COOPEC : **PCCI**. GCEC réservé au secteur banque (le `metadata.yml` GCEC dit déjà « hors SFD v1 »). Ne pas mélanger : ni RCSFD (UEMOA) ni PCEMF (CEMAC).
- Les journaux (`journaux.yml`) sont identiques dans les deux plans (VT, DB, RM, INT...), génériques microfinance : à ne pas utiliser tels quels pour les banques GCEC.

## 7. Actions recommandées (non appliquées)
1. Charger `rdc_pcci_manquants.yml` / `rdc_gcec_manquants.yml` (après validation) ; remplacer 082/092 PCCI et retirer 084-086/094-096 du PCCI ; ajouter 08/09 complets au GCEC.
2. Réimporter les libellés complets (§4) en joignant les lignes de continuation du PDF.
3. Obtenir l'annexe PCCI de l'Instruction BCC n°006 et le GCEC auprès de la BCC pour lever les « À CONFIRMER ».
