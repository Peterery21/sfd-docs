# Catalogue Workflow L2 — types de processus et déclencheurs par module

Date : 2026-10-07 · Lot : L2 (découplage Workflow ↔ modules) · Sous-lots cibles : L2b-<module>
Sources : plan d'orchestration (section L2 + constats), plan « Workflow NEXORA » (SPI, I1, Lot 9 Crédit), code `src/main` des services (chemins relatifs à la racine du monorepo).
Légende : **Existant** = vérifié dans le code ; **À faire** = proposition ; « à confirmer » = non vérifié dans le code.

---

## 1. Principes

| # | Principe | Règle |
|---|---|---|
| P1 | Découplage | Un module fonctionne **en direct** par défaut. Workflow est une option : absent, arrêté, non licencié ou sans définition active → comportement direct **sans erreur**. |
| P2 | Activation admin | Un type de processus (`WorkflowProcess`) n'est utilisé que si un **admin a créé et activé** une définition dans Workflow. Aucune définition n'est créée active automatiquement (`declarerModeleParDefaut()` → modèle = gabarit « rétablir » uniquement). |
| P3 | Types de processus | Une classe `WorkflowProcess` par processus (SPI `com.synapsesit.sfd.integration.workflow.process`) : code `MODULE_OBJET_ACTION`, `entiteCible`, DTO de démarrage (formulaire généré), actions métier, `verifier()` (veto synchrone), `surAction()` (effet métier idempotent), `employeInitiable()`. |
| P4 | Déclencheurs | Le module **déclare** ses événements (`TriggerDeclaration` : code, libellé, opération INSERT/UPDATE/DELETE/AUTRE, exchange, routing key, `entityType`, champs de la charge, exemple). Le module ne fige **aucun filtre** : l'admin construit les conditions (ex. `montant > 500000 ET agenceCode = X`) dans wf-triggers (évaluées par `ConditionEvaluator` sur `$event.*`). |
| P5 | Convention d'événement | Routing key `metier.<module>.<objet>.<evenement>` sur `sfd.operations` (ou `sfd.comptabilite` / `workflow.events` selon le cas). Charge **JSON plate** (pas d'enveloppe CloudEvents imbriquée) : champs scalaires directement filtrables. Publication **après commit** (`@TransactionalEventListener(AFTER_COMMIT)` ou outbox). |
| P6 | Interdit | **Jamais** de routing key `operation.*` sur `sfd.operations` pour un événement workflow : consommée par caisse (`operation.*`, `sfd-caisse-service/.../integration/config/RabbitMQConfig.java:97`), épargne et client (`operation.#`, `sfd-epargne-service/.../config/RabbitMQConfig.java:190`, `sfd-client-service/.../integration/config/RabbitMQConfig.java:210`), crédit (`operation.credit.*`, `operation.remboursement.*`, `sfd-credit-service/.../credit/config/RabbitMQConfig.java:96-102`) → effets comptables/solde parasites. Préfixes déjà pris aussi à éviter : `se.#` (SE), `comptabilite.lignes.*`, `annulation.*`. |
| P7 | Exchanges autorisés | Workflow n'écoute que les exchanges qui matchent `(sfd|workflow)\..+` (`sfd-workflow-service/src/main/resources/application.yml:148`, `TriggerProperties.allowedExchangePattern`). Un exchange `agora.events` (Agora) **n'est pas** écoutable sans élargir ce motif. |
| P8 | Service token | Le démarrage d'une instance par déclencheur se fait avec le jeton de service (`sfd-workflow-service/.../workflow/trigger/ServiceTokenProvider.java`), jamais avec le JWT utilisateur (cause du 403 RH : `OffreEmploiServiceImpl.publier`). Le module appelé (`demarrer`) reçoit l'appelant via `WorkflowCallerContext` (on-behalf-of). |
| P9 | Verrou anti-contournement | Les endpoints directs (valider/rejeter/décider) refusent (409) **seulement si une instance active est liée** à l'objet (`refuserSiPilote`, `verifierNonPilote`). Pas de verrou basé sur « Workflow est installé » ou « définition active » (aujourd'hui `peutUtiliserWorkflow()` dans `OffreEmploiServiceImpl:43,61`). |
| P10 | Idempotence | `surAction` idempotent (référence instance + action), et tout effet comptable passe par la comptabilisation **dual-line** (même `correlationId`, chaque module publie ses comptes ; `correlationId` déterministe — dépend L1). |

Infra Workflow existante réutilisée : `sfd-workflow-service/src/main/java/com/synapsesit/sfd/workflow/trigger/` (types WEBHOOK, PLANIFICATION, EVENEMENT_MODULE, COURRIEL_RECU, FICHIER ; `EventTriggerHandler` : champs `exchange` + `routingKey`, sources `$payload.x.y`, `$event.x`, `$event.routingKey`, `$event.exchange`, `$now` ; `TriggerFireService`). Filtre : `{operator: AND|OR, rules:[{field, op, value}]}` évalué par `ConditionEvaluator` sur les sources aplaties (`payload.montant`, `event.montant`, et clés de charge sans préfixe ; profondeur 6) — d'où l'intérêt d'une charge plate. Opérateurs : eq, ne, gt, gte, lt, lte, contains, in. Anti-doublon par clé + fenêtre ; une queue durable par déclencheur `workflow.trigger.<definition>.<triggerId>`.
Résultats moteur → modules : exchange topic `workflow.events`, routing key `workflow.outcome.<module>.<outcome>[.<suffixe>]` (APPROVED, REJECTED, CANCELLED, STEP_CHANGED, SENT_BACK…), outbox transactionnelle (`WorkflowOutcomeService.java:161`, relais `WorkflowMessagingConfig`). Consommateurs : rh, paie (`workflow.outcome.rh.*`, `workflow.outcome.paie.*` via `WorkflowOutcomeAutoConfiguration`), portail employé (`workflow.outcome.#`).

---

## 2. Catalogue par module

Colonnes (a) : Code proposé · Objet / entiteCible · Init. employé · Effet approbation / rejet · Prio · État.
Colonnes (b) : Code trigger · Op. · Exchange / routing key · Champs de charge (conditions) · Exemple de condition.

### 2.1 Caisse — `sfd-caisse-service`
Entités : `OperationCaisse` (`StatutOperationCaisse` EN_ATTENTE, EN_COURS, VALIDEE, REJETEE, ANNULEE), `SessionCaisse` (`StatutSession` OUVERTE, EN_CLOTURE, CLOTUREE, VALIDEE, SUSPENDUE, ANNULEE). Services : `caisse/service/impl/OperationCaisseServiceImpl.java` (`effectuerDepot` l.131, `effectuerRetrait` l.141, `effectuerChange` l.445, `validerOperation` l.546, `rejeterOperation` l.593, `annulerOperation` l.626), `SessionCaisseServiceImpl.java` (`ouvrirSession` l.96, `cloturerSession` l.228, `validerSession` l.321, `annulerSession` l.368).

(a) Types de processus

| Code | entiteCible | Empl. | Approbation / rejet | Prio | État |
|---|---|---|---|---|---|
| CAISSE_OPERATION_VALIDATION | OPERATION_CAISSE | non | `validerOperation` / `rejeterOperation` (opération EN_ATTENTE) | H | À faire |
| CAISSE_ANNULATION_OPERATION | OPERATION_CAISSE | non | `annulerOperation` (contre-passation dual-line existante `annulation.caisse`) / rien | H | À faire |
| CAISSE_SESSION_CLOTURE_ECART | SESSION_CAISSE | non | `validerSession` / retour EN_CLOTURE (à confirmer) | M | À faire |
| CAISSE_CHANGE_DEVISE | OPERATION_CAISSE | non | `validerOperation` (change) / `rejeterOperation` | B | À faire |
| CAISSE_APPROVISIONNEMENT | OPERATION_CAISSE | non | `approvisionnement` / `delestage` exécuté / rien | M | À faire |

(b) Déclencheurs

| Code | Op. | Exchange / RK | Champs | Exemple |
|---|---|---|---|---|
| CAISSE_DEPOT_ESPECES | INSERT | `sfd.operations` / `metier.caisse.depot.especes` (**livré L2**) | montant, devise, agenceId, agenceCode, caisseId, sessionId, clientCode, typeOperation, modePaiement, reference, utilisateur, dateOperation | `montant > 500000 ET agenceCode = "AG01"` |
| CAISSE_RETRAIT_ESPECES | INSERT | `sfd.operations` / `metier.caisse.retrait.especes` (**livré L2**) | idem | `montant >= 1000000` |
| CAISSE_CHANGE_EFFECTUE | INSERT | `sfd.operations` / `metier.caisse.change.effectue` (à créer) | montant, deviseSource, deviseCible, taux, agenceCode, caisseId | `montant > 2000000` |
| CAISSE_SESSION_CLOTUREE | UPDATE | `sfd.operations` / `metier.caisse.session.cloturee` (à créer) | sessionId, caisseId, agenceCode, ecart, soldeTheorique, soldeReel, utilisateur | `ecart != 0` |
| CAISSE_OPERATION_ANNULEE | UPDATE | `sfd.operations` / `metier.caisse.operation.annulee` (à créer) | reference, typeOperation, montant, motif, utilisateur | toujours |

Double validation **maison** déjà présente : `effectuerDepot/effectuerRetrait` placent l'opération EN_ATTENTE si `isDoubleValidationRequise` (seuil global ou `TypeOperationCaisseRef.seuilDoubleValidation`, `OperationCaisseServiceImpl.java:859`) ; `validerOperation` refuse validateur = opérateur. Autres opérations sensibles : `approvisionnement` l.1218, `delestage` l.1318 (inter-caisse), `effectuerOperationGenerique` l.1418. **Gap constaté** : une opération EN_ATTENTE ensuite validée ne publie pas ses lignes comptables (`validerOperation` sans publication) — à corriger avant de brancher CAISSE_OPERATION_VALIDATION.

(c) Événements existants : `OperationPublisherService` (`sfd-caisse-service/src/main/java/com/synapsesit/sfd/integration/service/OperationPublisherService.java`) → `sfd.operations` / `operation.bancaire.versement|retrait` uniquement (`OperationCaisseServiceImpl.java:1173-1203`, après approvisionnement/délestage avec compte bancaire, CloudEvents `OperationEvent`) — **non réutilisable** pour Workflow (P6) ; `RabbitMQAdminController` (`operation.depot`) = endpoints de test. `LignesComptablesPublisherService` → `sfd.comptabilite` / `comptabilite.lignes.caisse` et `annulation.caisse` (l.757). Dépôt/retrait espèces : aucun événement métier avant L2.

### 2.2 Épargne — `sfd-epargne-service`
Entités : `CompteEpargne` (`StatutCompte` EN_ATTENTE, ACTIF, SUSPENDU, BLOQUE, CLOTURE ; `compte/service/CompteEpargneService.java` : `ouvrirCompte` l.122, `activerCompte` l.386, `changerStatut` l.416, `cloturerCompte` l.446), `Dat` (`StatutDat` ACTIF, A_ECHEANCE, RENOUVELE, REMBOURSE, ANTICIPE, ANNULE ; `DatService` : `rembourser`, `annuler`, `appliquerAvenant`), `OrdreVirementPermanent` (ACTIF, SUSPENDU, TERMINE, ANNULE), `DepotCollecteur` (BROUILLON, EN_REPARTITION, EN_ATTENTE_VALIDATION, VALIDEE, REJETEE, ANNULEE ; `DepotCollecteurServiceImpl` : `validerDepot`, `rejeterDepot`, `confirmerValidationFinale`), `Commission` (`CommissionServiceImpl.validerCommission/rejeterCommission`), opérations (`OperationEpargneService` : `validerOperation`, `rejeterOperation`, `annulerOperation`).

(a)

| Code | entiteCible | Empl. | Approbation / rejet | Prio | État |
|---|---|---|---|---|---|
| EPARGNE_COMPTE_OUVERTURE | COMPTE_EPARGNE | non | `activerCompte` / compte reste EN_ATTENTE ou clôturé (à confirmer) | H | À faire |
| EPARGNE_COMPTE_CLOTURE | COMPTE_EPARGNE | non | `cloturerCompte` / rien | M | À faire |
| EPARGNE_COMPTE_DEBLOCAGE | COMPTE_EPARGNE | non | `debloquerCompte` / rien | M | À faire |
| EPARGNE_DAT_REMBOURSEMENT_ANTICIPE | DAT | non | `rembourser` (anticipé) / rien | M | À faire |
| EPARGNE_OPERATION_VALIDATION | OPERATION_EPARGNE | non | `validerOperation` / `rejeterOperation` | H | À faire |
| EPARGNE_DEPOT_COLLECTEUR_VALIDATION | DEPOT_COLLECTEUR | non | `validerDepot`+`confirmerValidationFinale` / `rejeterDepot` | M | À faire |
| EPARGNE_COMMISSION_VALIDATION | COMMISSION | non | `validerCommission` / `rejeterCommission` | B | À faire |

(b)

| Code | Op. | Exchange / RK (à créer) | Champs | Exemple |
|---|---|---|---|---|
| EPARGNE_RETRAIT_COMPTE | INSERT | `sfd.operations` / `metier.epargne.retrait.effectue` | montant, devise, numeroCompte, clientCode, agenceCode, modePaiement, typeProduit, reference, utilisateur | `montant > 1000000 ET modePaiement = "ESPECES"` |
| EPARGNE_COMPTE_OUVERT | INSERT | `sfd.operations` / `metier.epargne.compte.ouvert` | numeroCompte, clientCode, typeProduit, agenceCode, devise | `typeProduit = "DAT"` |
| EPARGNE_COMPTE_CLOTURE_DEMANDEE | UPDATE | `sfd.operations` / `metier.epargne.compte.cloture` | numeroCompte, solde, motif, agenceCode | `solde > 0` |
| EPARGNE_DAT_SOUSCRIT | INSERT | `sfd.operations` / `metier.epargne.dat.souscrit` | montant, taux, dureeMois, clientCode, agenceCode | `montant > 10000000` |
| EPARGNE_DEPOT_COLLECTEUR_SOUMIS | UPDATE | `sfd.operations` / `metier.epargne.depotcollecteur.soumis` | numeroDepot, montant, agentCode, ecart, agenceCode | `ecart != 0` |

(c) Existants (tous `operation.<type>` sur `sfd.operations`, **non réutilisables** P6) : `OperationEpargneService.java:296` DEPOT, `:521` RETRAIT, `:878` DAT_SOUSCRIPTION, `:1835` collecte mobile ; `DepotCollecteurOperationEventService` DEPOT_COLLECTEUR / REPARTITION_COLLECTEUR ; `CollecteMobileOperationEventService` COLLECTE_TERRAIN_MOBILE ; `OperationTontineServiceImpl.java:606` DECAISSEMENT_CAGNOTTE. Comptabilité : `epargne/integration/service/LignesComptablesPublisherService.java` → `sfd.comptabilite` / lignes + `annulation.epargne`. Sans événement : ouverture/clôture/blocage de compte, DAT remboursement/annulation, commissions.

### 2.3 Client — `sfd-client-service`
Entités : `Client` (`EtatClient` PROSPECT, EN_COURS_ADHESION, EN_ATTENTE_PAIEMENT, ACTIF, DORMANT, SUSPENDU, PARTI, RADIE, DECEDE ; `ClientServiceImpl` : `create` l.173, `changeEtat` l.528, `validateKyc` l.639, `rejectKyc` l.704, `updateNiveauRisque` l.723), KYC (`StatutKYC` VALIDE, EN_ATTENTE, EXPIRE, REJETE, INCOMPLET), adhésion (`AdhesionServiceImpl.validerAdhesion` l.314), `ClientAgenceTransfer` (DRAFT, APPROUVE, EXECUTE, REJETE, ANNULE ; `agencetransfer/service/impl/ClientAgenceTransferServiceImpl.java` : `approve` l.121, `execute` l.145, `reject` l.180), `ClientDeparture` (DRAFT, COMPLETED, CANCELLED ; `confirm` l.112), `ClientDeceasedCase` (DRAFT, EN_COURS, CLOTURE, ANNULE ; `deceased/service/impl/ClientDeceasedCaseServiceImpl` `start` l.108, `close` l.126), `DistributionDividende` (BROUILLON, APPROUVEE … CLOTUREE ; `approuver` l.126), `PartSociale` (EN_ATTENTE_PAIEMENT, ACTIVE, BLOQUEE, REMBOURSEE ; `rembourserParts` l.581), liste noire (`listenoire/service/impl/ClientListeNoireServiceImpl` `create` l.52, `importCsv` l.111), exonération frais (`FraisAdhesionClientServiceImpl.exonerer` l.600).

(a)

| Code | entiteCible | Empl. | Approbation / rejet | Prio | État |
|---|---|---|---|---|---|
| CLIENT_KYC_VALIDATION | CLIENT | non | `validateKyc` / `rejectKyc` | H | À faire |
| CLIENT_CHANGEMENT_ETAT | CLIENT | non | `changeEtat` (SUSPENDU, RADIE) / rien | M | À faire |
| CLIENT_PARTS_REMBOURSEMENT | PART_SOCIALE | non | `rembourserParts` / rien | M | À faire |
| CLIENT_EXONERATION_FRAIS | FRAIS_ADHESION | non | `exonerer` / rien | B | À faire |
| CLIENT_TRANSFERT_AGENCE | CLIENT_AGENCE_TRANSFER | non | `approve` puis `execute` / `reject` | H | À faire (approbation maison à remplacer) |
| CLIENT_DEPART | CLIENT_DEPARTURE | non | `confirm` / `cancel` | M | À faire |
| CLIENT_DECES | CLIENT_DECEASED_CASE | non | `close` / `cancel` | M | À faire |
| CLIENT_LISTE_NOIRE | CLIENT_LISTE_NOIRE | non | `create` / rien | M | À faire |
| CLIENT_DIVIDENDE_DISTRIBUTION | DISTRIBUTION_DIVIDENDE | non | `approuver` / `annuler` | B | À faire |

(b)

| Code | Op. | Exchange / RK (à créer) | Champs | Exemple |
|---|---|---|---|---|
| CLIENT_CREE | INSERT | `sfd.operations` / `metier.client.client.cree` | clientCode, typeClient, agenceCode, nationalite, segment, utilisateur | `typeClient = "PERSONNE_MORALE"` |
| CLIENT_MODIFIE | UPDATE | `sfd.operations` / `metier.client.client.modifie` | clientCode, champsModifies, agenceCode | `champsModifies contient "telephone"` |
| CLIENT_KYC_SOUMIS | UPDATE | `sfd.operations` / `metier.client.kyc.soumis` | clientCode, statutKyc, niveauRisque, agenceCode | `niveauRisque = "ELEVE"` |
| CLIENT_TRANSFERT_AGENCE_DEMANDE | INSERT | `sfd.operations` / `metier.client.transfertagence.demande` | clientCode, agenceSource, agenceCible | toujours |
| CLIENT_DEPART_DEMANDE | INSERT | `sfd.operations` / `metier.client.depart.demande` | clientCode, motif, soldeTotal | `soldeTotal > 0` |

Note : l'exemple par défaut de `EventTriggerHandler` (`client.cree`) ne correspond à aucun événement publié ; à remplacer par `metier.client.client.cree`.

(c) Existants (`operation.<type>`, non réutilisables) : `DividendeClientServiceImpl.java:456` VERSEMENT_DIVIDENDE_ESPECES, `FraisAdhesionClientServiceImpl.java:555` PAIEMENT_FRAIS_ADHESION, `PartSocialeClientServiceImpl.java:398`. Comptabilité : `client/integration/service/LignesComptablesPublisherService.java`, `annulation.<type>`. Sans événement : création/modification client, KYC, transfert d'agence, départ, décès, liste noire.

### 2.4 Transfert — `sfd-transfert-service`
Entité `Transfert` (`transfert/enums/StatutTransfertEnum` EN_ATTENTE, PAYE, ANNULE, EXPIRE, REMBOURSE, EN_LITIGE ; `TypeTransfertEnum` TRF_INT, TRF_AGC, TRF_NAT, TRF_UEM, TRF_OUT, TRF_IN). `transfert/service/impl/TransfertServiceImpl.java` : `emettre` l.65 (EN_ATTENTE, frais calculés, **aucun contrôle de plafond** malgré l'entité `Plafond`), `payer` l.102, `annuler` l.119 (ANNULE/REMBOURSE). Aucune intégration Workflow ; aucun publisher RabbitMQ (exchanges seulement déclarés dans `application.yml`) ; **aucune ligne comptable** publiée.

| Code | entiteCible | Empl. | Approbation / rejet | Prio | État |
|---|---|---|---|---|---|
| TRANSFERT_EMISSION_VALIDATION | TRANSFERT | non | transfert payable / ANNULE | M | À faire |
| TRANSFERT_ANNULATION_REMBOURSEMENT | TRANSFERT | non | `annuler` (REMBOURSE) / rien | M | À faire |
| TRANSFERT_LITIGE | TRANSFERT | non | résolution litige (à confirmer) | B | À faire |

Triggers à créer : TRANSFERT_EMIS (`sfd.operations` / `metier.transfert.transfert.emis` : montantEnvoi, frais, deviseEnvoi, deviseReception, typeTransfert, agenceEmissionCode, agencePaiementCode, pays (à confirmer) ; ex. `montantEnvoi > 1000000 OU typeTransfert = "TRF_OUT"`), TRANSFERT_PAYE (`metier.transfert.transfert.paye`), TRANSFERT_ANNULE (`metier.transfert.transfert.annule`). Prérequis : comptabilisation dual-line du transfert (absente).

### 2.5 Crédit — `sfd-credit-service`
Entités : `DossierCredit` (`StatutDossierCredit` DEMANDE, EN_INSTRUCTION, EN_ATTENTE_COMITE, APPROUVE, REFUSE, DECAISSE, EN_COURS, EN_RETARD, IMMOBILISE, DOUTEUX, CONTENTIEUX, RESTRUCTURE, SOLDE, PASSE_EN_PERTE, ANNULE, CONSOLIDE ; `DossierCreditServiceImpl` : `soumettreDossier`, `soumettreAuComite`, `enregistrerDecision`, `decaisserCredit`, `passerEnPerte`, `annulerDossier`, `annulerAccord`), `DemandeConsolidation` (BROUILLON … EN_ATTENTE_COMITE, APPROUVE, REFUSE, APPLIQUE ; `DemandeConsolidationServiceImpl.valider/appliquer/annuler`), `Decaissement` (EN_ATTENTE, VALIDE, ANNULE, REJETE), restructuration (`RestructurationServiceImpl.appliquerRestructuration`, application immédiate), `Contentieux` (OUVERT, EN_COURS, CLOTURE), `AnalyseDossier` (`valider/rejeter`).

(a)

| Code | entiteCible | Empl. | Approbation / rejet | Prio | État |
|---|---|---|---|---|---|
| CREDIT_DEMANDE | DOSSIER_CREDIT | non (portail via `soumettreInstanceEnTantQueService`) | modèle GRAPHE INSTRUCTION → VALIDATION → COMITE (quorum 2) → DECAISSEMENT ; passage au DECAISSEMENT = `enregistrerDecision(APPROUVE[_AVEC_CONDITIONS])`, action DECAISSER synchrone (`decaisserCredit`, clé d'idempotence) ; REJECTED = `enregistrerDecision(REFUSE)`, CANCELLED = `annulerDossier` | H | **Existant** : `credit/workflow/CreditDemandeWorkflowProcess.java` (code `CREDIT_DEMANDE`, module CREDIT, `declarerModeleParDefaut` l.435 → **false en L2**) ; auto-démarrage `DossierCreditServiceImpl.java:112-129` (à retirer L2) ; verrous `verifierNonPilote` l.316-490, `verifierDecaissementNonPilote` l.568 |
| CREDIT_CONSOLIDATION | DEMANDE_CONSOLIDATION | non | `valider` (APPROUVE) / REFUSE ; application = action séparée | M | À faire (Lot 9 ph. 2) |
| CREDIT_RESTRUCTURATION | DEMANDE_RESTRUCTURATION (nouvelle entité) | non | `appliquerRestructuration` ou `accorderMoratoire` / rien | M | À faire (Lot 9 ph. 3) |
| CREDIT_RADIATION | DOSSIER_CREDIT | non | `passerEnPerte` (écriture existante, idempotence par référence) / rien | H | À faire (Lot 9 ph. 4) |
| CREDIT_DECAISSEMENT | DECAISSEMENT | non | décaissement dual-line / ANNULE | M | À faire (Lot 9 ph. 5, en dernier) |
| CREDIT_ANNULATION_POST_DECAISSEMENT | DOSSIER_CREDIT | non | `annulerPostDecaissement` / rien | M | À faire |

(b)

| Code | Op. | Exchange / RK (à créer) | Champs | Exemple |
|---|---|---|---|---|
| CREDIT_DEMANDE_CREEE | INSERT | `sfd.operations` / `metier.credit.dossier.cree` | numeroDossier, clientCode, montantDemande, dureeMois, produitCode, agenceCode, secteurActivite | `montantDemande > 5000000` |
| CREDIT_DOSSIER_COMITE | UPDATE | `sfd.operations` / `metier.credit.dossier.comite` | numeroDossier, montant, produitCode, agenceCode, scoreRisque (à confirmer) | `montant > 10000000` |
| CREDIT_DOSSIER_EN_RETARD | UPDATE | `sfd.operations` / `metier.credit.dossier.retard` | numeroDossier, joursRetard, encours, agenceCode | `joursRetard > 90` (→ radiation) |
| CREDIT_CONSOLIDATION_DEMANDEE | INSERT | `sfd.operations` / `metier.credit.consolidation.demandee` | reference, clientCode, montantConsolide, nbDossiers | toujours |

(c) Existants : `CreditOperationPublisherService` → `operation.<type>` (`DossierCreditServiceImpl.java:809` decaissement_credit, `PaiementServiceImpl.java:237` paiement_echeance, `:871` remboursement_credit) — non réutilisables ; `LignesComptablesPublisherService` → `comptabilite.lignes.credit` ; `DecaissementServiceImpl.java:138` `annulation.decaissement`.

### 2.6 Budget — `sfd-budget-service`
Entités : `Engagement` (`StatutEngagement` BROUILLON, EN_ATTENTE_N1, EN_ATTENTE_N2, EN_ATTENTE_N3, VALIDE, PARTIELLEMENT_LIQUIDE, SOLDE, REJETE, ANNULE — validation multi-niveaux **maison**), `VirementCredit` (DEMANDE, EN_ATTENTE, VALIDE, REFUSE), `DecisionModificative` (PROJET, SOUMIS, VOTE, APPLIQUE, ANNULE), `ExerciceBudgetaire` (PREPARATION, SOUMIS, VOTE, EXECUTION, CLOTURE). Services `budget/service/impl/` : `EngagementServiceImpl` (`soumettre` l.48, `valider` l.55, `rejeter` l.64, `liquider` l.74), `VirementCreditServiceImpl` (`soumettre` l.35, `valider` l.37), `DecisionModificativeServiceImpl` (`soumettre`, `voter`, `appliquer`), `ExerciceBudgetaireServiceImpl` (`voter`, `cloturer`). Aucune intégration Workflow ni publication RabbitMQ.

(a)

| Code | entiteCible | Empl. | Approbation / rejet | Prio | État |
|---|---|---|---|---|---|
| BUDGET_ENGAGEMENT_VALIDATION | ENGAGEMENT | oui (demandeur service, à confirmer) | `valider` (remplace N1/N2/N3 quand piloté) / `rejeter` | H | À faire |
| BUDGET_VIREMENT_CREDITS | VIREMENT_CREDIT | non | `valider` / REFUSE | M | À faire |
| BUDGET_DECISION_MODIFICATIVE | DECISION_MODIFICATIVE | non | `voter` puis `appliquer` / `annuler` | M | À faire |
| BUDGET_EXERCICE_VOTE | EXERCICE_BUDGETAIRE | non | `voter` / retour PREPARATION (à confirmer) | B | À faire |

(b) À créer : BUDGET_ENGAGEMENT_SOUMIS (`metier.budget.engagement.soumis` : montant, centreCode, ligneBudgetaire, exerciceId, tauxConsommation ; ex. `montant > 2000000 OU tauxConsommation > 0.9`), BUDGET_DEPASSEMENT (`metier.budget.ligne.depassement`), BUDGET_VIREMENT_SOUMIS (`metier.budget.virement.soumis`).
(c) Aucun événement publié.

### 2.7 Comptabilité — `sfd-comptabilite-service`
Entités : `PieceComptable` (`StatutPiece` BROUILLON, A_VALIDER, EN_VALIDATION, VALIDEE, COMPTABILISEE, REJETEE, ANNULEE ; `EcritureServiceImpl` : `valider` l.320, `rejeter` l.391, `contrepasser` l.420), `Cloture` (EN_PREPARATION, PRE_CLOTURE, EN_COURS, VALIDEE, ANNULEE ; `ClotureServiceImpl.validerCloture` l.265, `validerEtape`, `validerRegularisation`/`rejeterRegularisation`), `Rapprochement` (EN_COURS, VALIDE, ECART, ANNULE ; `RapprochementBancaireServiceImpl.valider` l.405), `OperationBancaire` (BROUILLON, VALIDEE, ANNULEE), exercice/période (`ExerciceServiceImpl.cloturerExercice` l.244, `cloturerPeriode` l.303), journée (`JourneeComptableServiceImpl.cloturerJournee` l.264).

(a)

| Code | entiteCible | Empl. | Approbation / rejet | Prio | État |
|---|---|---|---|---|---|
| COMPTA_ECRITURE_MANUELLE_VALIDATION | PIECE_COMPTABLE | non | `valider` / `rejeter` | H | À faire |
| COMPTA_CONTREPASSATION | PIECE_COMPTABLE | non | `contrepasser` / rien | M | À faire |
| COMPTA_CLOTURE_MENSUELLE | CLOTURE | non | `validerCloture` / retour PRE_CLOTURE | M | À faire |
| COMPTA_CLOTURE_EXERCICE | EXERCICE | non | `cloturerExercice` / rien | M | À faire |
| COMPTA_RAPPROCHEMENT_ECART | RAPPROCHEMENT | non | `valider` / reste ECART | B | À faire |
| COMPTA_REGULARISATION | REGULARISATION | non | `validerRegularisation` / `rejeterRegularisation` | B | À faire |

(b)

| Code | Op. | Exchange / RK | Champs | Exemple |
|---|---|---|---|---|
| COMPTA_ECRITURE_SAISIE | INSERT | `sfd.comptabilite` / `metier.comptabilite.ecriture.saisie` (à créer) | numeroPiece, codeJournal, montantTotal, agenceCode, moduleSource, utilisateur | `moduleSource = "MANUEL" ET montantTotal > 5000000` |
| COMPTA_ECRITURE_REJETEE | UPDATE | `sfd.comptabilite.ecritures` (fanout, existant) — **non topic**, à doubler par `metier.comptabilite.ecriture.rejetee` | correlationId, moduleSource, motifRejet, codeErreur | `moduleSource = "CAISSE"` |
| COMPTA_LIGNES_MODULE | AUTRE | `sfd.comptabilite` / `comptabilite.lignes.#` (existant, lecture seule possible) | typeOperation, moduleSource, metadata.codeAgence ; montants dans `lignes[]` (non plat) | à éviter : charge non plate |

(c) Existants : `comptabilite/messaging/EcritureEventPublisher.java` → `sfd.comptabilite.ecritures` (fanout, `ECRITURE_VALIDEE` l.62, `ECRITURE_REJETEE` l.108) ; `ContrepartieTresorerieServiceImpl.java:125` → lignes. Le fanout n'a pas de routing key : un trigger EVENEMENT_MODULE topic ne peut pas filtrer dessus (à confirmer avec `RabbitEventBinder`).

### 2.8 Stock — `sfd-stock-service`
Entités : `BonReception` (BROUILLON, VALIDE, PARTIEL, ANNULE ; `BonReceptionServiceImpl.valider` l.163), `BonSortie` (BROUILLON, DEMANDE, EN_ATTENTE, VALIDE, PREPARE, LIVRE, ANNULE ; `BonSortieServiceImpl.valider` l.161), `TransfertStock` (BROUILLON, EN_ATTENTE, EXPEDIE, RECU, ANNULE ; `expedier` l.76, `recevoir` l.114), `InventairePhysique` (EN_PREPARATION, EN_COURS, TERMINE, VALIDE, ANNULE ; `InventaireServiceImpl.valider` l.210, `InventairePhysiqueServiceImpl.valider` l.161), `AffectationEmploye` (EN_ATTENTE, VALIDE, REMIS, RETOURNE, ANNULE ; `valider` l.251), `MouvementStock` (régularisations). Pas de demande d'achat (le bon de commande est dans Commercial).

(a)

| Code | entiteCible | Empl. | Approbation / rejet | Prio | État |
|---|---|---|---|---|---|
| STOCK_SORTIE_VALIDATION | BON_SORTIE | oui (demande de fournitures, à confirmer) | `valider` / `annuler` | H | À faire |
| STOCK_INVENTAIRE_VALIDATION | INVENTAIRE | non | `valider` (génère ECART_INVENTAIRE) / retour EN_COURS (à confirmer) | H | À faire |
| STOCK_AFFECTATION_VALIDATION | AFFECTATION_EMPLOYE | oui | `valider` / `annuler` | M | À faire |
| STOCK_TRANSFERT_VALIDATION | TRANSFERT_STOCK | non | `expedier` / `annuler` | M | À faire |
| STOCK_RECEPTION_VALIDATION | BON_RECEPTION | non | `valider` / `annuler` | B | À faire |
| STOCK_REGULARISATION | MOUVEMENT_STOCK | non | `valider` / `annuler` | B | À faire |

(b) À créer : STOCK_SORTIE_DEMANDEE (`metier.stock.sortie.demandee` : numero, typeSortie, montantValorise, magasinCode, agenceCode, demandeur ; ex. `typeSortie = "PERTE" OU montantValorise > 500000`), STOCK_INVENTAIRE_TERMINE (`metier.stock.inventaire.termine` : valeurEcart, nbEcarts ; ex. `valeurEcart > 100000`), STOCK_TRANSFERT_CREE (`metier.stock.transfert.cree`), STOCK_ALERTE_SEUIL (`metier.stock.alerte.seuil` : articleCode, quantite, seuil → processus d'achat Commercial).
(c) Existant : `stock/integration/service/LignesComptablesPublisherService.java:193` → `sfd.comptabilite` / `comptabilite.lignes.stock` (RECEPTION_STOCK, SORTIE_STOCK, ECART_INVENTAIRE). Aucun consommateur. Sans événement : transferts, mouvements, affectations, annulations.

### 2.9 Commercial — `sfd-commercial-service`
Entités (transitions via `changeStatut` + garde `peutPasserA()`) : `DevisVente` (BROUILLON, ENVOYE, ACCEPTE, REFUSE, EXPIRE), `CommandeVente`/`CommandeAchat` (BROUILLON, VALIDEE, EN_COURS, LIVREE, ANNULEE), `FactureVente`/`FactureAchat` (BROUILLON, VALIDEE, PARTIELLEMENT_PAYEE, PAYEE, ANNULEE), `AvoirVente`/`AvoirAchat` (BROUILLON, VALIDE, ANNULE), règlements (EN_ATTENTE, VALIDE, ANNULE), `VenteComptoir` (EN_COURS, PAYEE, ANNULEE, REMBOURSEE ; `VenteComptoirService.rembourser`). Remises : champs seulement, aucun plafond.

(a)

| Code | entiteCible | Empl. | Approbation / rejet | Prio | État |
|---|---|---|---|---|---|
| COMMERCIAL_COMMANDE_ACHAT_VALIDATION | COMMANDE_ACHAT | oui (demande d'achat, à confirmer) | `changeStatut(VALIDEE)` / ANNULEE | H | À faire |
| COMMERCIAL_AVOIR_VALIDATION | AVOIR_VENTE | non | `changeStatut(VALIDE)` (publie AVOIR_VENTE) / ANNULE | H | À faire |
| COMMERCIAL_REMISE_EXCEPTIONNELLE | DEVIS_VENTE / FACTURE_VENTE | non | passage ENVOYE/VALIDEE autorisé / retour BROUILLON | M | À faire |
| COMMERCIAL_FACTURE_ACHAT_VALIDATION | FACTURE_ACHAT | non | `changeStatut(VALIDEE)` / ANNULEE | M | À faire |
| COMMERCIAL_REMBOURSEMENT_COMPTOIR | VENTE_COMPTOIR | non | `rembourser` / rien | B | À faire |

(b) À créer : COMMERCIAL_COMMANDE_ACHAT_CREEE (`metier.commercial.commandeachat.creee` : montantTTC, fournisseurCode, agenceCode ; ex. `montantTTC > 1000000`), COMMERCIAL_DEVIS_REMISE (`metier.commercial.devis.remise` : tauxRemiseGlobale, montantTTC, clientCode ; ex. `tauxRemiseGlobale > 15`), COMMERCIAL_AVOIR_CREE (`metier.commercial.avoir.cree`), COMMERCIAL_PLAFOND_DEPASSE (`metier.commercial.client.plafond` depuis `ConditionsClientService.verifierPlafond`).
(c) Existant : `commercial/integration/LignesComptablesCommercialPublisher.java:277` → `comptabilite.lignes.commercial` (FACTURE_VENTE, ACOMPTE_VENTE, AVOIR_VENTE, REGLEMENT_VENTE, IMPUTATION_ACOMPTE, VENTE_COMPTOIR, REMBOURSEMENT_VENTE_COMPTOIR, FACTURE_ACHAT, AVOIR_ACHAT, REGLEMENT_ACHAT). Consomme `sfd.comptabilite.ecritures` (`EcritureFeedbackConsumer`). Risque : `VenteComptoirService` publie des lignes alors que sa Javadoc (l.45-55) l'interdit (à arbitrer avec la règle dual-line).

### 2.10 Immobilisation — `sfd-immobilisation-service`
Entités : `Immobilisation` (EN_SERVICE, SORTI, CEDE, REBUT ; `ImmobilisationServiceImpl` : `save` (acquisition), `cession` l.231, `miseAuRebut` l.257, `transfert` l.282, `depreciation` l.529), `PlanAmortissement` (PREVU, COMPTABILISE ; `genererAmortissements` l.305), `SessionInventaireImmo` (EN_PREPARATION … VALIDE ; `InventaireImmoServiceImpl.validerSession`). Réévaluation : enum seulement, non implémentée.

(a)

| Code | entiteCible | Empl. | Approbation / rejet | Prio | État |
|---|---|---|---|---|---|
| IMMO_ACQUISITION | IMMOBILISATION | oui (demande d'équipement, à confirmer) | `save` / rien | M | À faire |
| IMMO_CESSION | IMMOBILISATION | non | `cession` (publie CESSION_IMMOBILISATION) / rien | H | À faire |
| IMMO_MISE_AU_REBUT | IMMOBILISATION | non | `miseAuRebut` (REBUT_IMMOBILISATION) / rien | H | À faire |
| IMMO_TRANSFERT | IMMOBILISATION | non | `transfert` / rien | B | À faire |
| IMMO_INVENTAIRE_VALIDATION | SESSION_INVENTAIRE_IMMO | non | `validerSession` / retour EN_COURS | B | À faire |
| IMMO_DOTATION_PERIODE | PLAN_AMORTISSEMENT | non | `genererAmortissements` / rien | B | À faire |

(b) À créer : IMMO_ACQUISE (`metier.immobilisation.immobilisation.acquise` : valeurBrute, categorieCode, agenceCode ; ex. `valeurBrute > 5000000`), IMMO_SORTIE_DEMANDEE (`metier.immobilisation.sortie.demandee` : motifSortie, valeurNette ; ex. `motifSortie = "VOL"`), IMMO_INVENTAIRE_TERMINE.
(c) Existant : `immobilisation/integration/service/LignesComptablesPublisherService.java:135` → `comptabilite.lignes.immobilisation` (DOTATION_AMORTISSEMENT, CESSION_IMMOBILISATION, REBUT_IMMOBILISATION). Aucun consommateur.

### 2.11 RH — `sfd-rh-service`
Existant (`rh/workflow/`, base `AbstractDemandeProcess` ; `declarerModeleParDefaut()` → **false en L2**) :

| Code | entiteCible (constante) | Empl. | Approbation / rejet | Prio | État |
|---|---|---|---|---|---|
| RH_DEMANDE_CONGE | `CongeWorkflow.ENTITY_TYPE` | oui | `appliquerApprobationWorkflow` / `appliquerRejetWorkflow` (`CongeServiceImpl`) ; verrou l.153 | H | Existant (`CongeWorkflowProcess`) ; auto-soumission l.160-170 à retirer |
| RH_DEMANDE_ABSENCE | `AbsenceWorkflow.ENTITY_TYPE` | oui | idem `AbsenceServiceImpl` | H | Existant |
| RH_DEMANDE_HEURES_SUP | `HeureSupWorkflow.ENTITY_TYPE` | oui | idem `HeureSupplementaireServiceImpl` | M | Existant |
| RH_DEMANDE_MISSION | `MissionWorkflow.ENTITY_TYPE` | oui | idem `MissionServiceImpl` | M | Existant |
| RH_FRAIS_MISSION | `MissionWorkflow.ENTITY_TYPE_FRAIS` | oui | idem `FraisMissionWorkflowOps` | M | Existant |
| RH_DEMANDE_MUTATION | `MutationWorkflow.ENTITY_TYPE` | non | `appliquer` / rejet | M | Existant |
| RH_DEMANDE_PROMOTION | `PromotionWorkflow.ENTITY_TYPE` | non | `appliquer` / rejet | M | Existant |
| RH_VALIDATION_EVALUATION | `EvaluationWorkflow.ENTITY_TYPE` | non | `valider` / rejet | B | Existant |
| RH_OFFRE_PUBLICATION | `OffreWorkflow.ENTITY_TYPE` | non | PUBLIEE / BROUILLON | H | Existant ; **auto-soumission `OffreEmploiServiceImpl.publier` l.57-63 à retirer** (critère d'acceptation L2) |
| RH_CONTRAT_RUPTURE | CONTRAT (`StatutContrat` ACTIF, EN_COURS, SUSPENDU, TERMINE, RESILIE, ROMPU) | non | `ContratServiceImpl.terminer` / rien | M | À faire |
| RH_SORTIE_EMPLOYE | EMPLOYE | oui (démission) | `EmployeServiceImpl.sortie` (SORTI + motif : DEMISSION, LICENCIEMENT, RETRAITE…) / rien | M | À faire |
| RH_SANCTION | SANCTION (BROUILLON, VALIDEE, NOTIFIEE, APPLIQUEE, CONTESTEE, ANNULEE) | non | `SanctionServiceImpl.appliquer` / ANNULEE | M | À faire |
| RH_FORMATION_INSCRIPTION | INSCRIPTION / FORMATION | oui | inscription validée (à confirmer) | B | À faire |
| RH_EMBAUCHE | CANDIDATURE (… RETENUE) | non | `CandidatureServiceImpl.creerDossier` / REFUSEE | B | À faire |

Entités cibles existantes : CONGE, ABSENCE, HEURE_SUP, MISSION, FRAIS_MISSION, MUTATION, PROMOTION, EVALUATION, OFFRE_EMPLOI. « Initiative employé » existant = `.withPortail(true, …)` (congé, absence, heures sup, mission) ; le flag `employeInitiable` n'existe qu'en L2. Auto-soumission à la création : `CongeServiceImpl` (l.161), `AbsenceServiceImpl.create`, `HeureSupplementaireServiceImpl.create`, `MissionServiceImpl.create`, `MutationServiceImpl.create`, `PromotionServiceImpl.create`, `EvaluationServiceImpl.soumettreAuWorkflow` (l.236). Interrupteurs : `app.rh.<demande>.workflow.enabled`, `app.workflow.process.enabled`.

(b) À créer : RH_EMPLOYE_CREE (`metier.rh.employe.cree` : matricule, departementCode, posteCode, agenceCode), RH_CONTRAT_FIN_PROCHE (PLANIFICATION plutôt qu'événement), RH_CANDIDATURE_RETENUE (`metier.rh.candidature.retenue`), RH_CONGE_SOUMIS (`metier.rh.conge.soumis` : nbJours, typeConge, matricule ; ex. `nbJours > 15`).
(c) Aucune publication RabbitMQ dans `sfd-rh-service`.

### 2.12 Paie — `sfd-paie-service`
Existant (`paie/workflow/`, base `AbstractPaieProcess`, `declarerModeleParDefaut()` l.48 → **false en L2**) :

| Code | entiteCible | Empl. | Approbation / rejet | Prio | État |
|---|---|---|---|---|---|
| PAIE_AVANCE_SALAIRE | `AvanceSalaireWorkflow.ENTITY_TYPE` (`StatutAvanceSalaire` BROUILLON, SOUMISE, APPROUVEE, REFUSEE, DECAISSEE, RETENUE_EN_COURS, SOLDEE, ANNULEE) | oui | `appliquerApprobationWorkflow` / `appliquerRejetWorkflow` | H | Existant ; soumission auto `paie/avance/AvanceSalaireService.java:165-179` à retirer |
| PAIE_VALIDATION_PERIODE | `PeriodeWorkflow.ENTITY_TYPE` (`StatutPeriode` OUVERTE, EN_COURS, CALCULEE, VALIDEE, COMPTABILISEE, PAYEE, CLOTUREE) | non | `validerPeriodeApprouvee` / rien | H | Existant ; soumission manuelle `PeriodePaieController.java:116` ; verrou `refuserSiPilote` (`BulletinPaieServiceImpl.java:184`) |
| PAIE_COMPTABILISATION_PERIODE | `PeriodeWorkflow.ENTITY_TYPE` | non | comptabilisation période / rien | H | Existant ; `PeriodePaieController.java:124`, verrou l.190 |
| PAIE_REOUVERTURE_PERIODE | PERIODE_PAIE | non | réouverture + contre-passation idempotente (L5) | M | À faire (dépend L1, L5) |
| PAIE_ELEMENT_VARIABLE_VALIDATION | ELEMENT_VARIABLE (SAISI, VALIDE, INTEGRE, ANNULE) | non | VALIDE / ANNULE | B | À faire |
| PAIE_AVANCE_DECAISSEMENT | AVANCE | non | `AvanceSalaireService.decaisser` (APPROUVEE → DECAISSEE) / rien | M | À faire |
| PAIE_PAIEMENT_LOT | PERIODE_PAIE | non | `PaiementLotService.payerLot` / rien | M | À faire |

Idempotence paie : table `PublicationComptable`, contrainte `uk_paie_publication` (correlationId, manche) — modèle de référence pour L1.

(b) À créer : PAIE_PERIODE_CALCULEE (`metier.paie.periode.calculee` : periodeCode, masseSalariale, nbBulletins, variationPct ; ex. `variationPct > 10`), PAIE_AVANCE_SOUMISE (`metier.paie.avance.soumise` : montant, matricule, pctSalaire ; ex. `pctSalaire > 50`).
(c) Existants : `paie/comptabilite/PaiePublisherService.java` → `comptabilite.lignes.paie` (l.81) et `operation.virement_salaire` sur `sfd.operations` (l.125, depuis `PaiementSalaireService.java:164`) — non réutilisable (P6).

### 2.13 Portail employé — `sfd-portail-employe-service`
Pas de type de processus propre : il expose les processus `employeInitiable()` des définitions **actives** (carte « Publication au portail employé ») et consomme les résultats (`portailemploye/listener/WorkflowOutcomeListener.java`, dédoublonnage `WorkflowEventTraiteRepository`). Aucune publication. À faire : filtrer le catalogue sur `employeInitiable` + définition active (L2-UI).

### 2.14 Agora — `sfd-agora-service`
Entité `Article` (`ArticleStatut` BROUILLON, EN_VALIDATION, PUBLIE, ARCHIVE ; `ArticleService.soumettrePourValidation/valider/rejeter`).
(a) AGORA_ARTICLE_PUBLICATION (ARTICLE, empl. oui, `valider` → PUBLIE / `rejeter` → BROUILLON, prio B, à faire).
(b)/(c) Existant : `agora/event/AgoraEventPublisher.java:41` → exchange `agora.events` / `agora.<type>` ; types déclarés ARTICLE_PUBLIE, POST_CREE, DOCUMENT_PUBLIE, TACHE_ASSIGNEE, NOTIFICATION_CREEE, mais seuls `agora.article_publie` (émis à la **création** du brouillon dans `ArticleService.create`, pas dans `valider` — bug) et `agora.post_cree` sont réellement émis. Aucun consommateur. **Non écoutable** par Workflow (P7) : soit élargir `allowed-exchange-pattern`, soit republier `metier.agora.article.soumis` sur `sfd.operations`.

### 2.15 Suivi-évaluation — `sfd-suivi-evaluation-service`
Opérations : `DecaissementProjetServiceImpl.soumettre/valider/rejeter`, `PlanTravailBudgetAnnuelServiceImpl.soumettre/approuver`, `CollecteServiceImpl.valider/rejeter`.
(a) SE_DECAISSEMENT_PROJET (H), SE_PTBA_APPROBATION (M), SE_COLLECTE_VALIDATION (B) — à faire.
Statuts = chaînes libres (pas d'enum) ; `changeStatut(id, String)` sans garde sur Projet/Programme/Activite.
(b)/(c) Existant : `suivievaluation/events/SeEventPublisher.java:60` → `sfd.operations` / `se.<type>` (charge `SeEventDto` : type, codeAgence, entityId, entityType, userId, timestamp, payload ; queue `q.se.operations` sur `se.#`, `config/RabbitMqSeConfig.java`). Seul `publishProjetCree` est appelé (`ProjetServiceImpl.java:42` → `se.se_projet_cree`) ; `publishCollecteValidee` / `publishActiviteCompletee` jamais appelés. Nouveaux événements en `metier.se.*` (ex. `metier.se.decaissement.soumis` : montant, projetId, codeAgence).

### 2.16 Reporting — `sfd-reporting-service`
`RapportEdition` (`StatutEdition` BROUILLON, SOUMIS, VALIDE, REJETE, EN_COURS, CLOTURE ; `RapportEditionServiceImpl.valider/cloturer`, `ValidationServiceImpl.valider`).
`valider` = contrôles qualité automatiques (score), pas une approbation humaine ; aucune méthode ne pose SOUMIS ni REJETE.
(a) REPORTING_EDITION_VALIDATION (EDITION_RAPPORT, `cloturer` / REJETE à implémenter, prio B, à faire). (b) `metier.reporting.edition.soumise` (à créer). (c) Aucune publication.

### 2.17 Agent mobile — `sfd-agent-mobile-service`
`AgentMobile` (`StatutAgentMobile` EN_CREATION, ACTIF, SUSPENDU, DESACTIVE ; `AgentMobileServiceImpl.create` passe directement ACTIF, `changerStatut`, `reinitialiserPin`) ; dépôt/retrait/collecte/ouverture de compte délégués en REST à épargne (`mobile/connector/EpargneConnector`). Remise d'espèces / répartition : non trouvées ici (épargne, 2.2).
(a) AGENT_MOBILE_ACTIVATION (EN_CREATION → ACTIF, prio B, à faire). (c) Aucune publication RabbitMQ.

### 2.18 Préférence (commun) — `sfd-commun-service`
Paramétrage transverse (utilisateurs, rôles, agences, pays, taux). Opérations sensibles sans approbation : `TauxChangeServiceImpl` save/update, `AgenceServiceImpl` setActif/changerParent, `UtilisateurAgenceServiceImpl` (droits utilisateur ↔ agence), `InstitutionServiceImpl` (`StatutInstitution` ACTIVE, SUSPENDUE, EN_LIQUIDATION, FERMEE). Utilisateurs/rôles : lib externe `com.kodzotech.authentification`.
(a) PREF_TAUX_CHANGE_MODIFICATION (M), PREF_AFFECTATION_AGENCE_UTILISATEUR (B) — à faire. (b) `metier.preference.tauxchange.modifie` (ancienTaux, nouveauTaux, devise ; ex. `variationPct > 5`). (c) Seule publication : `sfd.chat` / `chat.user.sync` (`preference/chat/ChatUserSyncBridge.java`, `ChatUserBackfill.java`), sans rapport Workflow.

---

## 3. Synthèse priorisée — sous-lots L2b

| Ordre | Sous-lot | Contenu | Prio | Dépendances |
|---|---|---|---|---|
| 1 | L2b-RH | Retrait auto-soumission (offre, congé…), verrou « instance liée » seul, déclencheurs RH, `employeInitiable` | H | SPI L2 ; critère d'acceptation offre d'emploi |
| 2 | L2b-Paie | Retrait soumission auto avance ; triggers période/avance | H | SPI L2 ; L5 (réouverture) ; L1 idempotence |
| 3 | L2b-Crédit | CREDIT_DEMANDE découplé (`DossierCreditServiceImpl:112-129`) ; puis CREDIT_RADIATION, CONSOLIDATION, RESTRUCTURATION, DECAISSEMENT | H | Lot 9 ; dual-line (décaissement = virement épargne) ; L1 |
| 4 | L2b-Caisse | CAISSE_DEPOT/RETRAIT_ESPECES (livrés L2) + CAISSE_OPERATION_VALIDATION / ANNULATION / SESSION_CLOTURE_ECART | H | Dual-line (caisse ne publie que si espèces) ; L1 |
| 5 | L2b-Épargne | Événements `metier.epargne.*`, ouverture/clôture compte, retrait, dépôt collecteur | H | Dual-line (virement interne) ; L1 |
| 6 | L2b-Client | `metier.client.client.cree`, KYC, transfert d'agence (remplace approbation maison), départ/décès | H | — |
| 7 | L2b-Compta | Écriture manuelle, contre-passation, clôtures ; événement topic doublant le fanout `sfd.comptabilite.ecritures` | M | L1 (unicité `correlation_id`) |
| 8 | L2b-Budget | Engagement (remplace N1/N2/N3 quand piloté), virement de crédits, DM | M | Premier publisher RabbitMQ du module |
| 9 | L2b-Stock | Sortie, inventaire, affectation, transfert | M | Lien Commercial (alerte → achat) |
| 10 | L2b-Commercial | Commande d'achat, avoir, remise exceptionnelle | M | Arbitrage VenteComptoir/caisse (dual-line) |
| 11 | L2b-Immo | Cession, rebut, acquisition | M | Dual-line immo |
| 12 | L2b-SE | Décaissement projet, PTBA ; réutiliser `se.*` | B | — |
| 13 | L2b-Agora | Publication d'article ; exchange `agora.events` hors motif | B | Élargir `allowed-exchange-pattern` ou republier |
| 14 | L2b-Transfert | Émission (plafond), annulation/remboursement ; premier publisher | M | Comptabilisation dual-line transfert absente |
| 15 | L2b-Reporting / Agent mobile / Préférence | Validation d'édition, activation agent, taux de change | B | — |

Règles communes à chaque sous-lot : publication après commit, charge plate, `TriggerDeclaration` avec champs + exemple, `surAction` idempotent, verrou seulement si instance liée, test « base vierge → 0 définition active », e2e module (`npm run e2e:<module>`), passage navigateur.

---

## 4. Ce que livre L2 (socle)

| Élément | Détail |
|---|---|
| SPI | `sfd-integration-api`, package `com.synapsesit.sfd.integration.workflow.process` : `TriggerDeclaration`, `TriggerField`, `TriggerOperation` (INSERT, UPDATE, DELETE, AUTRE), `WorkflowEventProvider`, `WorkflowEventRegistrar` ; `WorkflowProcess` gagne `declencheurs()` et `employeInitiable()`. |
| Pas d'auto-activation | Les définitions par défaut des modules ne sont plus enregistrées (`app.workflow.process.declare-default-definitions=false`) ; Workflow crée **inactives** les définitions enregistrées par un module ; migration unique qui désactive les définitions RH/PAIE/CREDIT auto-créées. Types concernés : les 9 types RH, les 3 types Paie, CREDIT_DEMANDE (§2.5, 2.11, 2.12). |
| Endpoints Workflow | `PUT /process-types/events/register` (enregistrement des déclencheurs par module), `GET /process-types/events` (catalogue pour wf-triggers), `GET /process-types/modules` (modules fournisseurs, alimente l'i18n et les sélecteurs). |
| Événement caisse | `CAISSE_DEPOT_ESPECES` publié **après commit** sur `sfd.operations` / `metier.caisse.depot.especes`, charge plate : montant, devise, agenceId, agenceCode, caisseId, sessionId, clientCode, typeOperation, modePaiement, reference, utilisateur, dateOperation. Également `CAISSE_RETRAIT_ESPECES` / `metier.caisse.retrait.especes`. |
| Découplage RH/Paie/Crédit | Fonctionnement direct par défaut ; instance démarrée par trigger (EVENEMENT_MODULE) ou manuellement depuis Workflow ; verrou anti-contournement uniquement si instance active liée. |

---

## 5. Risques et points à confirmer
- Les publishers `operation.*` existants (caisse, épargne, client, crédit, paie) ne doivent pas être réutilisés : tout trigger Workflow passe par `metier.*`.
- `sfd.comptabilite.ecritures` est un fanout et `agora.events` est hors du motif d'exchange autorisé : pas de trigger direct sans adaptation.
- Budget, RH, Reporting, Agent mobile et Préférence ne publient aucun événement métier : chaque sous-lot crée son premier publisher (prévoir après commit/outbox).
- Commercial `VenteComptoirService` publie des lignes contrairement à sa Javadoc : à arbitrer avant d'ajouter un processus.
- Budget a déjà une validation N1/N2/N3 maison : définir la cohabitation (pilotage Workflow = court-circuit des niveaux).
- `sfd-transfert-service` : ni publication RabbitMQ ni ligne comptable ; aucun contrôle de plafond à l'émission.
- Approbations maison à faire cohabiter (pilotage Workflow = court-circuit) : caisse double validation par seuil, client transfert d'agence, budget N1/N2/N3, épargne dépôt collecteur EN_ATTENTE_VALIDATION, agora EN_VALIDATION.
- Caisse : `validerOperation` ne publie pas les lignes comptables d'une opération validée après attente (gap à corriger avant tout processus caisse).
- Agora émet `agora.article_publie` à la création du brouillon (bug) ; SE n'émet que `se.se_projet_cree`.
- Méthodes « à confirmer » : inscription formation, litige transfert, retour statut après rejet (session caisse, exercice budgétaire, inventaire stock).
