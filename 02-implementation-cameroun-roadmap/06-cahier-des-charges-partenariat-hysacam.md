# Cahier des Charges Complet & Proposition de Partenariat — Adressé à HYSACAM

**Destinataire :** Direction Générale & Direction des Opérations — **HYSACAM (Hygiène et Salubrité du Cameroun)**  
**Porteur du projet :** Collectif technologique **Kernel Forge** / Équipe Internationale **Éco-Responsable** *(Université de Yaoundé I, Cameroun · Ho Chi Minh City University of Technology, Vietnam)*  
**Direction Technique & Coordination :** Nghomsi Feukouo Ravel *(Chef d'équipe & Lead Dev)*  
**Territoire pilote :** Yaoundé (1 arrondissement pilote, 12 mois) → Extension Yaoundé, Douala & Réseau National HYSACAM  
**Référence Concours International :** Une version complète et internationale du projet **Éco-Responsable** est actuellement en cours de soumission au concours international **EcoSkills Challenge 2027 (Groupe Eiffage / Agorize — Catégorie Économie circulaire, ID `68322`)**, offrant au pilote HYSACAM une visibilité internationale, un mentorat industriel de haut niveau et un levier d'accès à des co-financements verts.

---

## 1. Objet de la Proposition & Valeur Ajoutée pour HYSACAM

**Éco-Responsable** est une plateforme numérique participative et modulaire (Application Mobile légère & sobre en données, Back-office Web de supervision, Passerelle **USSD/SMS** sans Internet et **Marketplace circulaire**) conçue pour **renforcer et rentabiliser les opérations de HYSACAM sans jamais s'y substituer**.

### Pourquoi ce projet est stratégique pour HYSACAM ?
1. **Réduction directe des coûts d'exploitation (OPEX) :** L'optimisation des tournées guidée par les signalements citoyens et le remplissage des bacs vise **-25 % de kilomètres parcourus** à volume égal (économies majeures de carburant diesel et d'usure des bennes) et réduit le tonnage enfoui sur les décharges saturées (ex. **Nkolfoulou** à Yaoundé).
2. **Nouveau centre de profit — Modèle « Opérateur-Grossiste / Recycleur » (analogie Camtel / MTN / Orange) :**
   - Dans un pays où le tri domestique n'est pas encore généralisé, HYSACAM recrute et encadre des **agents trieurs** postés aux points de collecte qui trient les matières valorisables (plastique PET/PEHD, aluminium, ferraille, carton, verre) **avant le passage des camions**.
   - À l'image de **Camtel** qui fournit l'infrastructure tout en commercialisant ses propres offres sur le marché face à MTN et Orange, HYSACAM peut **à la fois** vendre des lots pré-triés propres aux PME locales de recyclage via la marketplace **ET** exploiter sa propre unité de traitement/recyclage pour revendre directement les matières premières secondaires sur le marché.
3. **Création d'emplois formels & Image institutionnelle renforcée :** Le dispositif crée des emplois traçables (trieurs, agents de valorisation, superviseurs) et positionne HYSACAM comme pionnier de l'économie circulaire moderne en Afrique centrale, appuyant concrètement les initiatives **« Villes Propres »** des Communautés Urbaines (CUY / CUD).
4. **Souveraineté totale des données :** Toutes les données d'exploitation des tournées et de la flotte demeurent la **propriété exclusive de HYSACAM**, en conformité stricte avec la **loi camerounaise n° 2024/017**.
5. **Rayonnement international (EcoSkills Challenge 2027 — Eiffage) :** Une version complète du système Éco-Responsable est en cours de soumission au **Tech Challenge EcoSkills 2027 d'Eiffage**, ce qui valorise immédiatement le partenariat pilote avec HYSACAM auprès des bailleurs internationaux (AFD, GIZ, Banque Mondiale, PNUD, UE, FEICOM).

---

## 2. Périmètre Fonctionnel & Technique Livré à HYSACAM

### 2.1. Modules Logiciels (Livrables Clé en Main)
- **Module 1 — App Mobile Citoyen (Android/iOS, < 15 Mo, optimisée 3G/4G) :** Signalement géo-localisé avec photo compressée, consultation des jours/heures de passage des bennes, carte des points de dépôt et cumul d'éco-crédits.
- **Module 2 — Passerelle USSD (`*XXX#`) & SMS :** Accès universel sur téléphones basiques (sans smartphone ni forfait Internet) pour signaler un bac plein ou un dépôt sauvage.
- **Module 3 — App Mobile Agent Trieur & Agent de Collecte :** Pointage au point de collecte, saisie des poids triés par matière (PET, PEHD, métal, carton, verre), génération de bordereaux numériques, mise à jour en temps réel des tournées et remontée d'incidents terrain.
- **Module 4 — Back-Office Web HYSACAM & Tableau de Bord Municipal :** Carte thermique temps réel des points noirs, qualification des signalements, planification et optimisation des tournées, suivi de flotte et des équipes, indicateurs de performance (tonnages triés, km économisés, CO2 évité).
- **Module 5 — Marketplace Circulaire B2B/B2C & Paiements Locaux :** Revente traçable des lots triés/recyclés aux recycleurs et industriels avec paiement sécurisé **MTN Mobile Money, Orange Money, virement bancaire et facturation B2B** (+ module secondaire Réemploi BTP activable sur les grands chantiers de Yaoundé et Douala).

### 2.2. Exigences Techniques Adaptées au Cameroun
- **Légère, Sobre & Synchronisée :** < 15 Mo installés, < 2 Mo par session, Android 7.0+ (2 Go RAM minimum), temps de réponse < 2 s sur réseau 3G ; connexion Internet requise pour l'envoi temps réel des alertes (avec synchronisation automatique en cas de micro-coupure et canal USSD/SMS pour les téléphones sans Internet).
- **Bilinguisme & Devise :** Français / Anglais natif · FCFA (XAF).
- **Sécurité & Conformité :** Chiffrement HTTPS/TLS, contrôle d'accès par rôle (RBAC), hébergement sécurisé et conformité **Loi n° 2024/017**.

---

## 3. Budget Détaillé & Liste Complète des Dépenses (Pilote 12 Mois — 1 Arrondissement Yaoundé)

*Budget transparent couvrant intégralement la **création du système**, les **honoraires/rémunération du travail de l'équipe**, le **matériel informatique et terrain**, les **frais télécoms/cloud**, le **déploiement/formation** et la **maintenance**.*

### 3.1. Poste A — Conception, Développement & Travail de l'Équipe (Honoraires & Ingénierie)
| Rubrique | Détail des prestations incluses | Estimation FCFA (XAF) | Estimation EUR (€) |
| :--- | :--- | :---: | :---: |
| **A1. Architecture, Chef de projet & Lead Dev** | Cadrage fonctionnel, architecture full-stack, sécurité, intégration continue, recettes & pilotage | 2 500 000 | 3 810 € |
| **A2. Développement Backend, API & Base de données** | API REST, PostgreSQL/PostGIS, moteur d'optimisation tournées, back-office données & logs MRV | 2 500 000 | 3 810 € |
| **A3. Développement Frontend Web & Design UI/UX** | Maquettes ergonomiques, portail superviseur HYSACAM, tableau de bord Mairie, interface Marketplace | 2 000 000 | 3 050 € |
| **A4. Développement Application Mobile Légère** | App Citoyen + App Agent Trieur/Collecteur (Android/iOS, compression photo, alertes temps réel & synchronisation) | 2 200 000 | 3 355 € |
| **A5. Intégrations Télécoms & Paiements Locaux** | Passerelle USSD/SMS (MTN/Orange/Camtel) + API MTN MoMo & Orange Money + Escrow B2B | 1 500 000 | 2 285 € |
| **A6. Tests QA, Sécurité & Conformité Loi 2024/017** | Tests terrain 3G/4G & alertes temps réel, audit sécurité, documentation technique & manuels utilisateurs | 800 000 | 1 220 € |
| **Sous-total Poste A (Travail & Création du système)** | | **11 500 000 FCFA** | **17 530 €** |

### 3.2. Poste B — Matériel Informatique, Équipements Terrain & Infrastructure (Pilote 10 Points de Collecte)
| Rubrique | Quantité & Spécifications | Estimation FCFA (XAF) | Estimation EUR (€) |
| :--- | :--- | :---: | :---: |
| **B1. Smartphones robustes Agents Trieurs & Collecteurs** | 15 appareils Android durcis (4G/3G, coques renforcées, powerbanks) pour 10 points + superviseurs | 1 500 000 | 2 285 € |
| **B2. Balances portables digitales (pesée des lots triés)** | 10 balances électroniques robustes (portée 100–150 kg) + kits d'étalonnage | 500 000 | 760 € |
| **B3. Bacs / Sacks de pré-tri & signalétique points pilotes** | 30 bacs/conteneurs compartimentés (Plastique, Métal, Carton/Verre) + panneaux bilingues FR/EN | 1 800 000 | 2 745 € |
| **B4. Équipements de Protection Individuelle (EPI)** | 30 kits complets agents trieurs (gants anti-coupure, bottes, gilets haute visibilité, masques) | 750 000 | 1 145 € |
| **B5. Boîtiers GPS / Support tablettes cabines bennes** | 5 kits de suivi GPS / supports cabines pour camions affectés à l'arrondissement pilote | 450 000 | 685 € |
| **Sous-total Poste B (Matériel & Équipements terrain)** | | **5 000 000 FCFA** | **7 620 €** |

### 3.3. Poste C — Cloud, Télécoms, Déploiement, Formation & Maintenance (Année 1)
| Rubrique | Détail sur 12 mois | Estimation FCFA (XAF) | Estimation EUR (€) |
| :--- | :--- | :---: | :---: |
| **C1. Hébergement Cloud, Sauvegardes & Nom de domaine** | Serveurs API/BDD haute disponibilité, stockage photos, SSL, monitoring (12 mois) | 1 000 000 | 1 525 € |
| **C2. Forfaits Data Agents & Crédits USSD/SMS** | Crédits passerelle USSD/SMS citoyens + data mobile mensuelle des 15 terminaux agents (12 mois) | 1 200 000 | 1 830 € |
| **C3. Formation équipes HYSACAM & Agents Trieurs** | Ateliers pratiques superviseurs, chauffeurs et agents trieurs + supports pédagogiques | 800 000 | 1 220 € |
| **C4. Sensibilisation citoyenne « Arrondissement Propre »** | Campagne de proximité (affiches, médias locaux, écoles/commerces, lancement officiel) | 1 200 000 | 1 830 € |
| **C5. Maintenance évolutive & Support technique (An 1)** | Support correctif SLA, mises à jour sécurité et accompagnement mensuel MRV | 1 300 000 | 1 980 € |
| **Sous-total Poste C (Exploitation, Déploiement & Support An 1)** | | **5 500 000 FCFA** | **8 385 €** |

### 3.4. Récapitulatif Global du Budget Pilote (12 Mois)
| Synthèse Budgétaire | FCFA (XAF) | EUR (€) | Part |
| :--- | :---: | :---: | :---: |
| **Poste A — Création du système & Travail équipe d'ingénierie** | 11 500 000 | 17 530 € | 47,5 % |
| **Poste B — Matériel informatique, pesée, bacs de tri & EPI** | 5 000 000 | 7 620 € | 20,7 % |
| **Poste C — Cloud, USSD/SMS, Formation, Sensibilisation & Support An 1** | 5 500 000 | 8 385 € | 22,7 % |
| **Poste D — Provision imprévus & contingence (10 %)** | 2 200 000 | 3 355 € | 9,1 % |
| **TOTAL GÉNÉRAL PILOTE CLÉ EN MAIN (12 MOIS)** | **24 200 000 FCFA** | **36 890 €** | **100 %** |

> **Modalités de co-financement souples proposées à HYSACAM :** Ce budget global peut être partagé entre **HYSACAM** (apport matériel/terrain ou prise en charge directe des EPI/bacs), les **collectivités locales (CUY / FEICOM)** et les **financements verts / prix concours** mobilisés par l'équipe Éco-Responsable (EcoSkills Challenge 2027, AFD, GIZ, PNUD). Une option **« Pilote Logiciel Léger »** (hors achat de bacs/EPI déjà disponibles chez HYSACAM) ramène l'enveloppe directe à **~17 000 000 FCFA (~26 000 €)**.

---

## 4. Apport Majeur sur l'Emploi & Comment Chaque Acteur Gagne de l'Argent

### 4.1. Apport Concret sur la Création et la Formalisation d'Emplois
L'un des apports socio-économiques les plus forts d'Éco-Responsable pour HYSACAM et les autorités camerounaises est la **création directe d'emplois formels** autour de la chaîne du tri et de la valorisation :

1. **Agents Trieurs aux points de collecte *(nouvelle filière directe)* :** Recrutés et encadrés par HYSACAM (ou en co-portage avec les communes), équipés d'EPI et rémunérés par un **salaire fixe + prime au kilogramme trié** traçable dans l'application.
2. **Agents de Traitement & Recyclage *(emplois industriels locaux)* :** Recrutés par HYSACAM dans le cadre de sa propre unité de valorisation (modèle *Camtel*) et par les PME de recyclage partenaires (lavage, broyage, compactage, granulation).
3. **Collecteurs, Chauffeurs & Superviseurs de Zone :** Travail terrain facilité (tournées optimisées, moins de manutention anarchique, outils numériques de suivi).
4. **Emplois Numériques & Support *(écosystème local)* :** Techniciens plateforme, analystes données/MRV, animateurs « Villes Propres » et commerciaux B2B.

| Palier de déploiement avec HYSACAM | Agents trieurs (points de collecte) | Agents de valorisation / recyclage | Acteurs indirects & collecteurs connectés | Total emplois impactés |
| :--- | :---: | :---: | :---: | :---: |
| **Pilote 1A — 1 arrondissement Yaoundé** *(10 points)* | 20 – 30 | 10 – 20 | 150 – 200 | **180 – 250** |
| **Palier 1B — Yaoundé complet** *(7 arrondissements)* | 140 – 210 | 60 – 100 | 800 – 1 200 | **1 000 – 1 500+** |
| **Palier 1B — Yaoundé + Douala** | 350 – 500 | 150 – 250 | 2 000 – 3 000 | **2 500 – 3 750+** |

### 4.2. Comparatif Financier : Coût d'Entretien Classique vs. Profitabilité avec Éco-Responsable

Aujourd'hui, une entreprise de gestion des déchets comme **HYSACAM** supporte chaque mois de lourdes dépenses récurrentes d'**entretien et d'exploitation** (carburant diesel des bennes, maintenance mécanique, tournées fixes non optimisées, frais de mise en décharge à Nkolfoulou) **sans aucune recette directe issue de la revente des matières** : c'est un **centre de coût pur**.

Avec **Éco-Responsable**, l'investissement initial (`24,2 M FCFA` clé en main, ou `~17 M FCFA` en option légère) transforme cette équation grâce à **deux leviers financiers cumulés** :

| Poste financier (Opérateur de collecte) | Modèle classique actuel (Linéaire) | Avec Éco-Responsable (Circulaire — Modèle « Camtel ») | Gain net pour l'opérateur |
| :--- | :--- | :--- | :--- |
| **Carburant & Entretien flotte** | 100 % de dépenses fixes sur tournées aveugles | **-25 % de km à volume égal** grâce aux signalements qualifiés & optimisation de tournées | **Économie OPEX directe** chaque mois |
| **Enfouissement / Décharge (ex. Nkolfoulou)** | > 80 % des tonnages enfouis (coût pur + saturation) | Réduction progressive des volumes grâce au **tri avant passage du camion** | Baisse des rotations décharge & coûts d'enfouissement |
| **Recettes de vente de matières recyclées** | **0 FCFA** (les matières de valeur sont enfouies ou captées hors circuit) | Vente de lots propres aux recycleurs **ET** valorisation directe (PET/PEHD : ~`150–450 FCFA/kg`, Aluminium : ~`400–800 FCFA/kg`, Ferraille : ~`100–200 FCFA/kg`, Carton : ~`50–100 FCFA/kg` — *ordres de grandeur indicatifs marché local*) | **Nouveau centre de profit** qui aide à financer l'entretien et les salaires des trieurs |
| **Exemple de potentiel de revenus (projection prudente)** | 0 FCFA / an | **Pilote 1 arrondissement (50 t/an)** : `~10 à 18 M FCFA/an` de valeur matière mobilisée.<br>**Échelle Yaoundé (500–1 000 t/an triées)** : `~100 à 250 M FCFA/an` de chiffre d'affaires circulaire potentiel | **Retour sur investissement (ROI)** atteignable en **12 à 24 mois** dès le passage à l'échelle urbaine |

### 4.3. Entreprises & Institutions Pouvant Valider le Marché et le Modèle au Cameroun
*Note de transparence : les organisations ci-dessous sont citées en tant qu'**acheteurs industriels, acteurs du recyclage ou partenaires institutionnels de référence présents au Cameroun** susceptibles de valider la demande, la qualité des matières et le pilote (aucun contrat commercial signé n'est revendiqué à ce stade).*

- **Filière Plastique & Boissons (PET / PEHD) :** **NAMé Recycling** (acteur pionnier du recyclage plastique au Cameroun), **SABC (Les Brasseries du Cameroun)**, **Source du Pays**, **UCB (Union Camerounaise de Brasseries)**, **Plasticam** et unités locales de plasturgie/granulation.
- **Filière Métaux & Ferraille (Aluminium / Acier) :** **ALUCAM / SOCATRAL** (filière aluminium), **PROMETAL** et **METAFRIQUE** (sidérurgie et valorisation de la ferraille à Douala).
- **Filière Carton & Emballages :** unités locales de cartonnerie et de recyclage papier/emballage à Douala et Yaoundé.
- **Filière BTP & Co-processing (Module secondaire / Reverse Logistics) :** **Eiffage** (via le concours EcoSkills Challenge 2027), **Razel Cameroun**, **Sogea-Satom**, **Cimencam** et **Dangote Cement Cameroon**.
- **Validation Institutionnelle & Co-financement Vert :** **HYSACAM**, **CUY** (Communauté Urbaine de Yaoundé), **CUD** (Douala), **MINEPDED**, **FEICOM**, **AFD**, **GIZ**, **PNUD** et **Banque Mondiale**.

### 4.4. Comment Chaque Autre Acteur Gagne de l'Argent
- **Agents Trieurs & Valorisation :** Revenu mensuel formel stable + prime de performance au volume trié (sortie du secteur informel).
- **Citoyens & Commerces :** Éco-crédits locaux + revente directe B2C de matières triées via **MTN MoMo / Orange Money**.
- **PME de Recyclage & Industriels :** Approvisionnement fiable en matières propres locales moins chères que les matières vierges importées.
- **Municipalités (CUY / CUD / Communes) :** Baisse des dépenses d'urgence (curage des caniveaux bouchés par les plastiques), allongement de la durée de vie des décharges et accès facilité aux financements verts internationaux grâce aux indicateurs MRV vérifiés.

---

## 5. Limites Assumées, Risques Identifiés & Mesures d'Atténuation

Dans une démarche transparente et rigoureuse vis-à-vis de la Direction Générale de HYSACAM, les limites actuelles du système et leurs réponses opérationnelles sont clairement identifiées :

| Limite / Risque identifié | Impact potentiel | Mesure d'atténuation intégrée dans le projet |
| :--- | :--- | :--- |
| **1. Habitude du tri non ancrée chez les ménages** | Déchets déposés en vrac au démarrage | **Tri assisté par les agents trieurs aux points de collecte** avant le passage des camions, couplé aux campagnes progressives « Quartier Propre » et éco-crédits. |
| **2. Connectivité Internet inégale (41,9 %) & téléphones basiques** | Exclusion d'une partie des citoyens | Application mobile **légère et sobre en data (< 15 Mo, Android 7+, 2 Go RAM, connexion requise pour les alertes temps réel avec synchronisation en cas de micro-coupure)** + passerelle **USSD/SMS** fonctionnant sans smartphone ni forfait Internet. |
| **3. Qualité & pureté variables des lots triés** | Décote à la revente sur la marketplace | Formation pratique des trieurs, pesée + photos obligatoires à chaque lot, système de notation acheteur et **paiement sécurisé (Escrow)** libéré à la validation physique. |
| **4. Coût de démarrage des équipements & salaires trieurs** | Pression de trésorerie initiale (M1–M4) | Démarrage maîtrisé sur **1 seul arrondissement pilote (10 points)**, co-financement bailleurs/concours (AFD, GIZ, FEICOM, EcoSkills) et montée progressive de l'autofinancement par la vente des matières. |
| **5. Conformité juridique & souveraineté des données** | Sensibilité des données d'exploitation flotte | Les données de tournées restent **propriété exclusive de HYSACAM** ; conception *Privacy-by-Design* conforme à la **Loi camerounaise n° 2024/017**. |
| **6. État actuel du projet (stade prototype / pilote)** | Aucun chiffre terrain acquis avant M0 | Tous les objectifs (-30 % dépôts, -25 % km, 50 t/an) sont présentés comme **cibles mesurables sur 12 mois** avec protocole **MRV** auditable dès le jour 1. |

---

## 6. Vision pour le Futur, Évolution du Projet & Roadmap Complète (2026 – 2031+)

### 6.1. Vision Technologique & Stratégique pour le Futur
Au-delà du socle pilote, Éco-Responsable est conçu pour évoluer vers une **infrastructure urbaine circulaire intelligente de nouvelle génération** :
1. **Intelligence Artificielle & Optimisation Prédictive (Horizon 2028+) :** Prédiction des pics de remplissage des points de collecte (saisons des pluies, marchés, fêtes) et calcul automatique des itinéraires optimaux des bennes.
2. **Capteurs IoT basse consommation (Optionnel) :** Déploiement progressif de capteurs de niveau de remplissage sur les bacs stratégiques des zones à très forte densité (Yaoundé, Douala).
3. **Monétisation des Crédits Carbone & Financements Climat :** Grâce à la traçabilité MRV auditable (tonnes détournées + carburant économisé), ouverture à la certification carbone pour générer des **revenus climatiques additionnels** au profit de HYSACAM et des communes.
4. **Synergie Internationale (EcoSkills Challenge 2027 — Eiffage) :** La soumission de la version complète au concours international d'Eiffage positionne le pilote camerounais comme **vitrine de référence** pour l'extension en Afrique et l'interopérabilité avec les standards internationaux (BTP / Reverse Logistics / ESG).

### 6.2. Roadmap Complète d'Évolution (2026 – 2031+)
Le partenariat avec HYSACAM constitue le **socle de preuve terrain (Phase 1)** d'une trajectoire ambitieuse et maîtrisée :

| Phase | Période | Périmètre & Jalons d'évolution |
| :--- | :--- | :--- |
| **Phase 0 — Concours International & MVP** | **Déc. 2026 – Juin 2027** | Soumission de la version complète au **Tech Challenge EcoSkills 2027 (Eiffage / Agorize — ID `68322`)**, livraison du prototype démo MVP (janv. 2027), signature du protocole pilote (MoU) avec HYSACAM & la commune pilote (avril–juin 2027). |
| **Phase 1A — Pilote Yaoundé (1 Arrondissement)** | **Juil. 2027 – Juin 2028** | Déploiement opérationnel sur 10 points de collecte, formation des 20–30 agents trieurs, mise en service USSD/SMS + Marketplace + suivi MRV (cibles : -30 % dépôts sauvages, -25 % km, 50 t valorisées). |
| **Phase 1B — Déploiement National Cameroun** | **Juil. 2028 – Déc. 2028** | Extension aux **7 arrondissements de Yaoundé**, déploiement à **Douala** (2 500–3 000 t/j + activation module BTP) puis dans les **villes secondaires** desservies par HYSACAM (Bafoussam, Garoua, Kribi, Limbé, Maroua). |
| **Phase 2 — Expansion Africaine** | **2029 – 2030** | Duplication en zone **CEMAC** (Libreville, Brazzaville, N'Djamena) puis Afrique de l'Ouest et de l'Est (Abidjan, Dakar, Kigali, Cotonou) en s'appuyant sur la référence réussie HYSACAM. |
| **Phase 3 — Déploiement International** | **2030 – 2031+** | Ouverture Asie du Sud-Est (Vietnam) et Europe (SaaS marque blanche avec module **Reverse Logistics BTP & ESG** en synergie avec l'écosystème Eiffage). |

---

## 7. Prochaine Étape Proposée à HYSACAM

Nous proposons une **rencontre de présentation technique (45 minutes)** incluant une démonstration interactive du prototype **Éco-Responsable** afin de :
1. Choisir conjointement l'**arrondissement pilote de Yaoundé** et les 5 à 10 points de collecte de référence.
2. Arrêter la répartition des apports (co-financement / mise à disposition terrain) et signer un **Protocole d'Accord Pilote (MoU)** non contraignant pour le lancement au second semestre 2027.
