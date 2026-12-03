# Flux Opérationnels Terrain, Coûts & Gouvernance Locale (Cameroun)

**Objet :** Détailler concrètement le fonctionnement opérationnel quotidien sur le terrain camerounais (Yaoundé puis Douala), la structure des coûts en **FCFA (XAF) / EUR** et la répartition claire des responsabilités entre toutes les parties prenantes.

---

## 1. Cycle Quotidien des Flux de Matières sur le Pilote (1 Arrondissement — Yaoundé)

### Étape 1 — Dépôt & Signalement *(Citoyens & Commerces)*
- Les ménages et commerçants déposent leurs déchets aux points de collecte identifiés (bacs publics) ou signalent un dépôt sauvage / bac saturé via l'**App mobile légère (3G/4G)** ou par **USSD/SMS**.
- Les ménages volontaires déjà sensibilisés déposent directement dans les bacs pré-triés (plastique / sec vs. humide).

### Étape 2 — Tri Assisté avant Collecte *(Agents Trieurs aux Points de Collecte)*
- Sur chaque point de collecte pilote (5 à 10 points), 2 à 3 **agents trieurs recrutés et équipés (EPI)** assurent le tri des déchets **avant le passage du camion**.
- Fractions extraites en priorité (forte demande locale) :
  1. **Plastique PET** (bouteilles) & **PEHD** (bidons, flacons)
  2. **Métaux** (canettes aluminium, ferraille)
  3. **Carton & papier propres**
  4. **Verre** (bouteilles réutilisables / calcin)
- Chaque lot trié est **pesé sur balance portable**, photographié et enregistré dans l'application Agent (horodatage + GPS + poids + catégorie).

### Étape 3 — Collecte Optimisée *(Opérateur de Collecte — ex. HYSACAM)*
- Le **back-office superviseur** agrège en temps réel le taux de remplissage des bacs, les signalements citoyens validés et les volumes de lots triés prêts à l'enlèvement.
- **Deux types de tournées :**
  - *Tournée déchets résiduels :* uniquement les fractions non valorisables vers la décharge contrôlée (volume réduit → allègement de Nkolfoulou).
  - *Tournée valorisation (ou enlèvement direct acheteur) :* récupération des lots propres vers l'unité de valorisation de l'opérateur ou les entrepôts des recycleurs acheteurs.

### Étape 4 — Double Valorisation & Revente *(Modèle Opérateur-Grossiste + Marketplace)*
- **Canal A — Valorisation interne opérateur (modèle « Camtel ») :** L'opérateur traite/compacte/broie certains flux stratégiques via ses propres équipes de valorisation et revend directement aux industriels.
- **Canal B — Marketplace Circulaire B2B/B2C :** Les autres lots triés (et les surplus de chantiers BTP en module secondaire) sont vendus aux PME locales de recyclage avec paiement sécurisé **MTN MoMo / Orange Money / Facturation B2B**.

---

## 2. Structure des Coûts & Modèle Financier du Pilote (12 mois — FCFA & EUR)

### 2.1. Investissement Initial Plateforme & Lancement (CAPEX Pilote)
| Poste budgétaire | Estimation FCFA (XAF) | Estimation EUR (€) | Financement cible |
| :--- | :---: | :---: | :--- |
| Développement & durcissement plateforme (Web, Mobile, API, Synchronisation & Alertes) | 8 000 000 – 15 000 000 | 12 200 – 22 900 € | Prix concours, subventions, fonds propres/incubateur |
| Passerelles Paiement (MTN MoMo / Orange Money) & USSD/SMS | 1 000 000 – 2 000 000 | 1 500 – 3 050 € | Subventions / partenaires télécoms |
| Hébergement Cloud, sécurité, monitoring & conformité Loi 2024/017 | 800 000 – 1 500 000 | 1 200 – 2 300 € | Abonnement SaaS pilote |
| Déploiement terrain, formation agents, EPI pilotes & sensibilisation | 2 000 000 – 4 000 000 | 3 050 – 6 100 € | Co-financement commune / bailleurs (AFD, GIZ, FEICOM) |
| Réserve imprévus (10 %) | 1 200 000 – 2 000 000 | 1 850 – 3 050 € | Réserve sécurité |
| **TOTAL CAPEX PILOTE (12 mois)** | **13 000 000 – 24 500 000 FCFA** | **20 000 – 37 500 €** | **Mix subventions + partenariats** |

### 2.2. Coûts Récurrents d'Exploitation (OPEX Mensuel estimé en phase pilote)
- **Plateforme numérique (Éco-Responsable) :** ~100 000 – 200 000 FCFA/mois (serveurs, crédits SMS/USSD, maintenance).
- **Opérations terrain (portées par l'opérateur partenaire + autofinancement partiel via vente des matières) :** salaires + primes au poids des agents trieurs, consommables EPI, carburant des tournées (compensé par la baisse de -25 % des km).

---

## 3. Gouvernance Locale & Matrice des Responsabilités (RACI simplifié)

| Domaine | Équipe Éco-Responsable / Kernel Forge | Opérateur de Collecte *(ex. HYSACAM)* | Mairie d'Arrondissement & CUY/CUD | Recycleurs & Industriels Locaux | Citoyens & Commerces |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Plateforme numérique (App, Web, USSD, Maintenance)** | **Responsable (R/A)** | Consulté (C) | Informé (I) | Utilisateur (I) | Utilisateur (I) |
| **Souveraineté des données d'exploitation tournées** | Sous-traitant technique | **Propriétaire (A)** | Accès indicateurs agrégés | — | Données perso protégées (Loi 2024/017) |
| **Recrutement & gestion des agents trieurs / collecteurs** | Formation outil (C) | **Responsable (R/A)** | Appui institutionnel (C) | Partenaire emploi | Bénéficiaires |
| **Qualité du tri & pesée aux points de collecte** | Outil de traçabilité | **Responsable (R/A)** | Contrôle propreté | Vérification réception | Pré-tri progressif |
| **Campagnes « Villes Propres » & sensibilisation** | Co-animation (R) | Co-animation (R) | **Sponsor & Pilote (A)** | Parrainage possible | Participation active |
| **Achat / Revente des matières recyclées** | Opérateur Marketplace (R) | Vendeur / Valorisateur (R) | Suivi tonnage détourné | **Acheteur / Transformateur (R)** | Vendeurs / Acheteurs B2C |

> **Principe clé de partenariat institutionnel :** Éco-Responsable **outille et renforce** l'opérateur historique et la municipalité sans jamais empiéter sur leurs prérogatives contractuelles ni confisquer leurs données d'exploitation.
