# Cahier des Charges d'Implémentation — Cadre Général Cameroun (Phase 1)

**Territoire :** République du Cameroun (Pilote : Yaoundé → Extension : Douala & Villes secondaires)  
**Position dans la roadmap :** Phase 1 de la Roadmap Générale (*Cameroun → Afrique → Monde*)  
**Porteur local :** Équipe Éco-Responsable / Kernel Forge (Université de Yaoundé I)

---

## 1. Diagnostic du Contexte Camerounais

Le cahier des charges est rigoureusement calibré sur les réalités urbaines, opérationnelles et numériques du Cameroun :

- **Pressions environnementales :**
  - **Douala** génère entre **2 500 et 3 000 tonnes de déchets par jour**, dont environ **70 % d'ordures ménagères**.
  - **Yaoundé** fait face à une saturation critique de la décharge de **Nkolfoulou**.
  - Au niveau national, **plus de 80 % des déchets** finissent en décharge à ciel ouvert et **moins de 4 %** sont effectivement recyclés.
  - Le tri sélectif à la source (dans les foyers) n'est pas encore une habitude culturelle généralisée.
- **Réalités numériques (données 2024–2025) :**
  - Taux de pénétration mobile élevé : **87,5 %** (majorité d'utilisateurs joignables par GSM/USSD/SMS).
  - Taux de pénétration Internet : **41,9 %** (~12,4 millions d'internautes).
  - Couverture réseau : **> 90 % en 3G**, **~65 % en 4G** (zones d'ombre fréquentes et coupures ponctuelles).
  - Coût d'accès matériel : le smartphone d'entrée de gamme représente **~39 % du revenu mensuel moyen** → obligation de supporter Android entrée de gamme (2 Go RAM) et téléphones classiques sans Internet.
- **Contexte institutionnel & légal :**
  - Présence d'un opérateur historique majeur (**HYSACAM**) et d'opérateurs/communes locaux : la plateforme **s'intègre sans se substituer** aux responsabilités opérationnelles existantes.
  - Conformité obligatoire à la **loi camerounaise n° 2024/017** relative à la protection des données à caractère personnel.
  - Bilinguisme officiel obligatoire : **Français & Anglais** dès le jour 1.

---

## 2. Architecture Produit Adaptée au Cameroun

### 2.1. Module Primaire (Cœur) : Collecte des Déchets Ménagers & Tri Assisté
1. **Signalement citoyen inclusif :**
   - **App Mobile Android/iOS (légère & sobre en données) :** signalement avec photo compressée, géolocalisation GPS et choix de catégorie ; une connexion Internet (3G/4G/Wi-Fi) est requise pour l'envoi temps réel des alertes, avec un mécanisme de synchronisation automatique des données en cas de micro-coupure.
   - **Canal USSD (`*XXX#`) & SMS :** accessible sur tout téléphone basique (sans data) pour signaler un bac plein / dépôt sauvage et recevoir les jours de passage par quartier.
2. **Dispositif de Tri aux Points de Collecte (Innovation opérationnelle — proposition William Meli) :**
   - Dans les quartiers où les ménages déposent encore leurs déchets en vrac, l'opérateur de collecte recrute et affecte des **agents trieurs** aux points de regroupement (bacs publics / zones de dépôt).
   - **Avant le passage du camion**, les agents trient les fractions valorisables (plastique PET/PEHD, aluminium, ferraille, carton, verre), pèsent chaque lot et l'enregistrent dans l'application Agent.
   - Le camion de collecte n'emporte plus que la fraction résiduelle vers la décharge (ou effectue une collecte dédiée des lots triés), allégeant immédiatement la charge sur Nkolfoulou.
3. **Double Valorisation — Modèle « Opérateur-Grossiste » (analogie Camtel / MTN / Orange) :**
   - **Voie 1 (Recycleurs tiers) :** Les lots triés sont mis en vente sur la marketplace au profit des PME locales de recyclage.
   - **Voie 2 (Valorisation interne par l'opérateur de collecte) :** À l'image de Camtel qui fournit l'infrastructure tout en commercialisant ses propres services face à MTN et Orange, l'opérateur de collecte (ex. HYSACAM) peut créer sa propre unité de traitement/recyclage pour les matières les plus rentables, recruter des agents de transformation et revendre directement la matière recyclée sur le marché.

### 2.2. Modules Secondaires (Déploiement Progressif Cameroun)
4. **Marketplace Circulaire B2B / B2C :**
   - Mise en relation entre opérateurs de collecte, recycleurs locaux, récupérateurs formalisés, entreprises et citoyens.
   - Paiements locaux intégrés : **MTN Mobile Money (MoMo)**, **Orange Money**, virement bancaire et facturation B2B.
5. **Module Réemploi Matériaux de Construction (BTP) :**
   - Activé en priorité sur les grands chantiers urbains de **Yaoundé** et **Douala** (surplus bois, ferraille, palettes, matériaux de démolition) pour générer des revenus B2B additionnels.

---

## 3. Spécifications Techniques & Contraintes d'Ingénierie

| Critère | Exigence Cameroun (Obligatoire) |
| :--- | :--- |
| **Poids de l'application mobile** | **< 15 Mo** installés |
| **Consommation de données** | **< 2 Mo** par session usuelle (compression automatique des photos côté client avant envoi) |
| **Compatibilité matérielle** | Android **7.0+** avec **2 Go de RAM** minimum |
| **Temps de réponse** | **< 2 secondes** sur réseau **3G** |
| **Résilience réseau** | Système de **synchronisation résiliente** en cas de micro-coupure réseau (connexion Internet requise pour les alertes temps réel ; canal **USSD/SMS** en l'absence de data) |
| **Inclusion sans smartphone** | Passerelle **USSD / SMS** (opérateurs MTN Cameroon, Orange Cameroun, Camtel) |
| **Langues & Devise** | **Français / Anglais** natif · **FCFA (XAF)** (multi-devises prêt pour Phase 2/3) |
| **Propriété des données** | Les données d'exploitation des tournées restent sous le contrôle souverain de l'opérateur partenaire ; données personnelles conformes à la **Loi n° 2024/017**. |

---

## 4. Architecture Logicielle Cible (Stack Équipe)

- **Direction Technique & Architecture Globale (Lead Dev : Nghomsi Feukouo Ravel) :** Coordination Git/CI, architecture full-stack, intégration des modules et sécurité globale.
- **Backend & API (Meli William + Lead Dev Ravel) :** API REST sécurisée (Node.js/Express ou Python FastAPI), PostgreSQL + PostGIS (données géographiques des points de collecte et tournées), Redis (file d'attente SMS/notifications), stockage objet compressé pour les photos.
- **Frontend Web Back-office & Marketplace (Oumou `Nadia~` + Lead Dev Ravel) :** React / Next.js avec cartographie légère OpenStreetMap/Leaflet, tableaux de bord opérateur et mairie (« Villes Propres »).
- **Application Mobile Citoyen & Agent Trieur (Oumou `Nadia~` + William + QA Judith, supervisé par Lead Dev Ravel) :** Flutter (Android/iOS) ou PWA légère optimisée 3G/4G avec synchronisation fiable, couplée à **CoMaps** (`https://www.comaps.app/` — fork communautaire open source d'Organic Maps, licence **Apache 2.0**) via **Deep Links / API URL** (ou réutilisation du code source Apache 2.0) pour la **cartographie et la navigation GPS 100 % hors ligne** vers les points de collecte et dépôts signalés (0 FCFA de frais d'API Google Maps, respect total de la vie privée).
- **Passerelle USSD / SMS :** Intégration via agrégateur local/africain (ex. Africa's Talking, Twilio ou API directe opérateurs camerounais) + webhook vers l'API Backend.
- **Paiements :** API MTN MoMo, Orange Money Cameroun (et Stripe/SEPA activables en Phase 3).
