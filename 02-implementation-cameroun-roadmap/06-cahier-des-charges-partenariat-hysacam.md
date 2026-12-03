# Cahier des Charges Complet & Proposition de Partenariat — Adressé à HYSACAM

**Destinataire :** Direction Générale & Direction des Opérations — **HYSACAM (Hygiène et Salubrité du Cameroun)**  
**Porteur du projet :** Collectif technologique **Kernel Forge** / Équipe Internationale **Éco-Responsable** *(Université de Yaoundé I, Cameroun · Ho Chi Minh City University of Technology, Vietnam)*  
**Direction Technique & Coordination :** Nghomsi Feukouo Ravel *(Chef d'équipe & Lead Dev)*  
**Territoire pilote :** Yaoundé (1 arrondissement pilote, 12 mois) → Extension Yaoundé, Douala & Réseau National HYSACAM  
**Référence Concours International :** Une version complète et internationale du projet **Éco-Responsable** est actuellement en cours de soumission au concours international **EcoSkills Challenge 2027 (Groupe Eiffage / Agorize — Catégorie Économie circulaire, ID `68322`)**, offrant au pilote HYSACAM une visibilité internationale, un mentorat industriel de haut niveau et un levier d'accès à des co-financements verts.

---

## 1. Objet de la Proposition & Valeur Ajoutée pour HYSACAM

**Éco-Responsable** est une plateforme numérique participative et modulaire (Application Mobile offline-first, Back-office Web de supervision, Passerelle **USSD/SMS** sans Internet et **Marketplace circulaire**) conçue pour **renforcer et rentabiliser les opérations de HYSACAM sans jamais s'y substituer**.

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
- **Module 1 — App Mobile Citoyen (Android/iOS, < 15 Mo, Offline-first) :** Signalement géo-localisé avec photo compressée, consultation des jours/heures de passage des bennes, carte des points de dépôt et cumul d'éco-crédits.
- **Module 2 — Passerelle USSD (`*XXX#`) & SMS :** Accès universel sur téléphones basiques (sans smartphone ni forfait Internet) pour signaler un bac plein ou un dépôt sauvage.
- **Module 3 — App Mobile Agent Trieur & Agent de Collecte :** Pointage au point de collecte, saisie des poids triés par matière (PET, PEHD, métal, carton, verre), génération de bordereaux numériques, mise à jour en temps réel des tournées et remontée d'incidents terrain.
- **Module 4 — Back-Office Web HYSACAM & Tableau de Bord Municipal :** Carte thermique temps réel des points noirs, qualification des signalements, planification et optimisation des tournées, suivi de flotte et des équipes, indicateurs de performance (tonnages triés, km économisés, CO2 évité).
- **Module 5 — Marketplace Circulaire B2B/B2C & Paiements Locaux :** Revente traçable des lots triés/recyclés aux recycleurs et industriels avec paiement sécurisé **MTN Mobile Money, Orange Money, virement bancaire et facturation B2B** (+ module secondaire Réemploi BTP activable sur les grands chantiers de Yaoundé et Douala).

### 2.2. Exigences Techniques Adaptées au Cameroun
- **Offline-first & Sobre :** < 15 Mo installés, < 2 Mo par session, Android 7.0+ (2 Go RAM minimum), temps de réponse < 2 s sur réseau 3G.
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
| **A4. Développement Application Mobile Offline-First** | App Citoyen + App Agent Trieur/Collecteur (Android/iOS, compression photo, mode hors-ligne) | 2 200 000 | 3 355 € |
| **A5. Intégrations Télécoms & Paiements Locaux** | Passerelle USSD/SMS (MTN/Orange/Camtel) + API MTN MoMo & Orange Money + Escrow B2B | 1 500 000 | 2 285 € |
| **A6. Tests QA, Sécurité & Conformité Loi 2024/017** | Tests terrain 3G/hors-ligne, audit sécurité, documentation technique & manuels utilisateurs | 800 000 | 1 220 € |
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

## 4. Comment HYSACAM & Chaque Acteur Gagnent de l'Argent (Retour sur Investissement)

- **HYSACAM :** (1) Réduction des coûts carburant & maintenance grâce à -25 % de km de tournées ; (2) Baisse des coûts de mise en décharge (tonnage détourné de Nkolfoulou) ; (3) **Nouvelles recettes** via la vente de lots pré-triés aux recycleurs **ET** la valorisation/revente directe de matières recyclées (modèle *Camtel*), contribuant à financer durablement les salaires des agents trieurs.
- **Agents Trieurs & Valorisation :** Salaire formel + prime au kg trié → **30 à 60 emplois directs** sur le pilote (jusqu'à **2 500 – 3 750 emplois** sur Yaoundé + Douala).
- **Citoyens & Commerces :** Éco-crédits locaux + revente directe B2C via MTN MoMo / Orange Money.
- **PME de Recyclage & Industriels :** Matières propres locales moins chères que les matières vierges importées.
- **Municipalités (CUY / CUD) :** Baisse des curages d'urgence, allongement de la durée de vie des décharges et accès facilité aux financements verts grâce aux indicateurs MRV vérifiés.

---

## 5. Évolution du Projet & Roadmap Complète (2026 – 2031+)

Le partenariat avec HYSACAM constitue le **socle de preuve terrain (Phase 1)** d'un projet à vocation nationale, panafricaine puis internationale :

| Phase | Période | Périmètre & Jalons d'évolution |
| :--- | :--- | :--- |
| **Phase 0 — Concours International & MVP** | **Déc. 2026 – Juin 2027** | Soumission de la version complète au **Tech Challenge EcoSkills 2027 (Eiffage / Agorize — ID `68322`)**, livraison du prototype démo MVP (janv. 2027), signature du protocole pilote (MoU) avec HYSACAM & la commune pilote (avril–juin 2027). |
| **Phase 1A — Pilote Yaoundé (1 Arrondissement)** | **Juil. 2027 – Juin 2028** | Déploiement opérationnel sur 10 points de collecte, formation des 20–30 agents trieurs, mise en service USSD/SMS + Marketplace + suivi MRV (cibles : -30 % dépôts sauvages, -25 % km, 50 t valorisées). |
| **Phase 1B — Déploiement National Cameroun** | **Juil. 2028 – Déc. 2028** | Extension aux **7 arrondissements de Yaoundé**, déploiement à **Douala** (2 500–3 000 t/j + activation module BTP) puis dans les **villes secondaires** desservies par HYSACAM (Bafoussam, Garoua, Kribi, Limbé, Maroua). |
| **Phase 2 — Expansion Africaine** | **2029 – 2030** | Duplication en zone **CEMAC** (Libreville, Brazzaville, N'Djamena) puis Afrique de l'Ouest et de l'Est (Abidjan, Dakar, Kigali, Cotonou) en s'appuyant sur la référence réussie HYSACAM. |
| **Phase 3 — Déploiement International** | **2030 – 2031+** | Ouverture Asie du Sud-Est (Vietnam) et Europe (SaaS marque blanche avec module **Reverse Logistics BTP & ESG** en synergie avec l'écosystème Eiffage). |

---

## 6. Prochaine Étape Proposée à HYSACAM

Nous proposons une **rencontre de présentation technique (45 minutes)** incluant une démonstration interactive du prototype **Éco-Responsable** afin de :
1. Choisir conjointement l'**arrondissement pilote de Yaoundé** et les 5 à 10 points de collecte de référence.
2. Arrêter la répartition des apports (co-financement / mise à disposition terrain) et signer un **Protocole d'Accord Pilote (MoU)** non contraignant pour le lancement au second semestre 2027.
