# Cahier des Charges Complet & Proposition de Partenariat — Adressé à HYSACAM

**Destinataire :** Direction Générale & Direction des Opérations — **HYSACAM (Hygiène et Salubrité du Cameroun)**  
**Porteur du projet :** Collectif technologique **Kernel Forge** / Équipe Internationale **Éco-Responsable** *(Université de Yaoundé I, Cameroun · Ho Chi Minh City University of Technology, Vietnam)*  
**Direction Technique & Coordination :** Nghomsi Feukouo Ravel *(Chef d'équipe & Lead Dev)*  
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

> **Mise en perspective financière immédiate :** L'investissement complet du pilote **Éco-Responsable** (`24,2 millions de FCFA` clé en main) représente **seulement 0,16 % du budget annuel nécessaire pour Yaoundé (`15 milliards FCFA`)**. En créant des **recettes privées directes issues du recyclage**, il réduit la vulnérabilité de HYSACAM face aux retards de paiement publics (`7,7 à 13 Mds FCFA` d'arriérés) et finance durablement l'entretien de la flotte ainsi que de nouveaux emplois.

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

### 4.1. Liste Complète des Dépenses du Pilote (12 Mois — 1 Arrondissement Yaoundé, 10 Points)
| Poste budgétaire | Détail des éléments couverts | FCFA (XAF) | EUR (€) | Part |
| :--- | :--- | :---: | :---: | :---: |
| **Poste A — Création du système & Travail équipe** | Lead Dev & Architecture (`2,5 M`), Backend/API/BDD (`2,5 M`), Frontend/UI/UX (`2,0 M`), App Mobile (`2,2 M`), Intégrations USSD/MoMo/OM (`1,5 M`), QA/Sécurité/Loi 2024/017 (`0,8 M`) | **11 500 000** | **17 530 €** | 47,5 % |
| **Poste B — Matériel informatique & Terrain** | 15 smartphones durcis agents (`1,5 M`), 10 balances digitales (`0,5 M`), 30 bacs de pré-tri + panneaux FR/EN (`1,8 M`), 30 kits EPI complets (`0,75 M`), 5 kits GPS cabines (`0,45 M`) | **5 000 000** | **7 620 €** | 20,7 % |
| **Poste C — Cloud, Télécoms, Formation & Support An 1** | Hébergement cloud & SSL (`1,0 M`), crédits USSD/SMS & data agents (`1,2 M`), formation équipes HYSACAM/trieurs (`0,8 M`), campagne « Arrondissement Propre » (`1,2 M`), maintenance SLA An 1 (`1,3 M`) | **5 500 000** | **8 385 €** | 22,7 % |
| **Poste D — Provision imprévus (10 %)** | Marge de sécurité technique et terrain | **2 200 000** | **3 355 €** | 9,1 % |
| **TOTAL PILOTE CLÉ EN MAIN (12 MOIS)** | *Option « Pilote Logiciel Léger » hors bacs/EPI déjà détenus par HYSACAM : ~17 000 000 FCFA (~26 000 €)* | **24 200 000** | **36 890 €** | **100 %** |

### 4.2. Comparatif Financier Sourcé sur 1 An : Dépense Générale vs. Prise en Charge de l'App vs. Bénéfices de l'Entreprise

Pour apprécier concrètement ce que **HYSACAM** gagne sur **1 an**, voici la comparaison directe entre la **dépense générale annuelle de l'entreprise**, le **coût de prise en charge de l'application** et les **économies + revenus générés** :

| Indicateur sur 1 An (Base Yaoundé — FCFA & EUR) | Montant estimé | Part de la dépense générale annuelle |
| :--- | :---: | :---: |
| **1. Dépense générale annuelle de l'entreprise (Yaoundé seule)** *(source : DG HYSACAM / EcoMatin)* | **~15 000 000 000 FCFA** *(~22,9 M €)* | **100 %** *(référence)* |
| **2. Coût de prise en charge complète de l'app + pilote (An 1)** *(option légère : ~17 M FCFA)* | **24 200 000 FCFA** *(36 890 €)* | **0,16 %** *(moins de 2 millièmes !)* |
| **3. Coût récurrent de l'app dès l'An 2 (SaaS, Cloud, USSD, Support)** | **~3 500 000 – 5 000 000 FCFA / an** | **0,03 %** *(négligeable)* |
| **4. Économies carburant & entretien générées (-25 % km)** | **15 – 25 M FCFA** *(pilote 1 arr.)* → **450 – 750 M FCFA/an** *(échelle Yaoundé)* | **+3 % à +5 %** d'économies globales |
| **5. Nouveaux revenus directs issus du recyclage (Modèle « Camtel »)** | **10 – 18 M FCFA** *(An 1, 50 t)* → **120 – 200 M FCFA/an** *(An 2, 600 t)* → **500 – 800 M** *(An 3)* | **Nouveau centre de profit privé** |
| **6. BÉNÉFICE TOTAL ENTREPRISE (Économies + Recettes Recyclage)** | **An 1 (1 arr.) : 25 – 43 M FCFA** *(couvre déjà l'app dès l'An 1 !)* · **An 2 (Yaoundé) : > 570 M FCFA/an** | **ROI dès 12 mois** *(pilote amorti)* |

> **Conclusion financière directe pour la Direction Générale :** La prise en charge complète de l'application ne représente que **0,16 %** de la dépense générale annuelle de Yaoundé (puis **0,03 %** dès l'An 2), tandis que les **économies carburant/entretien + recettes du recyclage** génèrent déjà **25 à 43 millions FCFA dès l'An 1 sur un seul arrondissement** — couvrant intégralement le coût de l'application dès la première année et dégageant ensuite plusieurs centaines de millions de FCFA de marge annuelle à l'échelle de la ville.

*Ordres de grandeur indicatifs des prix de revente locaux (Cameroun) : plastique PET/PEHD `150–450 FCFA/kg`, aluminium `400–800 FCFA/kg`, ferraille `100–200 FCFA/kg`, carton `50–100 FCFA/kg`.*

### 4.3. Ce Dont Notre Collectif (Kernel Forge / Éco-Responsable) a Concrètement Besoin pour Réussir
Pour livrer et exploiter ce pilote dans les meilleures conditions, notre collectif sollicite auprès de HYSACAM et des partenaires associés **6 appuis précis** :
1. **Un Protocole d'Accord Pilote (MoU) & une Lettre de Soutien officielle** de HYSACAM (crédibilisant le déploiement auprès des mairies, des bailleurs AFD/GIZ/FEICOM et du jury EcoSkills Challenge 2027).
2. **La désignation d'un arrondissement pilote à Yaoundé** (5 à 10 points de collecte accessibles) et d'**un référent opérationnel HYSACAM** pour co-valider les tournées et la baseline M0.
3. **Le financement ou co-financement du pilote** (`17 à 24,2 M FCFA` en montage partagé HYSACAM / CUY / FEICOM / bailleurs / prix concours) couvrant le travail d'ingénierie, le matériel terrain et l'exploitation An 1.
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
