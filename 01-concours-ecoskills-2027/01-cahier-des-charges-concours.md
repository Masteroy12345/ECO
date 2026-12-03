# Cahier des Charges & Spécifications — Concours EcoSkills Challenge 2027

**Projet :** Éco-Responsable (ID Agorize : `68322`)  
**Statut :** Document de cadrage v1.0 (pré-produit après la réunion d'alignement du 3 décembre 2026 — ouvert aux ajustements d'équipe)

---

## 1. Positionnement & Périmètre du Projet (Synthèse Équipe)

Suite aux échanges entre **William Meli**, **Ngô Xuan Nam**, **Oumou Tourab Aliyatou Rachid (`Nadia~`)** et **Ravel**, le périmètre d'Éco-Responsable est structuré en **architecture à deux niveaux** afin d'être à la fois **ancré dans le besoin vital quotidien** et **hautement pertinent pour le jury Eiffage** :

### Niveau 1 — Cœur Primaire : Gestion des Déchets Ménagers & Recyclage Inclusif
- **Objectif principal :** Permettre aux villes — en particulier dans les pays où le tri sélectif n'est pas encore ancré dans les habitudes quotidiennes — de passer d'une gestion linéaire (dépôts sauvages / décharge à ciel ouvert) à une **boucle circulaire structurée**.
- **Innovation terrain clé :**
  1. **Signalement participatif multi-canal** (App mobile légère avec synchronisation, Web, et passerelle USSD/SMS pour téléphones basiques).
  2. **Tri assisté aux points de collecte :** Les opérateurs de collecte recrutent des **agents trieurs** postés aux points de regroupement afin de trier les déchets *avant* le passage des camions de collecte.
  3. **Double valorisation (Modèle « Opérateur-Grossiste » type Camtel / MTN / Orange) :** En plus d'alimenter les recycleurs spécialisés tiers, la société de collecte peut elle-même traiter/recycler certaines matières stratégiques (plastique PET/PEHD, métaux, carton) en recrutant des équipes de valorisation dédiées, puis revendre ces matières premières secondaires sur le marché.

### Niveau 2 — Modules Complémentaires Stratégiques (Levier B2B & Pertinence Eiffage)
Ces modules se greffent sur la même infrastructure logicielle et renforcent le poids économique et industriel du projet pour le concours Eiffage :
1. **Module Marketplace Circulaire B2B / B2C :** Place de marché traçable reliant opérateurs de collecte, recycleurs, PME et citoyens pour acheter/vendre des lots de matières recyclées ou réemployables, avec **paiements universels plug-and-play** (CB/SEPA/SWIFT en Europe, Mobile Money en Afrique, facturation B2B, éco-crédits).
2. **Module Réemploi Matériaux de Construction & Logistique Inverse (Reverse Logistics BTP) :** Extension dédiée aux chantiers (bois, palettes, aciers, gravats valorisables, surplus de matériaux), directement alignée sur les enjeux d'**Eiffage** (les déchets de construction/démolition représentent > 35 % des déchets en Europe).

---

## 2. Proposition de Valeur Unique (UVP) — Ce qui nous différencie

*Réponse directe au point soulevé par Ngô Xuan Nam : « Qu'est-ce qui différencie Éco-Responsable des plateformes existantes de gestion des déchets et marketplaces de recyclage ? »*

| Critère | Apps Civic-Tech classiques (ex. FixMyStreet, DansMaRue) | Marketplaces de déchets B2B classiques (ex. Backacia, Excess Materials) | **ÉCO-RESPONSABLE** |
| :--- | :--- | :--- | :--- |
| **Périmètre** | Signalement citoyen uniquement (pas de valorisation) | Revente B2B uniquement (pas de collecte municipale) | **Chaîne complète unifiée** : Signalement → Tri terrain → Collecte optimisée → Valorisation/Revente |
| **Maturité du tri requise** | Suppose un service public mature et un tri à la source acquis | Suppose des flux industriels déjà triés et qualifiés | **Conçu pour créer l'habitude du tri** grâce aux agents trieurs aux points de collecte + suivi digital |
| **Accessibilité numérique** | Smartphone + 4G/5G requis | Web desktop B2B uniquement | **Inclusif & Sobre en data** : App légère (< 15 Mo, optimisée 3G) + Web + **USSD/SMS** (téléphones sans internet) |
| **Modèle économique opérateur** | Coût pur pour la mairie | Commission B2B uniquement | **Double moteur de revenus** : SaaS opérateurs/communes + Revente matières (modèle opérateur-recycleur) + Commission marketplace |
| **Duplicabilité** | Lié à une ville spécifique | Marchés matures uniquement (Europe/USA) | **Global-First, Local-Proven** : Prouvé en contexte contraint (Cameroun), déployable partout (Afrique, Europe, Monde) |

> **UVP en une phrase :** *Éco-Responsable est la première plateforme modulaire qui relie la collecte quotidienne des déchets ménagers, le tri assisté créateur d'emplois et une marketplace circulaire B2B/B2C (incluant le réemploi BTP), capable de fonctionner aussi bien en contexte contraint (réseau 3G contraint / USSD) que dans les métropoles hyper-connectées.*

---

## 3. Spécifications Fonctionnelles (Périmètre Concours & MVP)

### 3.1. Module A — Collecte Urbaine Intelligente & Signalement (Cœur)
- **F1 — Signalement géo-localisé :** Photo compressée, coordonnées GPS, catégorie de déchet, niveau d'urgence, suivi de statut (*Signalé → En cours de tri → Collecté → Valorisé*).
- **F2 — Passerelle USSD / SMS :** Menu interactif sans internet pour signaler un dépôt ou consulter les jours de passage.
- **F3 — Calendrier & Notifications :** Horaires de passage par quartier, alertes de collecte et rappels de tri.
- **F4 — Application Agent Trieur / Collecteur :** Pointage au point de collecte, saisie des poids triés par matière (plastique, métal, carton, verre, organique), déclaration d'incidents terrain.
- **F5 — Back-office Opérateur & Municipalité :** Carte thermique des dépôts, planification et optimisation des tournées, suivi de flotte, tableau de bord « Ville Propre ».

### 3.2. Module B — Marketplace Circulaire B2B / B2C (Complémentaire)
- **F6 — Publication de lots :** Mise en vente de matières triées/recyclées (par l'opérateur de collecte, un recycleur ou une entreprise) avec photos, poids, qualité/grade et localisation.
- **F7 — Achat & Paiement sécurisé (Escrow) :** Paiement multi-passerelles (Mobile Money, CB/Stripe, virement/facturation B2B) libéré après validation physique du lot.
- **F8 — Traçabilité & Certificat de valorisation :** Génération automatique d'un bordereau de suivi (poids détourné de la décharge, estimation CO2 évité).

### 3.3. Module C — Réemploi Chantier & Reverse Logistics (Extension Eiffage / BTP)
- **F9 — Catalogue Surplus & Déconstruction :** Déclaration des lots de matériaux de chantier réemployables (bois, palettes, métaux, revêtements, équipements).
- **F10 — Matching logistique inverse :** Mise en relation entre chantiers émetteurs, chantiers receveurs et transporteurs à vide pour limiter les kilomètres à vide.

---

## 4. Exigences Non-Fonctionnelles & Transparence Réglementaire

1. **Performance & Sobriété :** Application mobile < 15 Mo, consommation < 2 Mo/session, temps de réponse < 2 s en 3G, synchronisation automatique des données (connexion Internet requise pour l'envoi temps réel des alertes ; repli USSD/SMS sans data).
2. **Modularité internationale :** Interface multilingue (FR/EN dès le MVP), multi-devises (FCFA, EUR, USD), connecteurs de paiement activables par pays.
3. **Conformité données personnelles :** *Privacy-by-Design* compatible **RGPD (UE)** et **loi camerounaise n° 2024/017**.
4. **Transparence concours Agorize :** Tous les chiffres d'impact présentés en Étape 1 (Idéation) sont explicitement qualifiés d'**objectifs cibles mesurables lors du pilote de 12 mois**, appuyés par des hypothèses vérifiables (voir [`03-supply-chain-reverse-logistics-et-impact.md`](./03-supply-chain-reverse-logistics-et-impact.md)). La démo est présentée honnêtement comme un **prototype démonstrateur (MVP)**.

---

## 5. Estimation Détaillée des Dépenses (Création du Système, Matériel, Travail Équipe & Exploitation An 1)

*Cette section liste de façon exhaustive l'ensemble des dépenses nécessaires pour concevoir, développer, équiper et déployer le pilote complet (12 mois sur 1 arrondissement pilote de 10 points de collecte), en EUR (€) et en FCFA (XAF).*

### 5.1. Poste A — Création du Système & Travail de l'Équipe d'Ingénierie
| Rubrique | Prestations détaillées | EUR (€) | FCFA (XAF) |
| :--- | :--- | :---: | :---: |
| **A1. Direction Technique, Lead Dev & Architecture** | Architecture full-stack, sécurité, coordination Git/CI, intégration continue & recettes | 3 810 € | 2 500 000 |
| **A2. Développement Backend, API & Base de données** | API REST, PostgreSQL/PostGIS, optimisation de tournées, moteur MRV & logs | 3 810 € | 2 500 000 |
| **A3. Développement Frontend Web & Design UI/UX** | Maquettes ergonomiques, Back-office opérateur/mairie, interface Marketplace B2B/B2C | 3 050 € | 2 000 000 |
| **A4. Développement Application Mobile Légère** | App Citoyen + App Agent Trieur/Collecteur (< 15 Mo, compression photo, sync résiliente) | 3 355 € | 2 200 000 |
| **A5. Intégrations Télécoms & Paiements Universels** | Passerelle USSD/SMS + connecteurs MTN MoMo / Orange Money / Stripe-CB + Escrow | 2 285 € | 1 500 000 |
| **A6. Tests QA, Sécurité & Conformité (RGPD / Loi 2024/017)** | Tests 3G & alertes temps réel, audit sécurité, documentation technique & manuels | 1 220 € | 800 000 |
| **Sous-total Poste A (Système & Travail équipe)** | | **17 530 €** | **11 500 000** |

### 5.2. Poste B — Matériel Informatique & Équipements Terrain (10 Points de Collecte)
| Rubrique | Quantité & Spécifications | EUR (€) | FCFA (XAF) |
| :--- | :--- | :---: | :---: |
| **B1. Smartphones durcis Agents & Superviseurs** | 15 terminaux Android 3G/4G durcis + coques renforcées + batteries externes | 2 285 € | 1 500 000 |
| **B2. Balances portables digitales** | 10 balances électroniques (100–150 kg) + kits d'étalonnage pour pesée MRV | 760 € | 500 000 |
| **B3. Bacs de pré-tri & signalétique bilingue** | 30 bacs compartimentés (Plastique, Métal, Carton/Verre) + panneaux FR/EN | 2 745 € | 1 800 000 |
| **B4. Équipements de Protection Individuelle (EPI)** | 30 kits complets agents trieurs (gants anti-coupure, bottes, gilets haute visibilité, masques) | 1 145 € | 750 000 |
| **B5. Kits GPS & supports cabines camions** | 5 kits de suivi kilométrique GPS pour bennes affectées à la zone pilote | 685 € | 450 000 |
| **Sous-total Poste B (Matériel & Terrain)** | | **7 620 €** | **5 000 000** |

### 5.3. Poste C — Cloud, Télécoms, Formation, Sensibilisation & Maintenance (An 1)
| Rubrique | Détail sur 12 mois | EUR (€) | FCFA (XAF) |
| :--- | :--- | :---: | :---: |
| **C1. Hébergement Cloud, Sauvegardes & SSL** | Serveurs API/BDD haute disponibilité, stockage photos, monitoring (12 mois) | 1 525 € | 1 000 000 |
| **C2. Crédits USSD/SMS & Forfaits Data Agents** | Crédits passerelle USSD/SMS citoyens + data mobile des 15 terminaux agents (12 mois) | 1 830 € | 1 200 000 |
| **C3. Formation équipes opérateurs & agents trieurs** | Ateliers pratiques terrain, prise en main app & consignes sécurité | 1 220 € | 800 000 |
| **C4. Campagne citoyenne « Quartier Propre »** | Supports de proximité, affiches, écoles/commerces, lancement officiel | 1 830 € | 1 200 000 |
| **C5. Maintenance évolutive & Support SLA (An 1)** | Support correctif, mises à jour sécurité & suivi mensuel des indicateurs MRV | 1 980 € | 1 300 000 |
| **Sous-total Poste C (Exploitation & Support An 1)** | | **8 385 €** | **5 500 000** |

### 5.4. Récapitulatif Général & Comparatif Annuel Entreprise
- **Poste A (Système & Travail équipe) :** `17 530 €` (`11 500 000 FCFA` — 47,5 %)
- **Poste B (Matériel & Terrain) :** `7 620 €` (`5 000 000 FCFA` — 20,7 %)
- **Poste C (Cloud, USSD, Formation & Support An 1) :** `8 385 €` (`5 500 000 FCFA` — 22,7 %)
- **Poste D (Provision imprévus 10 %) :** `3 355 €` (`2 200 000 FCFA` — 9,1 %)
- **TOTAL PILOTE CLÉ EN MAIN (12 MOIS) :** **`36 890 €` (`24 200 000 FCFA`)** *(option logicielle légère hors bacs/EPI : ~`26 000 €` / `17 000 000 FCFA` ; coût récurrent An 2+ : ~`5 300 – 7 600 €/an` / `3,5 – 5 M FCFA/an`)*.
- **Mise en perspective 1 an (opérateur type HYSACAM sur Yaoundé) :** face à une dépense générale annuelle de `~15 Mds FCFA/an` (`~22,9 M €`), la prise en charge complète du pilote ne représente que **`0,16 %`** (puis **`0,03 %`** dès l'An 2), pour un bénéfice combiné estimé (économies carburant/entretien + recettes recyclage) de **`25 à 43 M FCFA` dès l'An 1 sur 1 seul arrondissement** et **`> 570 M FCFA/an`** à l'échelle de Yaoundé dès l'An 2.
