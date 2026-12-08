# Plan d'Affinement de la Présentation (Deck Eiffage) & Plan Démo MVP / Vidéo

**Objectif :** Transformer la présentation actuelle (déjà jugée claire et concise) en un **dossier gagnant pour le Top 10 Eiffage**, en intégrant les remarques de Ngô Xuan Nam, William Meli et Ravel, et en l'appuyant sur une **démo interactive (MVP)** et une **vidéo teasing percutante**.

---

## 1. Plan d'Affinement du Deck Officiel Eiffage

Le deck actuel est court et explicite, mais les échanges d'équipe ont mis en évidence **5 améliorations à fort impact** à intégrer avant le **20 décembre 2026** :

| # | Point à renforcer dans le Deck | Ce qui change concrètement | Porteur |
| :---: | :--- | :--- | :--- |
| 1 | **Clarifier la hiérarchie Cœur vs. Modules** | Positionner explicitement la **gestion des déchets ménagers et le recyclage** comme cœur primaire, et les modules **Marketplace + Réemploi BTP / Reverse Logistics** comme accélérateurs économiques & industriels (pertinence Eiffage). | Ravel & William |
| 2 | **Ajouter une slide / bloc « Proposition de Valeur Unique (UVP) »** | Tableau comparatif visuel (3 colonnes) montrant ce qui nous différencie des apps civic-tech classiques et des marketplaces B2B classiques. | Ngô Nam & Oumou (`Nadia~`) |
| 3 | **Schématiser le flux de matières & le modèle opérationnel terrain** | Intégrer le schéma : *Ménages → Tri par agents aux points de collecte → Collecte optimisée → Valorisation par opérateur (modèle Camtel) + Recycleurs tiers → Marché*, avec responsabilités et coûts clés. | Ngô Nam & William |
| 4 | **Crédibiliser les KPIs & la trajectoire de déploiement** | Ajouter la note méthodologique MRV (baseline M0, pesée, GPS, facteurs ADEME/GIEC) et ancrer le **pilote concret Cameroun (1 arrondissement Yaoundé)** comme preuve de concept avant Afrique → Monde. | Ngô Nam & Ravel |
| 5 | **Mettre en avant la création de valeur par acteur, l'Emploi & « Villes Propres »** | Ajouter une slide dédiée expliquant **comment chaque acteur gagne de l'argent**, la création d'emplois formels (collecteurs, agents trieurs, agents de valorisation/recyclage) et la contribution directe aux municipalités. | Ravel & Oumou (`Nadia~`) |

---

## 2. Spécifications de la Démo MVP (Prototype Démonstrateur)

> **Règle d'or :** Pas besoin d'un produit fini en production pour l'Étape 1 — il faut un **prototype cliquable et fonctionnel sur 3 parcours clés**, fluide, crédible et présenté honnêtement comme *« prototype démonstrateur (MVP) »*.

### Architecture technique légère recommandée pour la démo (Réalisation : 21 déc. 2026 – 25 janv. 2027)
- **Direction Technique & Intégration (Lead Dev : Ravel, Chef d'équipe) :** Architecture full-stack, coordination Git, intégration API/Front/Mobile et déploiement de la démo live.
- **Backend & BDD (William + Lead Dev Ravel) :** API REST (Node.js/Express ou FastAPI/Django + PostgreSQL/PostGIS ou SQLite/Supabase) hébergée sur un serveur accessible en ligne (Render / Railway / VPS).
- **Frontend Web Back-office & Marketplace (Oumou `Nadia~` + Lead Dev Ravel) :** React / Next.js avec carte interactive (Leaflet / OpenStreetMap) + tableau de bord KPIs.
- **Interface Mobile Citoyen & Agent Trieur (Oumou `Nadia~` + William + QA Judith) :** Flutter ou Progressive Web App (PWA) mobile-first légère et rapide (synchronisation & alertes temps réel), intégrant **CoMaps** (`https://www.comaps.app/`, Apache 2.0) via **Deep Links / API URL** pour la cartographie et la navigation GPS gratuite 100 % hors ligne vers les points de collecte, + un simulateur visuel de menu **USSD (`*123#`)**.

### Les 3 Parcours à démontrer (scénario bout-en-bout)
1. **Parcours 1 — Citoyen & Agent Trieur (Mobile + USSD) :**
   - Un citoyen signale un dépôt sauvage (photo + GPS) ou consulte le calendrier de collecte.
   - Un agent trieur au point de collecte enregistre un lot trié (ex. `45 kg Plastique PET` + `20 kg Aluminium`) avant le passage du camion.
2. **Parcours 2 — Opérateur de Collecte & Municipalité (Back-office Web) :**
   - Le signalement apparaît en temps réel sur la carte de Yaoundé (arrondissement pilote).
   - Le superviseur affecte une tournée optimisée et visualise les compteurs « Ville Propre » (dépôts résolus, tonnes triées, emplois actifs).
3. **Parcours 3 — Marketplace Circulaire & Module BTP Eiffage (Web) :**
   - Affichage du lot recyclé mis en vente par l'opérateur **et** d'un lot de **surplus de chantier BTP** (ex. `200 palettes bois / aciers réemployables`).
   - Simulation d'achat avec choix du moyen de paiement (Mobile Money / Carte bancaire / Facturation B2B) et génération d'un **Certificat d'impact CO2 évité**.

---

## 3. Plan de Production de la Vidéo Teasing / Démo (1 min 45 – 2 min 00)

- **Format :** 16:9, Full HD 1080p, MP4, audio clair, **sous-titres français incrustés** (indispensable pour le jury).
- **Structure minutée :**
  - `0:00 – 0:20` : **Accroche & Problème** (visuels déchets urbains + chiffre mondial 2 milliards de tonnes + > 35 % BTP en Europe) — *Voix Ravel*.
  - `0:20 – 0:45` : **Notre Solution & Innovation Terrain** (collecte ménagère + tri assisté aux points de collecte créateur d'emplois + modèle opérateur-recycleur) — *Voix William*.
  - `0:45 – 1:15` : **Démonstration Live du Prototype (MVP)** (capture d'écran fluide des 3 parcours : Mobile/USSD → Back-office → Marketplace + lot BTP) — *Montage Oumou (`Nadia~`) & tests Judith*.
  - `1:15 – 1:35` : **Supply Chain, Reverse Logistics & Impact Mesurable (MRV)** (pilote Cameroun → Afrique → Monde, pertinence Eiffage, revenus par acteur & emplois créés) — *Intervention vidéo Ngô Nam (Vietnam)*.
  - `1:35 – 1:55` : **Équipe internationale & Appel à l'action** (*« Avec Éco-Responsable, faisons entrer chaque ville dans la boucle »*) — *Équipe complète*.

### Planning Vidéo & Publication sur la Page du Concours Agorize
- **25 janv. 2027 :** Gel de la démo MVP + enregistrement des captures écran HD.
- **30 janv. 2027 :** Réception de tous les rushs vidéo (Cameroun + Vietnam).
- **05 fév. 2027 :** Montage final, sous-titrage FR et validation par les 5 membres.
- **08 fév. 2027 :** Gel interne définitif (Deck PDF, Vidéo MP4, Questionnaire, URL démo MVP).
- **09 – 12 fév. 2027 (Publication officielle — marge de sécurité avant le 15 fév. 23h59 UTC+1) :**
  1. Téléverser le **Deck PDF final** sur la page de participation Agorize (ID `68322`).
  2. Poster la **Vidéo Teasing/Démo** dans le champ vidéo de la page du concours (ou lien YouTube non répertorié / MP4 selon l'interface Agorize).
  3. Renseigner le **lien vers le prototype démo MVP** dans le questionnaire et vérifier tous les champs.
  4. Vérifier l'acceptation du règlement par les **5 membres** et valider la soumission définitive.
