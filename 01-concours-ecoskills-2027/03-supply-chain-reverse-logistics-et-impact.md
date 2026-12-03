# Supply Chain, Logistique Inverse, Impact Économique & Méthodologie de Mesure (MRV)

**Auteurs cibles :** Ngô Xuan Nam *(Lead Supply Chain, Reverse Logistics & Sustainability)* · Nghomsi Feukouo Ravel *(Économie & Emploi)* · Meli William *(Modèle opérationnel terrain)*  
**Objet :** Répondre rigoureusement aux exigences analytiques identifiées par l'équipe : flux physiques de matières, coûts opérationnels, responsabilités, impact économique/emploi, et justification méthodologique des objectifs d'impact.

---

## 1. Architecture des Flux Physiques de Matières (Material Flow)

Le système gère **deux flux complémentaires** sur une colonne vertébrale numérique unique :

### 1.1. Flux Primaire — Déchets Ménagers Quotidiens (Cœur du projet)
```mermaid
flowchart LR
    A["1. Ménages & Commerces<br/>Dépôt / Signalement<br/>(App / USSD / SMS)"] --> B["2. Points de Collecte<br/>Tri assisté par Agents Trieurs<br/>(Plastique, Métal, Carton, Verre, Organique)"]
    B --> C["3. Collecte Optimisée<br/>Camions opérateur (ex. HYSACAM)<br/>Tournées guidées par Back-office"]
    C --> D1["4a. Unité de Valorisation Opérateur<br/>(Modèle grossiste type Camtel)<br/>Traitement & revente matières"]
    C --> D2["4b. Recycleurs Spécialisés Tiers<br/>(Marketplace B2B)<br/>Achat lots triés traçables"]
    C --> D3["4c. Fraction Ultime Non-Recyclable<br/>Enfouissement contrôlé réduit"]
    D1 --> E["5. Industrie & Marché Local<br/>Réinjection matières premières secondaires"]
    D2 --> E
```

### 1.2. Flux Secondaire — Logistique Inverse & Réemploi BTP (Module Eiffage)
1. **Chantier émetteur :** Inventaire numérique des surplus (bois, palettes, aciers, équipements, gravats triés) avant évacuation en benne tout-venant.
2. **Qualification & Matching :** Mise en ligne sur le module BTP de la marketplace avec fiches techniques, photos et disponibilités.
3. **Logistique inverse (Reverse Logistics) :** Mutualisation des retours à vide des camions approvisionnant les chantiers pour transporter les matériaux vers un chantier receveur, une matériauthèque ou un recycleur.
4. **Traçabilité ESG :** Émission d'un certificat de réemploi/valorisation utilisable dans le reporting carbone du constructeur (ex. Eiffage).

---

## 2. Responsabilités des Parties Prenantes (Matrice Opérationnelle)

| Partie prenante | Responsabilités opérationnelles | Bénéfices directs |
| :--- | :--- | :--- |
| **Citoyens & Commerces** | Signalent les dépôts sauvages, déposent aux points indiqués, adoptent progressivement le pré-tri | Quartiers propres, meilleure santé publique, éco-crédits / incitations |
| **Agents Trieurs (Points de collecte)** | Recrutés par l'opérateur de collecte ; trient les matières valorisables **avant** le passage du camion, pèsent et enregistrent les lots sur l'app | Emploi formel, sécurité accrue, rémunération fixe + prime au volume trié |
| **Opérateur de Collecte (ex. HYSACAM)** | Gère les camions, supervise les trieurs, exploite le back-office ; **peut aussi valoriser/revendre lui-même certaines matières** (modèle Camtel) | Réduction des km/carburant, nouvelle ligne de revenus (vente de matières), image modernisée |
| **Recycleurs & Industriels Tiers** | Achètent des lots déjà triés et qualifiés via la marketplace | Approvisionnement régulier, meilleure pureté des matières, coûts de tri réduits |
| **Municipalités / Collectivités** | Supervisent les indicateurs de propreté, co-financent le SaaS, soutiennent les campagnes « Ville Propre » | Réduction des décharges sauvages, maîtrise budgétaire, données fiables pour bailleurs |
| **Entreprises BTP (Module secondaire)** | Publient leurs surplus chantiers et sourcent des matériaux réemployables | Baisse des coûts de mise en décharge, conformité REP/ESG, réduction bilan carbone |

---

## 3. Modèle Économique & Structure de Coûts (Pilote 12 mois)

### 3.1. Coûts Opérationnels & Investissement du Pilote (1 Arrondissement, 12 mois)
- **CAPEX / Mise en place plateforme (20 000 – 37 500 € / ~13 – 24,5 M FCFA) :**
  - Développement MVP & déploiement cloud : ~13 400 – 25 200 €
  - Passerelles paiements & USSD/SMS : ~1 500 – 3 050 €
  - Déploiement terrain, formation, conformité RGPD/Loi 2024/017 : ~3 050 – 6 100 €
  - Réserve imprévus (10 %) : ~1 850 – 3 050 €
- **OPEX Terrain (portés conjointement par l'opérateur partenaire & les revenus générés) :**
  - Rémunération des agents trieurs aux points de collecte (financée partiellement par la valeur de revente des matières triées + budget propreté municipal).
  - Équipements de protection individuelle (EPI : gants, gilets, bottes), balances portables et bacs de pré-tri.
  - Maintenance cloud, SMS/USSD et support technique (~150 – 300 €/mois en phase pilote).

### 3.2. Sources de Revenus (Plateforme + Écosystème)
1. **Abonnement SaaS B2G / B2B** (communes, opérateurs de collecte, entreprises BTP).
2. **Commission Marketplace (3 à 5 %)** sur les transactions conclues de matières recyclables et surplus BTP.
3. **Vente directe de matières valorisées par l'opérateur** (partage de valeur / modèle grossiste type Camtel : l'opérateur vend aux industriels locaux et recycleurs).
4. **Reporting ESG / Données circulaires agrégées** & parrainage de campagnes « Ville Propre ».

---

## 4. Contributions sur l'Économie, l'Emploi et les « Villes Propres »

*Volet renforcé suite aux propositions de Ravel et William Meli (3 décembre 2026) :*

1. **Création d'emplois formels à fort impact social :**
   - **Agents trieurs aux points de collecte :** recrutement local de jeunes et travailleurs informels formalisés pour trier avant le passage des bennes.
   - **Agents de traitement & valorisation :** équipes recrutées par les sociétés de collecte et les PME de recyclage pour le lavage, broyage, compactage et conditionnement des matières.
   - **Emplois logistiques & numériques :** chauffeurs/collecteurs optimisés, superviseurs de zone, techniciens plateforme.
   - *Estimation pilote (1 arrondissement) :* **30 à 60 emplois directs** (trieurs, agents de valorisation, superviseurs) et **150 à 200 acteurs indirects** formalisés dès l'année 1.
2. **Dynamisation de l'économie circulaire locale :**
   - Transformation d'un poste de coût municipal (enfouissement pur) en **chaîne de valeur rentable** (revente de plastique PET/PEHD, aluminium, ferraille, carton, verre).
   - Facilitation du travail des entreprises de collecte grâce à une meilleure visibilité des volumes et à la réduction des collectes inutiles.
3. **Contribution aux initiatives « Villes Propres » :**
   - Éradication progressive des points noirs (dépôts sauvages), diminution des risques d'inondation (caniveaux moins obstrués par les plastiques) et amélioration du cadre de vie municipal.

---

## 5. Hypothèses & Méthodologie de Mesure d'Impact (MRV — Monitoring, Reporting, Verification)

*Réponse directe au point de Ngô Xuan Nam : « Les objectifs d'impact sont intéressants, mais nous avons besoin d'hypothèses plus solides et de méthodes de mesure pour les justifier. »*

| Objectif cible (Pilote 12 mois) | Hypothèse de base (Baseline) | Méthode de mesure & vérification (MRV) |
| :--- | :--- | :--- |
| **-30 % de dépôts sauvages actifs** | Cartographie initiale (M0) des points noirs sur l'arrondissement pilote par relevé GPS + photos | Comparaison mensuelle du nombre de dépôts non résolus > 48h et du temps moyen d'intervention (*Mean Time To Collect*) dans le back-office |
| **-25 % de km de collecte à volume égal** | Relevé kilométrique moyen des tournées fixes actuelles de l'opérateur sur 30 jours (M0) | Suivi GPS des bennes + ratio `km parcourus / tonne collectée` avant vs. après optimisation dynamique des tournées |
| **50 tonnes de matières valorisées (An 1)** | ~4,2 tonnes/mois sur 1 arrondissement (~140 kg/jour triés sur 5–10 points de collecte pilotes, soit ~15–28 kg/point/jour — hypothèse conservatrice) | Pesée systématique à chaque point de collecte + bordereaux de réception signés par les acheteurs/recycleurs sur la marketplace |
| **CO2 évité (calculé, non deviné)** | Facteurs d'émission reconnus (ADEME / GIEC / EPA WARM) par type de matière (ex. plastique recyclé vs. vierge, carburant diesel économisé : ~2,68 kg CO2e/litre) | Formule transparente : `CO2_évité = Σ(Poids_matière_i × Facteur_i) + (Litres_carburant_économisés × 2,68)` |
| **Emplois créés / formalisés** | 0 trieur structuré aux points de collecte à M0 | Contrats/registres de l'opérateur partenaire + nombre de comptes actifs d'agents trieurs et collecteurs rémunérés via le système |
| **5 000 utilisateurs engagés** | Population d'un arrondissement urbain type (150 000 – 300 000 hab.) → taux d'adoption cible de 1,5 à 3 % | Comptes actifs uniques (App + Web + numéros USSD uniques ayant effectué ≥ 1 action) |

> **Principe de rigueur :** Aucun chiffre d'impact n'est revendiqué comme acquis avant le pilote. Tous les indicateurs disposent d'une **baseline à M0**, d'une **formule de calcul vérifiable** et d'une **source de preuve auditable** (pesée, GPS, bordereau marketplace).
