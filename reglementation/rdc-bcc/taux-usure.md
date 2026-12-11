# RDC / BCC — Taux d'intérêt, usure, transparence tarifaire

Zone : RDC (BCC) · Thème : taux d'intérêt débiteurs / créditeurs, TEG, plafonds · Rédigé le 2026-10-13 · Rédacteur : agent de recherche réglementaire (Claude)

Résultat principal : **aucun plafond de taux d'usure** n'a été trouvé pour les COOPEC / IMF dans les textes lus. Le dispositif trouvé est un dispositif de **transparence** (TEG, publication des conditions, plafond des pénalités de remboursement anticipé). Absence de preuve n'est pas preuve d'absence : voir Lacunes.

| id | règle (résumé fidèle) | source (titre, n°, date, article) | URL | confiance | vérification |
|----|----|----|----|----|----|
| RDC-TAU-001 | Le texte de la loi 11/020 (résumé) ne fixe aucun plafond de taux d'intérêt ; il impose aux IMF de fournir régulièrement des informations complètes sur le coût des produits et exonère de l'impôt sur le chiffre d'affaires les intérêts et commissions de microfinance. | Loi n° 11/020, 15/09/2011, art. 54 et 60 al. 2 (résumé leganet) | https://www.leganet.be/Legislation/Droit%20economique/Banques/Loi.11.020.15.09.2011.htm | MOYENNE | ◐ |
| RDC-TAU-002 | Les établissements assujettis (établissements de crédit et IMF) sont libres de rémunérer les dépôts d'épargne. | Instruction BCC n° 38, 03/01/2019, art. 15 | https://legalrdc.com/wp-content/uploads/2020/06/Recueil_des_textes_reglementaires_Microfinance_19_08_2019_12H.pdf (p. 117) | MOYENNE | ◐ |
| RDC-TAU-003 | Le TEG (taux annuel actuariel, incluant intérêts, frais, commissions liés à l'octroi) est communiqué obligatoirement dans l'offre de crédit ; il est calculé au plus tard à la signature ; intérêts calculés par méthode dégressive ; TEG non applicable aux prêts à taux réglementé ou bonifié. | Instruction BCC n° 38, art. 2 à 5 et 11 | https://legalrdc.com/wp-content/uploads/2020/06/Recueil_des_textes_reglementaires_Microfinance_19_08_2019_12H.pdf (pp. 114-116) | MOYENNE | ◐ |
| RDC-TAU-004 | Les pénalités de retard sont exclues du calcul du TEG ; en cas de remboursement anticipé à l'initiative de l'emprunteur, les pénalités sont limitées à 50 % des intérêts restant dus. | Instruction BCC n° 38, art. 10 et 14 | https://legalrdc.com/wp-content/uploads/2020/06/Recueil_des_textes_reglementaires_Microfinance_19_08_2019_12H.pdf (pp. 116-117) | MOYENNE | ◐ |
| RDC-TAU-005 | Publication mensuelle à la BCC du barème des taux créditeurs par maturité (CDF et devises) et du TEG moyen par catégorie de crédit ; affichage permanent des TEG individuels sur chaque crédit. | Instruction BCC n° 38, art. 16 | https://legalrdc.com/wp-content/uploads/2020/06/Recueil_des_textes_reglementaires_Microfinance_19_08_2019_12H.pdf (pp. 117-118) | MOYENNE | ◐ |
| RDC-TAU-006 | Les conditions de banque (taux, prélèvements obligatoires, commissions, frais d'assurance et d'autres services) sont publiées trimestriellement et après tout changement (affichage, site internet), en français et langues nationales, police au moins 12 ; copie à la BCC. | Instruction BCC n° 40, 03/01/2019, art. 2 à 5 | https://legalrdc.com/wp-content/uploads/2020/06/Recueil_des_textes_reglementaires_Microfinance_19_08_2019_12H.pdf (pp. 127-128) | MOYENNE | ◐ |
| RDC-TAU-007 | Frais et commissions : liste fermée (dossier, assurance, hypothèque, mise en place, inscription des gages, supervision, commissions de retrait et trimestrielle, épargne obligatoire) ; tout autre frais requiert l'autorisation préalable de la BCC et les modifications d'opérations de banque lui sont communiquées avant application. | Instruction BCC n° 40, art. 8 et 12 | https://legalrdc.com/wp-content/uploads/2020/06/Recueil_des_textes_reglementaires_Microfinance_19_08_2019_12H.pdf (pp. 128-130) | MOYENNE | ◐ |
| RDC-TAU-008 | Modification des conditions d'un prêt à taux variable : préavis écrit de 30 jours calendaires. | Instruction BCC n° 40, art. 16 | https://legalrdc.com/wp-content/uploads/2020/06/Recueil_des_textes_reglementaires_Microfinance_19_08_2019_12H.pdf (p. 131) | MOYENNE | ◐ |

## Choix de produit (hors réglementation)

- Taux nominal, taux de pénalité de retard, taux des produits d'épargne : libres (sous réserve de transparence et du plafond de 50 % sur le remboursement anticipé).
- Devise des taux (CDF / USD) et barème par devise : choix de produit, avec reporting mensuel obligatoire.

## Implémentation dans EDIP

| règles | ticket | code | date | note |
|----|----|----|----|----|
| RDC-TAU-001 (voir note) | EDIP-593 | sfd-credit-service : ControleUsureServiceImpl, SeuilUsureServiceImpl ; tests ControleUsureServiceImplTest et SeuilUsureServiceImplTest (« aucun seuil applicable → aucun blocage ») | 2026-12-11 | RDC : aucun plafond légal trouvé, donc aucun seuil pré-rempli ni blocage ; TEG seulement restitué |
| RDC-TAU-004 (voir note) | EDIP-593 | sfd-credit-service : SimulationServiceImpl ; test SimulationServiceImplTest « pénalités de retard hors TEG » | 2026-12-11 | Pénalités de retard exclues du TEG |

## Lacunes / à confirmer

- NON TROUVÉ : texte fixant un taux d'usure ou un plafond de taux débiteur pour COOPEC/IMF. Un mémoire cité par une recherche web (secondaire, ~2004, BASSE) dit que l'Instruction n° 1 aux IMF n'impose pas de limite au taux débiteur ; l'Instruction n° 1 n'a pas été lue ici.
- NON TROUVÉ : régime du taux d'usure du droit commun congolais (Code civil / pénal), non recherché au-delà du périmètre BCC.
- À vérifier : modifications des Instructions 37, 38, 40 depuis le recueil d'août 2019.
