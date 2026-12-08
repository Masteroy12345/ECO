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

## 4. Exigences Non-Fonctionnelles, Cartographie (CoMaps) & Transparence Réglementaire

1. **Cartographie & Navigation GPS — Intégration CoMaps (`https://www.comaps.app/`) :**
   - Pour la cartographie mobile et la navigation GPS des agents de collecte, camions et citoyens, Éco-Responsable s'appuie sur **CoMaps** (fork communautaire open source d'Organic Maps créé en 2025, sous licence **Apache 2.0**, gratuit, axé confidentialité et **100 % hors ligne** pour les cartes et le guidage GPS).
   - **Intégration technique :** ouverture directe d'itinéraires et points de collecte via **Deep Links / API URL CoMaps** (ou réutilisation des briques open source Apache 2.0), réduisant à **0 €** les coûts de licence cartographique (pas de facturation Google Maps API) et garantissant la navigation GPS même en zone blanche, tandis que la connexion Internet reste requise pour l'envoi temps réel des alertes citoyennes.
2. **Performance & Sobriété :** Application mobile < 15 Mo, consommation < 2 Mo/session, temps de réponse < 2 s en 3G, synchronisation automatique des données (connexion Internet requise pour l'envoi temps réel des alertes ; repli USSD/SMS sans data).
2. **Modularité internationale :** Interface multilingue (FR/EN dès le MVP), multi-devises (FCFA, EUR, USD), connecteurs de paiement activables par pays.
3. **Conformité données personnelles :** *Privacy-by-Design* compatible **RGPD (UE)** et **loi camerounaise n° 2024/017**.
4. **Transparence concours Agorize :** Tous les chiffres d'impact présentés en Étape 1 (Idéation) sont explicitement qualifiés d'**objectifs cibles mesurables lors du pilote de 12 mois**, appuyés par des hypothèses vérifiables (voir [`03-supply-chain-reverse-logistics-et-impact.md`](./03-supply-chain-reverse-logistics-et-impact.md)). La démo est présentée honnêtement comme un **prototype démonstrateur (MVP)**.

---

## 5. Estimation Détaillée des Dépenses — Prototype Pilote An 1 (Yaoundé, ≤ 5 M FCFA) & Évolution 3 Ans

*Conçu pour un premier déploiement maîtrisé sur **1 arrondissement de Yaoundé** (faible volume d'utilisateurs au démarrage, **5 points de collecte pilotes**), le budget complet de l'An 1 reste volontairement **sous la barre des 5 millions FCFA (`4 800 000 FCFA` / `7 320 €`)**, avant de monter en puissance en An 2 et An 3 au rythme de l'adoption.*

### 5.1. Poste A — Création du Prototype Logiciel & Forfait Ingénierie Équipe (Bloc Unique)
| Rubrique | Prestations incluses (forfait global collectif) | EUR (€) | FCFA (XAF) |
| :--- | :--- | :---: | :---: |
| **A. Conception, Développement & Ingénierie Équipe** | Forfait global couvrant l'architecture full-stack, le Backend/API/BDD, le Frontend Web (Back-office & Marketplace), l'Application Mobile légère (< 15 Mo), les intégrations SMS/USSD & paiements (MoMo/OM/Stripe), les tests QA et la conformité (RGPD / Loi 2024/017) | **3 505 €** | **2 300 000** |

### 5.2. Poste B — Matériel Pilote Essentiel (5 Points de Collecte à Yaoundé)
| Rubrique | Quantité & Spécifications | EUR (€) | FCFA (XAF) |
| :--- | :--- | :---: | :---: |
| **B1. Smartphones Android Agents** | 5 terminaux Android 3G/4G pour les 5 points pilotes (suivi GPS & saisie des lots) | 495 € | 325 000 |
| **B2. Balances portables digitales** | 5 balances électroniques (100–150 kg) pour la pesée MRV des matières triées | 265 € | 175 000 |
| **B3. Équipements de Protection Individuelle (EPI)** | 10 kits complets agents trieurs (gants anti-coupure, bottes, gilets haute visibilité, masques) | 305 € | 200 000 |
| **B4. Bacs / Sacs de pré-tri & signalétique** | 10 bacs/sacs renforcés de pré-tri + panneaux bilingues FR/EN sur les 5 points pilotes | 690 € | 450 000 |
| **Sous-total Poste B (Matériel & Terrain)** | | **1 755 €** | **1 150 000** |

### 5.3. Poste C — Cloud, Télécoms, Formation & Maintenance (An 1 — Faible Charge Démarrage)
| Rubrique | Détail sur 12 mois | EUR (€) | FCFA (XAF) |
| :--- | :--- | :---: | :---: |
| **C1. Hébergement Cloud léger, Domaine & SSL** | Serveur VPS / Render / Supabase adapté à la charge de démarrage + sauvegardes (12 mois) | 305 € | 200 000 |
| **C2. Crédits SMS/USSD & Data Agents** | Crédits passerelle SMS/USSD citoyens + forfaits data des 5 terminaux agents (12 mois) | 460 € | 300 000 |
| **C3. Formation & Sensibilisation quartier** | Formation superviseurs & agents trieurs + supports/flyers de lancement sur l'arrondissement | 380 € | 250 000 |
| **C4. Maintenance corrective & suivi MRV (An 1)** | Support technique et reporting mensuel des indicateurs pilotes (12 mois) | 305 € | 200 000 |
| **Sous-total Poste C (Exploitation An 1)** | | **1 450 €** | **950 000** |

### 5.4. Récapitulatif Général (An 1) & Trajectoire Financière sur 3 Ans
- **Poste A — Forfait Création du Prototype & Ingénierie Équipe (bloc unique) :** `3 505 €` (`2 300 000 FCFA` — 47,9 %)
- **Poste B — Matériel Pilote Essentiel (5 points) :** `1 755 €` (`1 150 000 FCFA` — 24,0 %)
- **Poste C — Cloud, SMS/USSD, Formation & Maintenance An 1 :** `1 450 €` (`950 000 FCFA` — 19,8 %)
- **Poste D — Provision imprévus (~8,3 %) :** `610 €` (`400 000 FCFA` — 8,3 %)
- **TOTAL PROTOTYPE PILOTE AN 1 (YAOUNDÉ) :** **`7 320 €` (`4 800 000 FCFA`)** — *soit **`0,032 %`** seulement de la dépense annuelle de Yaoundé (`~15 Mds FCFA/an`), amorti en **3 à 6 mois** dès les premiers volumes recyclés et économies carburant (`25 à 43 M FCFA` de bénéfices combinés estimés sur l'An 1).*
- **Évolution An 2 & An 3 :** **An 2** (`15 à 25 M FCFA` / `23–38 k€` pour l'extension aux 7 arrondissements de Yaoundé + Douala, serveurs haute charge & 50+ points, co-financée par les recettes An 1) → **An 3** (autofinancement par le SaaS B2G/B2B, commissions Marketplace et crédits carbone MRV sur le Cameroun, l'Afrique et l'international).
