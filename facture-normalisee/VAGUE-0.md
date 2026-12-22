# EDIP-1137 — Facture normalisée électronique : vague 0 (sources)

Lecture de toutes les URL : **2026-12-22**. Statuts : **[V]** vérifié (2 sources concordantes, ou 2 documents officiels distincts) ; **[NV]** non vérifié (source unique, même officielle, ou rien trouvé) ; **[D]** désaccord entre sources. Les repères `[Sn]` renvoient à la liste finale. Ce document n'est pas un avis juridique.

## 1. Résumé

- **Socle serveur** (suivi de certification, référence saisie à la main, réglage par pays, avoir lié, lecture par d'autres modules) : **pas bloqué** pour le développement. Il faut y intégrer les contraintes de la section 3.a. Réserve commerciale : au Bénin et en RDC, un logiciel de facturation doit être homologué avant toute utilisation.
- **Raccordement API Côte d'Ivoire** : **bloqué**. Pas d'accès d'essai, agrément éditeur réservé aux résidents fiscaux ivoiriens, aucun comportement officiel en cas d'indisponibilité, contrat d'API incomplet (section 3.b).

| Pays | Texte principal | Obligation | Concernés | Logiciel tiers | Indisponibilité | Conservation |
|---|---|---|---|---|---|---|
| Côte d'Ivoire (FNE) | Arrêté n° 0337 du 09/05/2025 | 2025, papier clos en déc. 2025 – févr. 2026 [V] | Toutes entreprises, sauf dispenses art. 145 LPF | API REST ; validation DGI ; agrément éditeur | Rien trouvé [NV] | 10 ans [V] |
| RDC (DEF / SFE) | Décret 23/10 ; arrêtés 033, 034, 016 | 01/12/2025 [V] | Assujettis à la TVA | SFE homologué + MCF ou e-MCF ; spécifications non publiques | Dispositif de secours ; régularisation 48 h [NV] | 10 ans (OHADA) [NV] |
| Bénin (MECeF / e-MECeF) | CGI 2026, art. 481, 482, 502 | Généralisation 02/12/2019 [NV] | IS, IBA, TPS ou TVA | API e-MCF publique ; SFE homologué | Machine de remplacement ; dérogation du DG [V] | 10 ans [V] |
| Togo (FEC) | LPF art. 62 (loi n° 2025-002) | Loi en vigueur 01/01/2026 ; **date effective non fixée** | Ventes entre redevables de la TVA | Spécifications non publiées | Non défini [V] | 10 ans [V] |

## 2. Détail par pays

### 2.1 Côte d'Ivoire

**Texte et dates**
- [V] Arrêté n° 0337 du 09 mai 2025, modalités de la facturation normalisée électronique ; référence complète `0337/MFB/DGI/…` [S1][S2][S8]. Base : annexe fiscale 2025, CGI art. 384-385, LPF art. 144 et suiv. [S3][S8]. Le texte lu en S1 est un scan à reconnaissance de caractères médiocre : le relire sur l'original avant de citer un article mot à mot.
- [V] Calendrier de l'arrêté (art. 8) : réel normal au plus tard 01/06/2025, réel simplifié 01/07/2025, microentreprises 01/08/2025 [S1][S9].
- [V] Fin du papier : 01/12/2025 (réel), 11/12/2025 (microentreprises), 13/02/2026 (entreprenant, opérations entre entreprises ou avec l'État). Seule la FNE justifie une charge et la déduction de TVA [S6][S10].
- [V] Contrôle national FNE/RNE à partir du 01/09/2026 [S11][S10].

**Concernés**
- [V] Toute entreprise en activité, sauf exceptions de l'art. 145 LPF (services publics eau/électricité/téléphone, pharmacies, banques, assurances, stations-service, transports concédés, entreprises sans installation en CI, etc.) [S5][S8]. Une banque est dispensée ; la situation d'une IMF (SFD) n'est écrite nulle part [NV].
- [V] Trois voies : plateforme web, API, terminal TERNE (reçu RNE) [S1][S5]. L'API est une procédure d'exception, sur option et avec accord du DG des impôts [S1][S5][S14].

**Raccordement d'un logiciel** [S4] (version « mai 2025 », identique sur les deux sites de la DGI), recoupé par [S15][S16]
- [V] REST JSON. Essai : `http://54.247.95.108/ws` (HTTP non chiffré, adresse IP). L'URL de production est remise après validation de spécimens (vente, avoir, bordereau) envoyés à support.fne@dgi.gouv.ci.
- [V] `POST {url}/external/invoices/sign` : vente et bordereau d'achat agricole. `POST {url}/external/invoices/{id}/refund` : avoir.
- [V] Authentification `Authorization: Bearer <clé API>`, clé affichée dans « Paramétrage » après validation. [D] Le même document exige « OAuth 2.0 ou certificat » parmi les critères du logiciel.
- [NV] Champs vente obligatoires : `invoiceType` (sale/purchase), `paymentMethod` (cash, card, check, mobile-money, transfer, deferred), `template` (B2B, B2C, B2G, B2F), `isRne` (+ `rne`), `clientNcc` si B2B, `items[]` : `taxes` (TVA 18 %, TVAB 9 %, TVAC 0 % conv., TVAD 0 % légale), `description`, `quantity`, `amount` (prix unitaire HT). Facultatifs : client (nom, téléphone, e-mail), `pointOfSale`, `establishment`, `discount`, `customTaxes`, devise et taux.
- [NV] Avoir : uniquement `items[{id, quantity}]`, avec les **identifiants FNE de la facture et de chaque ligne** reçus à la certification. Aucun avoir de montant, ni hors facture, par l'API. Le guide web confirme que seule la quantité est modifiable [S7] ; la FAQ annonce des avoirs hors facture (« 3R ») sur la plateforme [S5].
- [NV] Réponse : `ncc`, `reference`, `token` (URL de vérification, à convertir en QR), `warning`, `balance_sticker`, `invoice` (id, montants, lignes avec id). La réponse d'avoir ne montre pas d'objet `invoice`.
- [V] Numérotation : NCC + année (2 chiffres) + séquence annuelle ininterrompue ; préfixes A (avoir), P (proforma), B (bordereau). Sticker = visuel FNE + numéro + QR [S1][S7].
- [NV] Erreurs : 400 (corps `message`, `error`, `statusCode`), 401, 500. Pas de codes métier. Rien sur l'idempotence, la relecture d'une facture, les quotas ou les délais.
- [V] **Depuis le communiqué du 14/09/2026** (45 jours) [S12][S10] : NCC client de 8 caractères (7 chiffres + 1 majuscule) ; téléphone à 10 chiffres sans +225 (B2B, B2C, B2G) ; e-mail et téléphone obligatoires en B2B ; devise et taux en B2F ; TVA réservée aux vendeurs au réel ; aucune valeur négative. Sinon suspension de la clé API. [D] Le guide API de mai 2025 donne e-mail et téléphone facultatifs.

**Bac à sable et agrément**
- [V] Environnement d'essai après inscription de l'entreprise sur la plateforme [S4][S15].
- [NV] Agrément éditeur/intégrateur (communiqué du 12/08/2025) : contribuable immatriculé **avec résidence fiscale en Côte d'Ivoire**, attestation de régularité fiscale, inscription FNE, courrier et formulaire ; puis contrôle de conformité des spécimens et contrôle technique dans les locaux du candidat [S13]. Formulaire : en plus, attestation CNPS de moins de 3 mois ; dépôt à agrement.fne@dgi.gouv.ci [S17].

**Indisponibilité**
- [NV] Aucune procédure de secours trouvée (arrêté, guide API, guide utilisateur, FAQ, communiqués). L'arrêté peut contenir un passage illisible à l'OCR. Un éditeur affirme que la DGI « tolère » une transmission différée [S16] : non retenu.
- [NV] Toute manœuvre pour déconnecter volontairement l'installation FNE est assimilée à une résistance à l'impôt (LPF art. 171 bis) [S3].

**Coût, conservation, sanctions**
- [V] Sticker : 20 FCFA TTC par FNE ; RNE 0 à 25 FCFA [S5][S10]. Solde épuisé : 48 h de tolérance puis blocage [S5][S10].
- [V] Conservation : 10 ans (CGI art. 49 ; AUDCIF OHADA art. 24) [S18][S19].
- [V] Facture non émise : 10 000 FCFA (entreprenant, micro), 30 000 (réel simplifié), 50 000 (réel normal) ; cumul par contrôle plafonné à 500 000 / 3 000 000 / 10 000 000 ; amende non payée sous 72 h : fermeture [S20][S21].
- [NV] Sanction d'une facture émise mais non conforme (LPF art. 13 quater) : montant non relu [S8].

### 2.2 République démocratique du Congo

- [V] Base : ordonnance-loi 10/001 (TVA), art. 58, 59 ter, 59 quater, 74 quater à decies ; décret n° 23/10 du 03/03/2023 [S22][S23][S24]. Obligation depuis le 01/12/2025, tous les assujettis à la TVA [S23][S25].
- [D] Date de début des sanctions : 15/05/2026 [S25] ; [S23] indique qu'aucun texte officiel ne date la fin des moratoires, et que la DGI dit l'obligation pleinement effective (communiqué 01/043 du 05/10/2026).
- [V] Un système de facturation d'entreprise, acheté **ou développé en interne**, doit respecter les spécifications DGI et être homologué avant toute utilisation ; inaltérabilité, sécurisation, conservation, archivage [S22][S23].
- [NV] Toute modification du logiciel impose une nouvelle homologation ; seuls des opérateurs de droit congolais inscrits au RCCM peuvent vendre des SFE ; dossier avec fichiers d'installation ; décision sous 30 jours ouvrables [S23].
- [V] La facture porte l'identifiant du dispositif, le code d'authentification de la transaction et un code QR [S24][S23].
- [V] API : aucune spécification publique du dialogue SFE ↔ MCF / e-MCF ; documentation remise aux candidats à l'homologation (portail `developper.dgirdc.cd`) [S23][S26]. Endpoints, authentification, champs, codes d'erreur : **[NV], rien à coder**.
- [NV] Avoir normalisé : circulaire n° 004/2024 (texte non lu, PDF inaccessible à l'extraction) ; registre spécial des avoirs [S23][S27].
- [NV] Indisponibilité (arrêté 033) : dispositif de secours obligatoire ; ventes non facturées pour perte de connexion à régulariser sous 48 h [S23].
- [NV] Conservation : 10 ans (droit OHADA [S19], la RDC étant membre ; durée fiscale propre non lue).
- [V] Sanctions : transaction sans facture normalisée, 5 fois la TVA, minimum 10 000 000 CDF par facture (récidive : 10 fois, minimum 50 000 000) ; éditeur ou entreprise sans homologation, 50 000 000 CDF (100 000 000) ; modification frauduleuse, 10 000 000 CDF par facture [S22][S23].

### 2.3 Bénin

- [V] CGI 2026, art. 481 : toute transaction d'une personne soumise à l'IS, à l'IBA, à la TPS ou à la TVA fait l'objet d'une facture normalisée. Art. 482 : émise et transmise par une machine certifiée (unité ou système homologué relié à un module de contrôle, matériel ou dématérialisé) [S28][S29].
- [NV] Généralisation lancée le 02/12/2019 [S30].
- [V] Tout système de facturation, vendu ou développé pour soi, doit être homologué avant utilisation (art. 482-3) [S28][S29].
- [V] API e-MCF publique [S31][S32] : base d'essai `https://developper.impots.bj/sygmef-emcf` ; `Authorization: Bearer <JWT>` ; `GET /api/invoice` (état, demandes en attente), `POST /api/invoice` (réponse `uid`, totaux, `errorCode`, `errorDesc`), `PUT /api/invoice/{uid}/confirm` ou `/cancel`, `GET /api/invoice/{uid}`, `GET /api/info/{status,taxGroups,invoiceTypes,paymentTypes}`.
- [V] Champs : `ifu`, `type` (FV, FA, EV, EA), `items` (name, price **entier**, quantity, taxGroup A à F), `client`, `operator`, `payment`, `aib`, `reference` (avoir). Retour de confirmation : `codeMECeFDGI`, `qrCode`, `nim`, `counters`, `dateTime` [S31][S32].
- [V] L'avoir référence le code de la facture d'origine [S33][S34].
- [NV] Délai d'environ 2 minutes pour confirmer [S35] ; table des codes d'erreur non obtenue (spécification DGI du 15/01/2021 inaccessible).
- [V] Compte développeur sur demande (`/sygmef-emcf/registration`), examen DGI, accès annoncé sous 72 h [S36] ; l'homologation reste distincte [S28][S29].
- [V] Indisponibilité : prévenir aussitôt la DGI et le fournisseur, facturer sur un système de remplacement ; si le DG autorise exceptionnellement une facturation non normalisée, ressaisir ensuite toutes les ventes dans la MECeF [S33][S37].
- [V] Conservation : 10 ans (CGI art. 480) [S28][S19].
- [V] Sanctions (art. 502) : 5 fois le montant non facturé, minimum 500 000 FCFA par facture, plafonds 500 000 / 2 M / 5 M selon la taille ; récidive : 10 fois, minimum 1 M, plafonds 1 M / 5 M / 10 M, fermeture de 3 mois possible ; éditeur non homologué : 5 M (10 M) ; modification du système : 1 M par facture [S28][S29].

### 2.4 Togo

- [V] Loi n° 2025-002 du 31/12/2025 (LF 2026) : LPF art. 62 réécrit, facture électronique certifiée entre redevables de la TVA, en vigueur au 01/01/2026 ; en attendant la mise en œuvre effective, la facture normalisée papier (art. 64) reste en usage [S38][S39].
- [D] Texte d'application : arrêté n° 029/MFB/CAB/UPF du 19/02/2026 cité par le patronat [S40] ; [S38] dit qu'aucune date ni modalité technique n'est publiée. L'arrêté n'a pas été lu.
- [V] Le logiciel de l'entreprise pourra être interfacé ; certification avant remise au client ; QR code, numéro unique, empreinte (hash) [S40][S41].
- [V] API, agrément, calendrier, mode secours : **non publiés** [S38][S39][S41].
- [V] Conservation 10 ans (LPF art. 63 ; FEC sous forme électronique) [S38][S40].
- [NV] Facture normalisée non utilisée : 100 000 FCFA par facture (LPF art. 124) ; mentions et vignette [S38].

## 3. Points bloquants

### 3.a Socle serveur — aucun point bloquant ; contraintes à intégrer

1. **Référence manuelle ≠ certification.** Elle sert au suivi. EDIP ne doit ni dessiner un sticker ou un QR, ni présenter son PDF comme facture normalisée.
2. **États** : à certifier, en cours, certifiée, rejetée, **résultat inconnu** (l'API CI n'a ni idempotence ni relecture documentées : un renvoi automatique après délai dépassé peut doubler une facture).
3. **Données à stocker** : référence officielle, URL/jeton de vérification ou contenu QR, date-heure de certification, identifiant du dispositif (NIM/DEF), compteurs, identifiant plateforme de la facture **et de chaque ligne**, environnement (essai/production), mode (saisi à la main / API). Ne pas limiter à une seule « référence ».
4. **Avoir** : lien vers la facture d'origine et ses lignes, quantités positives bornées. En CI, un avoir par API est impossible sur une facture saisie à la main (identifiants de lignes inconnus). Les avoirs de prix ou remises hors facture ne passent pas par l'API.
5. **Réglage par pays** : obligation, date, régime du vendeur (TVA réservée au réel en CI), codes de taxe, identifiant fiscal du client, arrondi (prix entiers au Bénin).
6. **Conservation 10 ans**, sans suppression ni modification d'un document certifié.
7. **Commercialisation** (hors développement du socle) : Bénin et RDC exigent l'homologation du système de facturation avant utilisation, sous amende visant aussi l'éditeur. Savoir si un socle « à saisie manuelle » est un système de facturation à homologuer : **non tranché [NV]**.

### 3.b Raccordement API Côte d'Ivoire — bloquant

| # | Point | Pourquoi ça bloque |
|---|---|---|
| B1 | Pas d'accès d'essai : entreprise à inscrire, avec NCC, sur la plateforme d'essai | Aucun appel réel vérifiable ; contrat non testé |
| B2 | Agrément éditeur réservé aux résidents fiscaux ivoiriens [NV, S13] | Entité locale, partenaire agréé, ou raccordement « entreprise par entreprise » à confirmer par la DGI |
| B3 | Indisponibilité : aucune règle officielle trouvée | Impossible de décider entre bloquer la vente, mettre en file, ou basculer sur la plateforme web/TERNE |
| B4 | Guide API daté de mai 2025, antérieur aux exigences du 14/09/2026 | Formats et champs obligatoires réels incertains |
| B5 | Idempotence, relecture, codes d'erreur métier, quotas non documentés | Risque de doublons certifiés (numérotation ininterrompue) |
| B6 | URL de production remise au cas par cas ; essai en HTTP non chiffré | Configuration par client ; n'envoyer aucune donnée réelle en essai |

## 4. Questions à poser à un humain

1. Avons-nous (ou un client pilote) une entreprise ivoirienne avec NCC pouvant s'inscrire sur la plateforme d'essai FNE et nous confier un accès ?
2. Visons-nous l'agrément éditeur (résidence fiscale ivoirienne requise) ou un partenaire local ? À confirmer auprès de agrement.fne@dgi.gouv.ci : un éditeur étranger peut-il équiper un client qui fait valider son propre interfaçage ?
3. Question à la DGI CI (support.fne@dgi.gouv.ci) : procédure en cas d'indisponibilité, renvoi après délai dépassé, relecture d'une facture, version à jour du guide API.
4. Les SFD/IMF clients sont-ils couverts par la dispense « banques » de l'art. 145 LPF ? (conseil fiscal)
5. RDC et Bénin : accepte-t-on d'engager une homologation ? Un juriste doit dire si le socle manuel y est déjà soumis.
6. Ordre des pays après la CI : le Bénin a une API publique et testable ; la RDC exige d'abord un dossier d'homologation.
7. Togo : qui peut obtenir l'arrêté 029/MFB/CAB/UPF ?

## Sources (lues le 2026-12-22)

`fne` = https://www.fne.dgi.gouv.ci

- S1 `fne`/documents/arrete_0337_modalites_fne_2025.pdf
- S2 `fne`/textes.php
- S3 `fne`/documents/annexe-fiscale.pdf (intitulé « projet d'annexe fiscale 2025 »)
- S4 `fne`/documents/FNE-procedureapi.pdf ; même contenu : https://www.dgi.gouv.ci/assets/documents/FNE-procedureapi.pdf
- S5 `fne`/faq.php
- S6 `fne`/uploads/communiques/pdf_69793fb80d317_FIN_DE_L_USAGE_DE_LA_FACT_NOR_PHYSIQUE.pdf (27/01/2026)
- S7 `fne`/documents/FNE-Guide%20utilisateur.pdf
- S8 https://inextenso-ci.net/publications/articles/la-facture-normalisee-electronique-fne-en-cote-divoire
- S9 https://www.sage.com/fr-ma/blog/la-fne-en-cote-divoire-guide-complet-sage-cote-divoire
- S10 https://yebdigipay.com/facture-normalisee-electronique-fne
- S11 `fne`/uploads/communiques/pdf_6a90297b2bf0b_communique_controle_fne_210826.pdf
- S12 `fne`/uploads/communiques/pdf_6aa92f4c0b766_COMMUNIQUE_MISE_EN_CONFORMITE_FNE.pdf
- S13 `fne`/uploads/communiques/pdf_689ca778df072_communique_procedure_agrement_editeurs_solution_fne_12_08_25.pdf
- S14 `fne`/uploads/communiques/pdf_6858408c37d36_utilisation.pdf
- S15 https://www.procurahq.ai/resources/guide-fne?lng=en
- S16 https://hela-web.vercel.app/en/docs/fiscal/cote-divoire
- S17 `fne`/documents/Formulaire_agrement_editeurs_integrateurs_solutions.pdf
- S18 https://aici.ci/controle-fiscal-en-cote-divoire-les-precautions-indispensables-pour-les-grands-proprietaires
- S19 https://www.nanan.ai/textes/acte-uniforme-relatif-au-droit-comptable-et-a-l-information-financiere/articles/article-24 ; https://axina.pro/blog/combien-de-temps-conserver-pieces-comptables (lus en extrait de recherche)
- S20 https://dgi.cgici.com/V2026/page-321.html
- S21 https://erooamba.com/posts/fne-facture-normalisee-electronique-cote-ivoire-2026 (extrait)
- S22 https://dgi.gouv.cd/wp-content/uploads/2025/10/Extraits-des-dispositions-legales.pdf
- S23 https://www.lookuptax.com/docs/einvoicing/facture-normalisee-einvoicing-dr-congo
- S24 https://dgi.gouv.cd/reforme-de-la-facture-normalisee
- S25 https://www.facturenormalisee.com/blog/chronologie-facture-normalisee-rdc.html
- S26 https://sangocompta.com/facturation-electronique/rdc
- S27 https://fec-rdc.com/retour-sur-les-seances-dechanges-avec-la-dgi-sur-la-mise-en-oeuvre-de-la-reforme-sur-la-facture-normalisee-et-lutilisation-des-dispositifs-electroniques-fiscaux
- S28 https://api.impots.bj/media/6984ebbbb7bc0_B%C3%A9nin-Code%20G%C3%A9n%C3%A9ral%20des%20Imp%C3%B4ts%202026.pdf
- S29 https://dddinvoices.com/learn/fiscalization-and-real-time-reporting-in-benin
- S30 https://www.gouv.bj/article/522/tout-savoir-sur-les-factures-normalisees-au-benin/
- S31 https://developper.impots.bj/sygmef-emcf/swagger/v1/swagger.json
- S32 https://developper.impots.bj/sygmef-emcf/authorized/Sdk.html
- S33 https://api.impots.bj/media/652d651ce03aa_DOCTRINE%20FISCALE%20DU%20BENIN-2023.pdf
- S34 https://api.impots.bj/media/62b9ccd77489a_GUIDE%20DE%20FACTURATION%20NORMALIS%C3%89E.pdf
- S35 https://www.vatupdate.com/2026/08/11/benin-e-invoicing-e-reporting-country-booklet
- S36 https://developper.impots.bj/sygmef-emcf/registration
- S37 S34 et S33 (notification du dysfonctionnement ; dérogation et ressaisie dans S33)
- S38 https://auditcomtogo.com/facture-electronique-certifiee-togo
- S39 https://www.lqdd.org/facture-electronique-certifiee-togo-2026
- S40 https://www.cnp.tg/facturation-electronique-certifiee-le-secteur-prive-se-prepare-a-la-transition
- S41 https://www.togofirst.com/fr/gouvernance-economique/1409-20045-togo-les-entreprises-se-preparent-au-passage-a-la-facture-electronique-certifiee
