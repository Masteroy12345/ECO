# Cahier des Charges Complet & Proposition de Partenariat — Adressé à HYSACAM

**Destinataire :** Direction Générale & Direction des Opérations — **HYSACAM (Hygiène et Salubrité du Cameroun)**  
**Porteur du projet :** Tout le collectif technologique **Kernel Forge** *(Université de Yaoundé I, Cameroun)* & notre collaborateur vietnamien **Ngô Xuan Nam** *(Supply Chain & Sustainability, Ho Chi Minh City University of Technology, Vietnam)*  
**Direction Technique & Coordination :** Nghomsi Feukouo Ravel *(Chef d'équipe & Lead Dev — Kernel Forge)*  
**Territoire pilote :** Yaoundé (1 arrondissement pilote, 12 mois) → Extension Yaoundé, Douala & Réseau National HYSACAM  
**Référence Concours International :** Une version complète et internationale du projet **Éco-Responsable** est actuellement en cours de soumission au concours international **EcoSkills Challenge 2027 (Groupe Eiffage / Agorize — Catégorie Économie circulaire, ID `68322`)**, offrant au pilote HYSACAM une visibilité internationale, un mentorat industriel de haut niveau et un levier d'accès à des co-financements verts.

---

## 1. Constat Chiffré Sourcé & Opportunité Stratégique pour HYSACAM

Les données économiques et environnementales publiques confirment l'urgence d'adjoindre au modèle actuel de délégation de service public un **moteur numérique et circulaire autonome** :

| Indicateur Clé (Cameroun / HYSACAM) | Donnée Réelle Vérifiée | Source |
| :--- | :--- | :--- |
| **Production de déchets à Douala** | **~2 700 tonnes / jour** (dont ~1 800 t/j collectées par HYSACAM) | *Cameroun-Eco / Proparco* |
| **Collecte nationale HYSACAM** | **4 000 à 5 000 tonnes / jour** sur l'ensemble du réseau Cameroun | *Proparco / Cameroun24* |
| **Budget annuel nécessaire (Yaoundé seule)** | **~15 milliards de FCFA / an** *(contrats pluriannuels de l'ordre de 45,7 Mds FCFA sur 5 ans)* | *Déclarations DG HYSACAM / EcoMatin* |
| **Arriérés publics récurrents (trésorerie)** | **7,7 à 13 milliards de FCFA** d'arriérés cumulés pesant sur l'entretien de la flotte | *EcoMatin* |
| **Part de la gestion des déchets dans les budgets municipaux** | **20 % à 50 %** des budgets municipaux en Afrique subsaharienne | *Banque Mondiale (What a Waste 2.0)* |
| **Taux officiel de recyclage formel** | **< 4 % à 5 %** (> 80 % finissent en décharge / saturation de **Nkolfoulou**) | *ONU-Habitat / Banque Mondiale* |
| **Accès mobile & Internet Cameroun (2024–2025)** | **87,5 %** pénétration mobile · **41,9 %** Internet (12,4 M internautes) · **> 90 %** couverture 3G | *DataReportal Cameroun 2025* |

> **Mise en perspective financière immédiate :** L'investissement complet du **prototype pilote An 1 à Yaoundé** (`4 800 000 FCFA` clé en main — sous la barre des 5 millions FCFA) représente **seulement 0,032 % du budget annuel nécessaire pour Yaoundé (`15 milliards FCFA`)**. En créant des **recettes privées directes issues du recyclage**, il réduit la vulnérabilité de HYSACAM face aux retards de paiement publics (`7,7 à 13 Mds FCFA` d'arriérés) et finance durablement l'entretien de la flotte ainsi que de nouveaux emplois.

---

## 2. Ce Que le Système Complet Fait (Périmètre Fonctionnel & Technique)

**Éco-Responsable** renforce et rentabilise les opérations de HYSACAM **sans jamais s'y substituer**, tout en laissant à HYSACAM la **souveraineté exclusive de ses données d'exploitation** :

### 2.1. Les 5 Modules Intégrés
1. **App Mobile Citoyen (Android/iOS, < 15 Mo, optimisée 3G/4G) :** Signalement géo-localisé avec photo compressée, consultation des jours/heures de passage des bennes, carte des points de dépôt et cumul d'éco-crédits.
2. **Passerelle USSD (`*XXX#`) & SMS (Sans Internet) :** Accès universel sur téléphones basiques pour signaler un bac plein ou un dépôt sauvage.
3. **App Mobile Agent Trieur & Agent de Collecte :** Pointage au point de collecte, saisie des poids triés par matière (PET, PEHD, métal, carton, verre) **avant le passage du camion**, bordereaux numériques et suivi de tournée.
4. **Back-Office Web HYSACAM & Tableau de Bord Municipal :** Carte thermique temps réel des points noirs, qualification des signalements, optimisation des tournées (-25 % km), suivi flotte/équipes et indicateurs MRV (« Villes Propres »).
5. **Marketplace Circulaire B2B/B2C & Double Valorisation (Modèle « Camtel ») :** Revente traçable des lots aux recycleurs tiers **ET** possibilité pour HYSACAM d'exploiter sa propre unité de valorisation/revente (paiements **MTN MoMo, Orange Money, virement & facturation B2B**), complétée par un module secondaire **Réemploi Chantiers BTP**.

### 2.2. Exigences Techniques & Transparence Connectivité
- **Légère, Sobre & Synchronisée :** < 15 Mo installés, < 2 Mo/session, Android 7.0+ (2 Go RAM min), réponse < 2 s en 3G. Une **connexion Internet est requise pour l'envoi temps réel des alertes**, avec mécanisme de **synchronisation résiliente** en cas de micro-coupure et canal **USSD/SMS** pour les téléphones sans Internet.
- **Cartographie & Navigation GPS Gratuite (CoMaps — Apache 2.0) :** Les applications mobiles intègrent **CoMaps** (`https://www.comaps.app/`, fork communautaire open source d'Organic Maps, axé confidentialité) via **Deep Links / API URL** ou réutilisation de briques Apache 2.0, offrant aux chauffeurs HYSACAM et aux citoyens une **cartographie et un guidage GPS 100 % hors ligne à 0 FCFA de coût de licence** (sans dépendance à Google Maps API).
- **Bilingue & Conforme :** Français / Anglais natif · FCFA (XAF) · Conformité stricte à la **Loi camerounaise n° 2024/017**.

---

## 3. Benchmark : Solutions Existantes & Ce Que Notre Solution Apporte de Mieux

| Solution existante (Marché) | Modèle actuel | Limites par rapport au besoin camerounais | Ce qu'ÉCO-RESPONSABLE apporte de mieux |
| :--- | :--- | :--- | :--- |
| **NAMé Recycling** *(Cameroun)* | Collecte et recyclage industriel ciblé plastique (PET/PEHD) | Ne gère pas le signalement citoyen de masse, ni les tournées municipales multi-flux de HYSACAM | **Partenaire complémentaire idéal** : nous alimentons NAMé en volumes triés traçables tout en digitalisant la collecte globale de HYSACAM |
| **Wecyclers** *(Nigeria)* / **Coliba** *(Côte d'Ivoire)* | Collecte incitative ciblée ménages (plastique) par vélos/tricycles | Déconnecté de l'opérateur historique municipal ; pas de back-office flotte lourde ni de module BTP | **S'intègre directement au géant de la collecte (HYSACAM)** + tri structuré aux points de collecte + marketplace B2B multi-matières |
| **Mr. Green Africa** *(Kenya)* | Achat de plastiques aux collecteurs informels + transformation | Focalisé quasi exclusivement sur le plastique ; dépendance forte aux points de rachat dédiés | **Couvre tous les flux** (plastique, métal, carton, verre, surplus BTP) et outille toute la chaîne : citoyen → trieur → camion → acheteur |
| **FixMyStreet / DansMaRue** *(Europe)* | Signalement citoyen de propreté urbaine | Aucune monétisation, aucun recyclage, smartphone + 4G requis (coût pur pour la ville) | **Transforme le signalement en revenus circulaires** + passerelle **USSD/SMS** pour les zones peu connectées |
| **Backacia / Excess Materials** *(Europe)* | Marketplace B2B de réemploi de matériaux BTP | Uniquement B2B chantiers en marchés matures ; ne traite pas les déchets ménagers quotidiens | **Architecture modulaire 2-en-1** : cœur déchets ménagers quotidiens + module secondaire BTP/Reverse Logistics (synergie Eiffage) |

---

## 4. Budget Détaillé, Comparatif de Rentabilité & Besoins du Collectif

### 4.1. Liste Complète et Détaillée des Dépenses — Prototype Pilote An 1 (Yaoundé, 1 Arrondissement, 5 Points — ≤ 5 M FCFA)

*Calibré pour un démarrage pragmatique et à risque minimal sur **1 seul arrondissement de Yaoundé** (faible charge utilisateurs au lancement), le budget global An 1 est maintenu à **`4 800 000 FCFA` (`7 320 €`)** :*

#### Poste A — Création du Prototype Logiciel & Forfait Ingénierie Équipe (Bloc Unique)
| Rubrique | Prestations incluses (forfait global collectif Kernel Forge) | FCFA (XAF) | EUR (€) |
| :--- | :--- | :---: | :---: |
| **A. Conception, Développement & Ingénierie Équipe** | Forfait global unique couvrant l'architecture full-stack, le Backend/API/BDD, le Back-office Web HYSACAM & Marketplace, l'Application Mobile légère (< 15 Mo), les intégrations SMS/USSD & MTN MoMo / Orange Money, les tests QA et la conformité Loi n° 2024/017 | **2 300 000** | **3 505 €** |

#### Poste B — Matériel Pilote Essentiel (5 Points de Collecte à Yaoundé)
| Rubrique | Quantité & Spécifications | FCFA (XAF) | EUR (€) |
| :--- | :--- | :---: | :---: |
| **B1. Smartphones Android Agents** | 5 terminaux Android 3G/4G pour les 5 points pilotes (GPS intégré + saisie lots) | 325 000 | 495 € |
| **B2. Balances portables digitales** | 5 balances électroniques (100–150 kg) pour la pesée MRV des matières triées | 175 000 | 265 € |
| **B3. Équipements de Protection Individuelle (EPI)** | 10 kits complets agents trieurs (gants anti-coupure, bottes, gilets haute visibilité, masques) | 200 000 | 305 € |
| **B4. Bacs / Sacs de pré-tri & signalétique** | 10 bacs/sacs renforcés de pré-tri + panneaux bilingues FR/EN sur les 5 points pilotes | 450 000 | 690 € |
| **Sous-total Poste B (Matériel & Terrain)** | *(Bennes HYSACAM existantes utilisées sans boîtier GPS supplémentaire au démarrage)* | **1 150 000** | **1 755 €** |

#### Poste C — Cloud, Télécoms, Formation & Support (An 1 — Faible Charge Démarrage)
| Rubrique | Détail sur 12 mois | FCFA (XAF) | EUR (€) |
| :--- | :--- | :---: | :---: |
| **C1. Hébergement Cloud léger, Domaine & SSL** | Serveur VPS / Render / Supabase adapté au trafic initial + sauvegardes (12 mois) | 200 000 | 305 € |
| **C2. Crédits SMS/USSD & Forfaits Data Agents** | Crédits passerelle SMS/USSD citoyens + data mobile des 5 terminaux agents (12 mois) | 300 000 | 460 € |
| **C3. Formation équipes & Sensibilisation quartier** | Ateliers superviseurs HYSACAM / agents trieurs + flyers de proximité | 250 000 | 380 € |
| **C4. Maintenance corrective & suivi MRV (An 1)** | Support technique et reporting mensuel des indicateurs pilotes (12 mois) | 200 000 | 305 € |
| **Sous-total Poste C (Exploitation & Support An 1)** | | **950 000** | **1 450 €** |

#### Récapitulatif Général du Budget Prototype Pilote An 1 (Yaoundé)
| Synthèse Budgétaire (An 1) | FCFA (XAF) | EUR (€) | Part |
| :--- | :---: | :---: | :---: |
| **Poste A — Forfait Création du Prototype & Ingénierie Équipe (bloc unique)** | 2 300 000 | 3 505 € | 47,9 % |
| **Poste B — Matériel Pilote Essentiel (5 points Yaoundé)** | 1 150 000 | 1 755 € | 24,0 % |
| **Poste C — Cloud, SMS/USSD, Formation & Maintenance An 1** | 950 000 | 1 450 € | 19,8 % |
| **Poste D — Provision imprévus (~8,3 %)** | 400 000 | 610 € | 8,3 % |
| **TOTAL PROTOTYPE PILOTE AN 1 (YAOUNDÉ)** | **4 800 000** | **7 320 €** | **100 %** |

*(Montée en charge An 2 — extension aux 7 arrondissements de Yaoundé + Douala, serveurs haute charge & 50+ points : budget estimé `15 à 25 M FCFA`, co-financé par les recettes du recyclage An 1 + bailleurs ; coût récurrent SaaS/Cloud seul dès An 2 : `2 à 4 M FCFA/an`.)*

### 4.2. Comparatif Financier Sourcé sur 1 An : Dépense Générale vs. Prise en Charge de l'App vs. Bénéfices de l'Entreprise

Pour apprécier concrètement ce que **HYSACAM** gagne sur **1 an**, voici la comparaison directe entre la **dépense générale annuelle de l'entreprise**, le **coût de prise en charge du prototype An 1** et les **économies + revenus générés** :

| Indicateur sur 1 An (Base Yaoundé — FCFA & EUR) | Montant estimé | Part de la dépense générale annuelle |
| :--- | :---: | :---: |
| **1. Dépense générale annuelle de l'entreprise (Yaoundé seule)** *(source : DG HYSACAM / EcoMatin)* | **~15 000 000 000 FCFA** *(~22,9 M €)* | **100 %** *(référence)* |
| **2. Coût de prise en charge complète du prototype An 1 (Yaoundé)** | **4 800 000 FCFA** *(7 320 €)* | **0,032 %** *(moins de 0,4 millième !)* |
| **3. Coût récurrent SaaS / Cloud / USSD dès l'An 2** | **~2 000 000 – 4 000 000 FCFA / an** | **~0,02 %** *(négligeable)* |
| **4. Économies carburant & entretien générées (-25 % km)** | **15 – 25 M FCFA** *(pilote 1 arr.)* → **450 – 750 M FCFA/an** *(échelle Yaoundé)* | **+3 % à +5 %** d'économies globales |
| **5. Nouveaux revenus directs issus du recyclage (Modèle « Camtel »)** | **10 – 18 M FCFA** *(An 1, 50 t)* → **120 – 200 M FCFA/an** *(An 2, 600 t)* → **500 – 800 M** *(An 3)* | **Nouveau centre de profit privé** |
| **6. BÉNÉFICE TOTAL ENTREPRISE (Économies + Recettes Recyclage)** | **An 1 (1 arr.) : 25 – 43 M FCFA** *(amorti en 3 à 6 mois !)* · **An 2 (Yaoundé) : > 570 M FCFA/an** | **ROI en 3 à 6 mois** |

> **Conclusion financière directe pour la Direction Générale :** La prise en charge complète du prototype An 1 ne représente que **`4,8 millions FCFA` (`0,032 %` de la dépense générale annuelle de Yaoundé)**, tandis que les **économies carburant/entretien + recettes du recyclage** génèrent déjà **25 à 43 millions FCFA dès l'An 1 sur un seul arrondissement** — soit un **retour sur investissement en 3 à 6 mois** à risque financier quasi nul.

*Ordres de grandeur indicatifs des prix de revente locaux (Cameroun) : plastique PET/PEHD `150–450 FCFA/kg`, aluminium `400–800 FCFA/kg`, ferraille `100–200 FCFA/kg`, carton `50–100 FCFA/kg`.*

### 4.3. Ce Dont Notre Collectif (Kernel Forge / Éco-Responsable) a Concrètement Besoin pour Réussir
Pour livrer et exploiter ce pilote dans les meilleures conditions, notre collectif sollicite auprès de HYSACAM et des partenaires associés **6 appuis précis** :
1. **Un Protocole d'Accord Pilote (MoU) & une Lettre de Soutien officielle** de HYSACAM (crédibilisant le déploiement auprès des mairies, des bailleurs AFD/GIZ/FEICOM et du jury EcoSkills Challenge 2027).
2. **La désignation d'un arrondissement pilote à Yaoundé** (5 à 10 points de collecte accessibles) et d'**un référent opérationnel HYSACAM** pour co-valider les tournées et la baseline M0.
3. **Le financement ou co-financement du prototype pilote An 1** (`4 800 000 FCFA` / `7 320 €` en montage partagé HYSACAM / CUY / FEICOM / bailleurs / prix concours) couvrant le forfait d'ingénierie du collectif, le matériel essentiel sur 5 points et l'exploitation An 1.
4. **La mise à disposition ou le co-recrutement des 20 à 30 agents trieurs pilotes** aux points de collecte sélectionnés.
5. **Un appui à l'ouverture des accès techniques partenaires** (agrément USSD/SMS auprès de MTN, Orange ou Camtel + comptes marchands MTN MoMo / Orange Money).
6. **Une mise en relation facilitée avec les industriels et communes partenaires** afin d'accélérer l'adhésion de tout l'écosystème local.

---

## 5. Entreprises Qui, Avec l'Appui de HYSACAM, Pourraient Adhérer au Projet

La caution opérationnelle de **HYSACAM** (leader historique collectant 4 000 à 5 000 t/j) crée un effet d'entraînement immédiat auprès des grandes entreprises camerounaises soumises à des objectifs RSE / REP (Responsabilité Élargie du Producteur) ou acheteuses de matières premières :

| Secteur | Entreprises cibles pouvant adhérer avec l'appui de HYSACAM | Rôle & Intérêt d'adhésion au projet |
| :--- | :--- | :--- |
| **Boissons & Agroalimentaire (Gros producteurs PET/Alu)** | **SABC (Les Brasseries du Cameroun)**, **Source du Pays**, **UCB (Union Camerounaise de Brasseries)**, **Guinness Cameroun**, **Nestlé Cameroun** | Co-financement de campagnes « Villes Propres », récupération traçable des bouteilles PET/canettes pour leurs engagements RSE/REP |
| **Recyclage & Plasturgie** | **NAMé Recycling**, **Plasticam**, **Sorepco / unités locales de granulation** | Achat garanti sur la marketplace de lots triés propres et réguliers à moindre coût de tri |
| **Métallurgie & Sidérurgie** | **ALUCAM / SOCATRAL**, **PROMETAL**, **METAFRIQUE** | Approvisionnement local en aluminium et ferraille recyclée (substitution aux importations) |
| **Grande Distribution & Centres Commerciaux** | **Carrefour Cameroun**, **Super U**, **Santa Lucia**, **Mahima**, **Dovv** | Points de collecte partenaires, valorisation de leurs gros volumes de cartons/plastiques et récompenses éco-crédits clients |
| **Télécoms & Mobile Money** | **MTN Cameroon**, **Orange Cameroun**, **Camtel** | Passerelles **USSD/SMS**, paiements **MoMo / Orange Money** sur la marketplace et visibilité RSE verte |
| **BTP & Cimenteries (Module secondaire)** | **Eiffage** *(via EcoSkills 2027)*, **Razel Cameroun**, **Sogea-Satom**, **Cimencam**, **Dangote Cement Cameroon** | Réemploi de surplus chantiers (Reverse Logistics), co-processing énergétique et reporting carbone |
| **Institutions & Bailleurs Verts** | **CUY**, **CUD**, **MINEPDED**, **FEICOM**, **AFD**, **GIZ**, **PNUD**, **Banque Mondiale** | Co-financement des équipements pilotes et validation des indicateurs MRV |

*(Note de transparence : ces organisations sont identifiées comme partenaires et acheteurs potentiels stratégiques au Cameroun ; aucun partenariat contractuel n'est revendiqué avant signature.)*

---

## 6. Apport sur l'Emploi, Limites Assumées & Vision sur 3 Ans (2027 – 2030)

### 6.1. Création d'Emplois Directs et Indirects
| Palier de déploiement | Agents trieurs (points de collecte) | Agents de valorisation / recyclage | Collecteurs & acteurs indirects formalisés | Total emplois impactés |
| :--- | :---: | :---: | :---: | :---: |
| **An 1 — Pilote 1 arrondissement Yaoundé** | 20 – 30 | 10 – 20 | 150 – 200 | **180 – 250** |
| **An 2 — Yaoundé complet (7 arrond.)** | 140 – 210 | 60 – 100 | 800 – 1 200 | **1 000 – 1 500+** |
| **An 3 — Yaoundé + Douala + Villes sec.** | 350 – 500 | 150 – 250 | 2 000 – 3 000 | **2 500 – 3 750+** |

### 6.2. Limites Assumées & Mesures d'Atténuation
- **Tri domestique non acquis :** compensé dès J1 par les **agents trieurs aux points de collecte** avant le passage des bennes.
- **Connectivité inégale (41,9 % Internet) :** app légère (< 15 Mo, 3G) avec synchronisation résiliente (connexion requise pour alertes temps réel) + **passerelle USSD/SMS** sans data.
- **Qualité des lots & trésorerie initiale :** pesée + photos obligatoires, paiement **Escrow** libéré à validation, et démarrage maîtrisé sur 1 seul arrondissement co-financé.
- **Souveraineté & confidentialité :** données de flotte propriété exclusive de HYSACAM ; conformité stricte **Loi n° 2024/017**.

### 6.3. Vision Stratégique sur 3 Ans (2027 – 2030) & Ouverture Afrique / Monde
| Horizon | Période | Objectifs Opérationnels & Financiers Clés |
| :--- | :--- | :--- |
| **AN 1 — Preuve Terrain & Fondation** | **2027 – 2028** | Soumission **EcoSkills Challenge 2027 (Eiffage)** → Lancement pilote **1 arrondissement Yaoundé** (HYSACAM + CUY) : 10 points triés, **50 t valorisées**, -30 % dépôts sauvages, -25 % km, 30–60 emplois directs, `10–18 M FCFA` de flux matières. |
| **AN 2 — Passage à l'Échelle Cameroun** | **2028 – 2029** | Généralisation aux **7 arrondissements de Yaoundé** (allègement Nkolfoulou) + ouverture **Douala** (activation module BTP & grands comptes boissons/distribution) : **600 à 1 000 t valorisées**, 1 000+ emplois impactés, `120–200 M FCFA` de flux circulaires, intégration IA prédictive de tournées. |
| **AN 3 — Leadership National & Duplication Afrique / Monde** | **2029 – 2030** | Couverture **Yaoundé + Douala + 4 villes secondaires** (**2 500+ t valorisées**, 2 500–3 750 emplois, `500–800 M FCFA` de valeur circulaire + monétisation **crédits carbone MRV**), duplication **CEMAC / Afrique** (Libreville, Abidjan, Dakar, Kigali) et ouverture **Internationale** (Vietnam & Europe/Eiffage en SaaS marque blanche). |

---

## 7. Prochaine Étape Proposée à HYSACAM

Nous sollicitons une **rencontre de présentation de 45 minutes** avec démonstration interactive du prototype **Éco-Responsable** pour sélectionner l'arrondissement pilote de Yaoundé, arrêter le schéma de co-financement et signer le **Protocole d'Accord Pilote (MoU)**.
