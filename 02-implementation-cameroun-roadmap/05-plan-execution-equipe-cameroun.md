# Plan d'Exécution Équipe — Implémentation Cameroun (Pilote Yaoundé → National)

**Porteur opérationnel Cameroun :** Collectif **Kernel Forge** (Université de Yaoundé I) & Équipe internationale Éco-Responsable  
**Objectif :** Assurer la continuité fluide entre le prototype du concours (Février 2027) et le **lancement du pilote réel sur 1 arrondissement de Yaoundé (Juillet 2027)**, avant l'extension à Douala, au Cameroun, puis à l'Afrique et au Monde.

---

## 1. Rôle des 5 Membres dans la Phase d'Implémentation Cameroun

| Membre | Rôle Phase 1 (Implémentation Cameroun) | Livrables clés Phase 1 |
| :--- | :--- | :--- |
| **Nghomsi Feukouo Ravel** *(Cameroun — Chef d'équipe)* | **Lead Dev (Direction Technique), Produit & Partenariats locaux** | Architecture technique globale & revue de code, convention pilote (HYSACAM, Mairie, CUY), levée de financements (FEICOM, AFD, GIZ, concours), pilotage sprints |
| **Meli William** *(Cameroun)* | **Développeur Backend, BDD & Intégrations Télécoms** | API production scalable, PostgreSQL/PostGIS, intégration passerelles **USSD/SMS** (MTN/Orange/Camtel) et paiements **MTN MoMo / Orange Money** |
| **Oumou Tourab Aliyatou Rachid** *(alias `Nadia~` — Cameroun)* | **Développeuse Frontend, Mobile, UI/UX & Graphic Design** | Back-office Web Opérateur/Mairie, interface Marketplace, App mobile légère (< 15 Mo, Flutter/React) et supports visuels « Villes Propres » |
| **Judith Oceanne** *(Cameroun)* | **Produit, QA & Déploiement Terrain** | Tests terrain (3G/4G, alertes temps réel & USSD) dans l'arrondissement pilote, formation des agents trieurs, suivi qualité des pesées et relation usagers |
| **Ngô Xuan Nam** *(Vietnam — Appui Stratégique)* | **Supply Chain, Analytics & Audit MRV** | Suivi mensuel des KPIs MRV (tonnages, km économisés, CO2 évité), optimisation logistique des flux matières, structuration du modèle de duplication Afrique → Asie → Monde |

---

## 2. Plan de Sprints Techniques & Terrain (Mars – Décembre 2027)

### Sprint P1 — Durcissement Technique & Intégrations Cameroun *(Mars – Mai 2027)*
- Transformation du prototype concours en **Version Pilote v1.0** :
  - Optimisation **faible bande passante** (compression photo < 200 Ko, mécanisme de synchronisation résiliente ; connexion requise pour les alertes temps réel).
  - Connexion réelle aux API **MTN Mobile Money / Orange Money** (mode sandbox puis production).
  - Mise en place du code court / passerelle **USSD & SMS**.
  - Audit de conformité à la **loi camerounaise n° 2024/017** (consentement, minimisation, sécurité).

### Sprint P2 — Conventions Partenaires & Préparation Terrain Yaoundé *(Avril – Juin 2027)*
- Présentation officielle du dossier actualisé + démo live à **HYSACAM**, à la **Mairie d'arrondissement pilote** et à la **CUY**.
- Signature d'un protocole d'accord (MoU) pilote de 12 mois sur **1 arrondissement** (5 à 10 points de collecte).
- Cartographie **Baseline M0** : relevé GPS des points noirs actuels, mesure des km de tournées de référence, identification de 3 à 5 PME locales de recyclage acheteuses.
- Recrutement (par l'opérateur partenaire) et formation des premiers **20 à 30 agents trieurs** (utilisation de l'app Agent + sécurité EPI).

### Sprint P3 — Lancement & Exploitation Pilote Yaoundé *(Juillet 2027 – Juin 2028)*
- **M1 – M3 (Démarrage) :** Lancement de la campagne citoyenne *« Arrondissement Propre »*, suivi hebdomadaire des pesées et correction rapide des bugs terrain.
- **M4 – M6 (Montée en charge) :** Activation complète de la **Marketplace B2B** et test pilote du **modèle opérateur-recycleur (type Camtel)** sur les flux plastique PET/PEHD et métaux.
- **M7 – M12 (Consolidation & Audit MRV) :** Rapport d'impact audité (tonnes valorisées, baisse des dépôts sauvages, km/carburant économisés, emplois créés et revenus générés).

---

## 3. Conditions de Succès & Préparation du Passage à l'Échelle

Pour que le pilote camerounais serve de tremplin incontestable vers **Douala, les villes secondaires, l'Afrique puis le Monde**, 4 règles d'exécution sont fixées :
1. **Démarrer petit mais irréprochable :** 1 seul arrondissement maîtrisé vaut mieux qu'une ville entière mal couverte.
2. **Preuve par la donnée (MRV) dès le jour 1 :** Chaque kilo trié est pesé, chaque tournée est mesurée, chaque emploi est tracé.
3. **Rentabilité terrain rapide :** Démontrer dès M6 que la revente des matières recyclées génère des recettes concrètes pour l'opérateur et sécurise les revenus des agents trieurs.
4. **Standardisation du kit de déploiement :** Documenter chaque procédure (technique, juridique, formation trieurs) sous forme de *Playbook* réplicable clé en main pour **Douala (2028)**, la **CEMAC / Afrique (2029)** et l'**International (2030+)**.
