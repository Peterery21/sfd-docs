# Audit de completude SYSCOHADA revise et SYCEBNL (non-SFD) - 2026-10-09

Perimetre : `sfd-comptabilite-service/src/main/resources/config/accounting-norms/{uemoa,cemac,rdc}/syscohada/plan-comptable.yml` + `plan-comptable-sfd-extension.yml`, `{uemoa,cemac}/sycebnl/plan-comptable.yml`, `syscohada/etats-financiers.json`. Aucun fichier du depot modifie. Fichiers produits (dossier `sfd-docs/plan-comptable-audit/`) : `syscohada_manquants.yml` (356 comptes), `sycebnl_manquants.yml` (368 comptes), `syscohada_officiel_complet.csv`, `sycebnl_officiel_complet.csv` (listes officielles completes 2/3/4/5 chiffres).

## 1. Sources officielles et methode (statut)

| Norme | Source officielle utilisee | Statut |
|---|---|---|
| SYSCOHADA revise | AUDCIF + SYSCOHADA, edition JO OHADA, "Version complete signee", 1246 p. : https://biblio.ohada.org/doc_num.php?explnum_id=2063 (lien depuis https://www.ohada.org/en/uniform-act-relating-to-accounting-law-and-financial-information-audcif/). Titre VII ch.2 "Structure du plan de comptes", Section 3 "Liste des comptes" = PDF p.219-274 (pages imprimees 216-271). Adopte 26/01/2017, JO 15/02/2017, applicable 01/01/2018 (comptes sociaux) et 01/01/2019 (consolides/combines). | OFFICIEL (numeros) |
| SYCEBNL | Acte uniforme relatif au systeme comptable des entites a but non lucratif, JO OHADA 15/03/2023 (adopte Niamey dec. 2022, publie 22/02/2023, applicable 01/01/2024), reproduction https://www.ohada.com/uploads/actualite/6692/SYSCEBNL.pdf (438 p.). Partie 2 ch.2 "Plan des comptes detaille" = PDF p.76-105. Guide d application : https://www.ohada.org/wp-content/uploads/2023/04/SYCEBNL-GUIDE-D-APPLICATION.pdf (corrobore plusieurs numeros, ex. 1041, 1417, 4731, 7041-7046, 7542, 8421). | OFFICIEL (numeros) |

Limites : les deux listes sont des pages SCANNEES, extraites par OCR (tesseract, 2 passes a 250/400 dpi, coherence hierarchique parent/enfant et classe controlee). Les NUMEROS a 2-3 chiffres sont fiables (aucun orphelin apres correction manuelle de 503, 526, 908, dont l en-tete etait illisible mais les enfants presents). Les LIBELLES sont une transcription normalisee (accents/casse retablis par regles) : relecture requise avant import. Les comptes a 4 chiffres sont a ~97 % (quelques lignes perdues par l OCR, ex. 5211/5711/7711 non retrouves : A CONFIRMER). SYSCOHADA classe 9 analytique (92-99) : non confirme (OCR incomplet) -> exclu des fichiers. L ancien AUDCIF 2000 (PCGO) a ete modifie : 191 intitules changes, 188 comptes crees, 44 supprimes (ohada.com).

## 2. Chiffres - SYSCOHADA revise (plan officiel vs base)

Officiel (OCR) : 77 comptes a 2 chiffres, 421 a 3 chiffres, 868 a 4 chiffres (total 1366). Base : `plan-comptable.yml` = 86 comptes (+10 classes ; le "96" du grep inclut les classes), identique UEMOA/CEMAC/RDC (seuls organisation/devise differ). Extension SFD = 59 comptes.

| Classe | 2 ch. officiel | 3 ch. officiel | 3 ch. dans base (meme code) | dont libelle conforme | 3 ch. manquants | 4 ch. officiel | 4 ch. en base |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 62 | 6 | 1 | 56 | 81 | 0 |
| 2 | 9 | 62 | 13 | 1 | 49 | 226 | 0 |
| 3 | 9 | 40 | 6 | 0 | 34 | 37 | 0 |
| 4 | 10 | 66 | 12 | 3 | 54 | 182 | 0 |
| 5 | 10 | 42 | 3 | 1 | 39 | 27 | 0 |
| 6 | 10 | 57 | 16 | 2 | 41 | 198 | 0 |
| 7 | 8 | 41 | 6 | 1 | 35 | 82 | 0 |
| 8 | 9 | 43 | 2 | 0 | 41 | 5 | 0 |
| 9 | 2 | 8 | 1 | 1 | 7 | 30 | 0 |
| Total | 77 | 421 | 65 | 10 | 356 | 868 | 0 |

Couverture reelle a 3 chiffres : 10 / 421 (2.4 %). Aucun compte a 4 chiffres officiel en base. Classe 3 : 6 codes dont 0 conforme ; classes 2 (immobilisations) et 4 (tiers) : incoherentes avec l officiel.

### 2.1 Comptes de la base dont le numero existe dans l officiel mais avec un AUTRE sens (CONTREDISENT le plan officiel)

| Code | Libelle en base | Libelle officiel (OCR) |
|---|---|---|
| 102 | Capital souscrit non appelé | Capital par dotation |
| 105 | Primes d'émission | Primes liees au capital social |
| 106 | Réserves légales | Écarts de réévaluation |
| 121 | Dettes obligataires | Report a nouveau crediteur |
| 130 | Provisions pour risques et charges | Résultat en insance d’affectation |
| 211 | Frais d'établissement | Frais de développement |
| 221 | Terrains | Terrains agricoles et forestiers |
| 223 | Constructions | Terrains batis |
| 224 | Aménagements des constructions | Travaux de mise en valeur des terrains |
| 226 | Autres immobilisations corporelles | Terrains aménagés |
| 227 | Immobilisations corporelles en cours | Terrains mis en concession |
| 231 | Titres de participation | Bâtiments industriels, agricoles, administratifs et commerciaux sur sol propre |
| 232 | Créances rattachées à des participations | Bâtiments industriels, agricoles, administratifs et commerciaux sur sol d’autrui |
| 233 | Autres immobilisations financières | Ouvrages d’infrastructure |
| 241 | Dépréciations des immobilisations incorporelles | Matériel et outillage industriel et commercial |
| 242 | Dépréciations des immobilisations corporelles | Matériel et outillage agricole |
| 243 | Dépréciations des immobilisations financières | Matériel d'emballage recuperable et [identifiable |
| 311 | Matières premières et fournitures | Marchandises a |
| 321 | Marchandises | Matières a |
| 331 | Produits en cours | Matières consommables |
| 341 | Produits finis | Produits en cours |
| 351 | Stocks en transit | Etudes en cours |
| 361 | Dépréciations des stocks | Produits finis a |
| 402 | Fournisseurs - Factures non parvenues | Fournisseurs, effets a payer |
| 416 | Clients douteux ou litigieux | Créances clients litigieuses ou douteuses |
| 421 | Personnels - Salaires à payer | Personnel, avances et acomptes |
| 422 | Personnels - Congés à payer | Personnel, remunerations dues |
| 442 | État - TVA à payer | Etat, autres impôts et taxes |
| 443 | État - Autres impôts et taxes | Etat, t.v.a. facturee |
| 451 | Organismes sociaux - Cotisations à payer | Operations avec les organismes africains |
| 461 | Associés - Apports en capital | Apporteurs, operations sur le capital |
| 467 | Débiteurs divers | Apporteurs restant du sur capital appele |
| 512 | Banques comptes épargne | Effets a l'encaissement |
| 541 | Crédits court terme obtenus | Options de taux d'interet |
| 603 | Achats fournitures et emballages | Variations des stocks de biens achetes |
| 612 | Cotisations sociales patronales | Transports sur ventes |
| 613 | Autres charges de personnel | Transports pour le compte de tiers |
| 621 | Transports de marchandises | Sous-traitance generale |
| 622 | Transports de personnels | Locations, charges locatives |
| 623 | Services externes | Redevances de location acquisition |
| 624 | Loyers et locations | Entretien, reparations, remise en État et maintenance |
| 625 | Communications et télécommunications | Primes d'assurance |
| 626 | Assurances | Etudes, recherches et documentation |
| 627 | Services financiers | Publicite, publications, relations publiques |
| 628 | Contributions et cotisations | Frais de telecommunications |
| 631 | Impôts et taxes | Frais bancaires |
| 641 | Matières et fournitures consommables | Impôts et taxes directs |
| 651 | Dotations aux dépréciations | Pertes sur créances clients et autres débiteurs |
| 702 | Ventes de services | Ventes de produits finis |
| 703 | Produits des activités annexes | Wventes de produits intermediaires |
| 704 | Rabais, remises, ristournes | Ventes de produits residuels |
| 751 | Revenus immobiliers | Profits sur créances clients et autres débiteurs |
| 752 | Revenus des placements financiers | Quote-part de résultat sur operations faites en commun |
| 811 | Produits extraordinaires | Immobilisations incorporelles |
| 821 | Éléments fiscaux | Immobilisations incorporelles |

=> 55 contradictions. Exemples graves : 106 (base "Reserves legales", officiel Ecarts de reevaluation ; reserve legale = 111), 121/130 (dettes obligataires / provisions au lieu de report a nouveau / resultat en instance), 231-233, 241-243 (titres/depreciations au lieu de batiments/materiel), 311-361 (stocks), 401-467, 512, 541, toute la serie 6xx (611-628, 631, 641, 651), 703/704, 751/752, 811/821. Les codes ok : 101, 213, 401, 411, 441, 521, 601, 602, 701, 901.

### 2.2 Comptes de la base qui N EXISTENT PAS dans l officiel (numeros non attribues)

| Code | Libelle en base | Remarque |
|---|---|---|
| 107 | Réserves statutaires | officiel 112 reserves statutaires |
| 108 | Autres réserves | officiel 118 autres reserves |
| 110 | Gains et pertes des exercices antérieurs | inexistant (report a nouveau = 12x) |
| 119 | Résultats nets de l'exercice | officiel 13x (131/139) |
| 120 | Emprunts auprès des établissements de crédit | 12 = Report a nouveau ; emprunts = 16x |
| 122 | Autres emprunts | idem |
| 140 | Fonds dédiés | 14 = subventions d investissement |
| 150 | Subventions d'investissement | 15 = provisions reglementees |
| 417 | Dépréciations sur clients | officiel 416 (4161/4162) / 491 |
| 468 | Créditeurs divers | officiel 471/4712 |
| 511 | Banques comptes courants | officiel 521 |
| 531 | Placements à court terme | officiel 50x |
| 611 | Salaires et traitements | officiel 66x (661) |
| 653 | Dotations aux provisions | officiel 659 |
| 753 | Revenus des autres placements | officiel 77x |
| 761 | Gains de change | officiel 776 gains de change |
| 762 | Produits financiers divers | officiel 77x |
| 763 | Produits divers | officiel 75x |
| 801 | Charges extraordinaires | 8 = HAO : 83x |
| 911 | Engagements donnés | officiel 9xx : 90x/91 + OCR 911 non confirme |
| 921 | Comptes analytiques de coûts | analytique 92-99 : A CONFIRMER |

### 2.3 Extension SFD (`plan-comptable-sfd-extension.yml`) - acceptable ou contradictoire ?

Regle retenue : OHADA autorise des SUBDIVISIONS (codification de base limitee a 4 chiffres, l entite peut ouvrir toute subdivision necessaire ; art. Structure du plan de comptes) a condition de RESPECTER numeros et intitules des comptes officiels. Un code est donc ACCEPTABLE s il (a) n est pas attribue dans la liste officielle et (b) sert a subdiviser un compte parent de sens compatible. CONTRADICTOIRE si le numero est officiel avec un autre sens, ou si le parent a un autre sens.

| Code ext. | Libelle ext. | Verdict | Motif / compte officiel |
|---|---|---|---|
| 1011 | Capital souscrit appele | CONTRADICTOIRE | 1011 officiel = Capital souscrit, non appele (1012 appele non verse, 1013 appele verse) |
| 111 | Reserve legale | OFFICIEL | 111 = Reserve legale |
| 281 / 291 | Amort./Deprec. immo. corporelles | CONTRADICTOIRE | 281/291 officiel = immobilisations INCORPORELLES ; corporelles = 283-284 / 293-294 |
| 4111 | Credits a court terme | CONTRADICTOIRE | 4111 officiel = Clients |
| 4112 | Credits a moyen terme | CONTRADICTOIRE | 4112 = Clients - Groupe |
| 4113 | Credits a long terme | ACCEPTABLE (sous 411 Clients) | 4113 non attribue ; a documenter comme subdivision de 411 |
| 4116 / 4117 / 4118 | Depots a terme, comptes bloques, epargne institutionnels | CONTRADICTOIRE | 4116 reserve de propriete, 4117 retenues de garantie, 4118 degrevement TVA ; de plus une epargne (dette) n a pas sa place en 411 (creances clients) |
| 412 / 4121 / 4122 | Credits en souffrance et sous-comptes | CONTRADICTOIRE | 412 = Clients, effets a recevoir ; creances douteuses/litigieuses = 416 (4161 litigieuses, 4162 douteuses) |
| 4123 | Creances contentieuses | NON ACCEPTABLE | 4123 libre mais parent 412 (effets) incompatible ; utiliser 416x |
| 491 / 4911 / 4912 | Provisions creances douteuses | ACCEPTABLE avec reserve | 491 = Depreciations des comptes clients ; 4911 litigieuses / 4912 douteuses officiels : renommer en "Depreciations" (le terme provisions designe 19x/49x pour risques) |
| 4913 | Provisions contentieuses (100 %) | ACCEPTABLE (sous 491) | 4913 non attribue |
| 5211 / 5212 | Banque principale/secondaire | A CONFIRMER | 521 = Banques locales ; 5211 attribue dans le guide SYCEBNL (Banques en monnaie nationale) -> probable conflit ; 5215 = devises |
| 5521 / 5522 | Orange Money / MTN marchand | ACCEPTABLE | 552 = Monnaie electronique - telephone portable (3 ch. sans subdivisions listees) |
| 571 / 5711 / 5712 | Caisse siege / principale / courantes | ACCEPTABLE | 571 = Caisse siege social ; 5711/5712 non retrouves (A CONFIRMER) |
| 572 / 5721 | Caisses agences | 572 ACCEPTABLE ; 5721 CONTRADICTOIRE | 572 = Caisse succursale A ; 5721 officiel = en monnaie nationale |
| 604 | Achats d etudes et prestations | CONTRADICTOIRE | 604 = Achats stockes de matieres et fournitures ; etudes/prestations = 6057 |
| 605 | Fournitures non stockables | ACCEPTABLE | 605 = Autres achats (6051 eau, 6052 electricite, 6055 bureau) |
| 615 | Entretien et reparations | CONTRADICTOIRE | 61 = Transports ; entretien/reparations = 624 |
| 619 | Redevances brevets/licences | CONTRADICTOIRE | officiel 634 (62/63 services exterieurs) |
| 644 | Impots et taxes indirects | CONTRADICTOIRE | officiel 645 Impots et taxes indirects (644 non attribue : doublon a eviter) |
| 646 | Droits d enregistrement et timbre | ACCEPTABLE | 646 = Droits d enregistrement ; timbre = 6462 |
| 658 | Charges diverses d exploitation | ACCEPTABLE | 658 = Charges diverses |
| 660 | Charges exceptionnelles de gestion | CONTRADICTOIRE | 66 = Charges de personnel ; charges HAO = 83x |
| 671 | Interets des emprunts | OFFICIEL | 671 = Interets des emprunts |
| 672 / 6721 | Interets sur depots membres | CONTRADICTOIRE | 672 = Interets dans loyers de location-acquisition ; interets sur depots/avances = 674 (6741 Avances recues et depots crediteurs) |
| 681 | Dotations aux amortissements | ACCEPTABLE | 681 = Dotations aux amortissements d exploitation |
| 691 | Impots sur les benefices | CONTRADICTOIRE | 691 = Dotations aux provisions d exploitation ; impots sur le resultat = 89 (891) |
| 7011 / 7012 | Frais d ouverture / tenue de compte | CONTRADICTOIRE | 7011/7012 = Ventes de marchandises dans / hors Region ; services = 706 (7061...) |
| 706 / 707 | Autres prestations / produits accessoires | ACCEPTABLE | 706 = Services vendus ; 707 = Produits accessoires (identique) |
| 710 / 711 | Commissions epargne / dossier credit | CONTRADICTOIRE | 71 = Subventions d exploitation (711 sur produits a l export) ; commissions = 706 ou 7072 |
| 758 | Autres produits d exploitation | ACCEPTABLE | 758 = Produits divers |
| 771 / 7711 / 7712 / 7713 | Interets sur credits (CT/MT/LT) | 771 ACCEPTABLE ; 7712/7713 CONTRADICTOIRES | 771 = Interets de prets et creances diverses ; 7712 = Interets de prets, 7713 = sur creances diverses ; 7711 non retrouve (A CONFIRMER) |
| 772 / 7721 | Commissions sur credits | CONTRADICTOIRE | 772 = Revenus de participations et autres titres immobilises |
| 773 | Interets de retard | CONTRADICTOIRE | 773 = Escomptes obtenus ; interets de retard = 771/7713 ou 774 |
| 774 | Produits des placements | OFFICIEL | 774 = Revenus de placement |
| 471 | Comptes transitoires / d attente | A CONFIRMER | 471 officiel = Debiteurs et createurs divers (4711 debiteurs, 4712 crediteurs) ; compte d attente = sous-comptes de 471 |
| 791 | Reprises de provisions | ACCEPTABLE | 791 = Reprises de provisions et depreciations d exploitation |
| 130000 | Resultat en instance d affectation | ACCEPTABLE | subdivision 6 ch. de 130 (1301 benefice / 1309 perte officiels) |
| 458100 | Associes - dividendes a payer | CONTRADICTOIRE | 458 = organismes internationaux, subventions a recevoir ; dividendes = 465 |

Bilan : sur ~59 comptes d extension, ~14 sont OFFICIELS/ACCEPTABLES comme subdivisions ; ~25 contredisent le plan officiel (a deplacer vers la bonne branche : credits -> 411x/416x ; interets/commissions -> 706/7071/774 ; impots -> 891). Zones libres a utiliser pour les extensions propres : numeros de 4 chiffres non attribues sous un parent de sens compatible (ex. 4113 sous 411, 5521 sous 552).

## 3. SYCEBNL - plan officiel (JO OHADA 15/03/2023)

Officiel (OCR) : 76 comptes a 2 chiffres, 368 a 3, 650 a 4, 18 a 5 chiffres (total 1112). Meme squelette que SYSCOHADA (classes 1-8 identiques) mais : classe 1 = Dotation (10), fonds affectes (16), fonds reportes (17) ; 20 = immobilisations destinees a la vente (dons/legs) ; 34/38 dons en nature ; 41 = Adherents, clients-usagers ; 45 fondateurs/apporteurs ; 46 bailleurs/fonds d administration ; 70 = Revenus (704x dons, cotisations 701) ; **classe 9 = Contributions volontaires en nature** (90 emplois, 91 contributions), la compta analytique 92-99 etant facultative.

Classes officielles : 1 Ressources durables | 2 Actif immobilise | 3 Stocks | 4 Tiers | 5 Tresorerie | 6 Charges des activites ordinaires | 7 Produits des activites ordinaires | 8 Autres charges et produits (HAO) | 9 Contributions volontaires en nature.

| Comptes 2 chiffres officiels SYCEBNL (OCR, a relire) |
|---|
| 10 Dotation ; 11 Réserves ; 12 Report a nouveau ; 13 Résultat net de l'exercice ; 14 Subventions d’investissement ; 15 Provisions reglement || s et fonds assimilés ; 16 Fonds affectes et provenant de dons ou legs d’immobilisations ; 17 Fonds reportes ; 18 Emprunts et dettes assimilées ; 19 Provisions pour risques et charges ; 20 Immobilisations destinées à la vente provenant de dons et legs non encore reçus et usufruit temporaire ; 21 Immobilisations incorporelles ; 22 Terrains ; 23 Batiments, installations techniques et agencements ; 24 Materiel, mobilier et actifs biologiques ; 25 Avances et acomptes verses sur immobilisations ; 26 Titres de participation ; 27 Autres immoblisations financières ; 28 Amortissements ; 29 Dépréciations des immobilisations ; 31 Biens lies a l’activite ; 32 Marchandises, matières premières et fournitures liees ; 33 Autres approvisionnements ; 34 Dons en nature ; 35 Produits et services en cours ; 36 Produits finis ; 37 Stocks en cours de route , en consignation, ou en depot ; 38 Dons en nature hao ; 39 Dépréciations des stocks et des productions en cours ; 40 Fournisseurs et comptes rattachés ; 41 Adherents, clients-usagers et comptes rattachés ; 42 Personnel ; 43 Organismes sociaux ; 44 État et collectivités publiques ; 45 Fondateurs, apporteurs et comptes courants ; 46 Bailleurs, État et autres organismes, fonds d’ administration ; 47 Débiteurs et créditeurs divers ; 48 Créances et dettes dons hors activités ordinaires (h.a.o.) ; 49 Dépréciations et provisions pour risques et charges a court terme (tiers) (tiers) ; 50 Titres de placement ; 51 Valeurs a encaisser ; 52 Banques ; 53 Établissements financiers et assimilés ; 55 Instruments de monnaie electronique ; 56 Banques, credits de trésorerie ; 57 Caisse ; 58 Virements internes ; 59 Dépréciations et provisions pour risques et charges a court terme ; 60 Achats et variations de stocks ; 61 Transports ; 62 Services extérieurs ; 63 Autres services extérieurs ; 64 Impôts et taxes ; 65 Autres charges ; 66 Charges de personnel ; 67 Frais financiers et charges assimilées ; 68 Dotations aux amortissements ; 69 Dotations aux provisions et aux dépréciations ; 70 Revenus ; 71 Subventions d’exploitation ; 72 Production immobilisée ; 73 Variations des stocks de biens produits ; 75 Autres produits ; 77 Revenus financiers et produits assimilés ; 78 Transferts de charges ; 79 Reprises de provisions, de dépréciations et autres ; 81 Valeurs comptables des cessions d’ immobilisations ; 82 Produits des cessions d’immobilisations ; 83 Charges hors activités ordinaires ; 84 Revenus hors activités ordinaires ; 85 Dotations hors activités ordinaires ; 86 Reprises d'amortissements, provisions et dépréciations hao ; 87 Variations de stocks de dons en nature HAO ; 88 Subventions d’equilibre ; 90 Emplois des contributions volontaires en nature ; 91 Contributions volontaires en nature |

Non retrouve par OCR : 30, 54, 74, 76 (A CONFIRMER, peut-etre non attribues).

### 3.1 Etat de la base SYCEBNL

- `uemoa/sycebnl/plan-comptable.yml` : 53 comptes, libelle de norme "Systeme Comptable de Base pour les Etablissements de Microfinance" = **plan de type microfinance invente, sans rapport avec le SYCEBNL**. 0 / 53 codes avec le libelle officiel (ex. 101 "Capital social" vs officiel 101 "Dotation non consomptible sans droit de reprise" ; 241-243 "credits" vs officiel materiel ; 410-413 "epargne" vs officiel adherents/clients-usagers). Les 24 comptes restants n existent pas dans l officiel. Il ne contient AUCUN compte propre aux EBNL (dotation 10x, fonds affectes 16x, fonds reportes 17x, dons 704x, cotisations 701, contributions volontaires 90/91).
- `cemac/sycebnl/plan-comptable.yml` : 1 seule entree (en-tete), aucun compte ; `cemac/sycebnl` n a pas de plan utilisable.
- Manquant : 368 comptes a 3 chiffres (tous) dans `sycebnl_manquants.yml`, plus ~650 a 4 chiffres dans le CSV. Les 53 codes en base entrent en collision de numero avec l officiel (signales en commentaire).
- Recommandation : remplacer integralement le plan SYCEBNL par l officiel ; ne pas reutiliser le fichier actuel.

## 4. Differences entre pays (SYSCOHADA)

- UEMOA / CEMAC / RDC : meme Acte uniforme, MEME plan comptable general (AUDCIF 2017 directement applicable dans les 17 Etats-Parties, pas de variante nationale du plan de comptes). Les 3 fichiers `plan-comptable.yml` ont les memes 86 codes ; seuls organisation et devise (XOF / XAF / CDF) varient : coherent.
- RDC : membre OHADA ; le SYSCOHADA revise est applicable depuis le 01/01/2018 comme dans tous les Etats-Parties (date generale OHADA : OFFICIEL ; texte congolais de transposition : A CONFIRMER, non trouve). `rdc/syscohada/metadata.yml` (version "2017") et `etats-financiers.json` (base legale "applicable depuis le 01/01/2018") sont coherents. Hors OHADA : IMF/COOPEC = PCCI et banques = GCEC (plans sectoriels RDC), banques UEMOA/CEMAC = plans BCEAO/COBAC.
- CEMAC : `metadata.yml` devise XAF ; SFD CEMAC = PCEMF/COBAC (hors perimetre de ce rapport). UEMOA : SFD = referentiel BCEAO (`ref.txt`, hors perimetre).
- SYCEBNL : meme acte pour les 17 Etats ; applicable 01/01/2024. Pas de variante pays.

## 5. Priorites

1. Corriger les 52 contradictions de codes (2.1) avant tout import : un compte avec le mauvais numero fausse bilan/resultat (etats financiers SYSCOHADA indexes sur les numeros officiels).
2. Ajouter les 356 comptes a 3 chiffres (puis 868 a 4 chiffres, notamment 4111-4118, 4161/4162, 6xx/7xx utilises par les modules) : `syscohada_manquants.yml` (sens indicatif a valider).
3. Re-situer l extension SFD : credits -> 411/416 ; interets -> 7712/774 ; commissions -> 706x/7072 ; impots -> 891 ; cf. 2.3.
4. SYCEBNL : remplacer par le plan officiel 2023 (`sycebnl_manquants.yml` + CSV).
5. Relire les libelles OCR (accents/casse) et completer les lignes 4 chiffres perdues (5211, 5711, 7711...) en comparant au PDF p.219-274 / p.76-105.
