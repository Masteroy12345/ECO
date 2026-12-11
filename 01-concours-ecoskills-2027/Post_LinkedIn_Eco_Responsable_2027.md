# Post LinkedIn — Éco-Responsable (EcoSkills Challenge 2027 & Pilote Yaoundé)

## Version Prête à Publier (Français)

Et si les déchets urbains et les surplus de chantiers BTP devenaient un moteur d'emplois verts, de villes propres et d'économie circulaire mesurable — sans dépendre de licences logicielles coûteuses ?

Depuis Yaoundé (Cameroun) en collaboration internationale avec le Vietnam, notre équipe **Éco-Responsable** — portée par le collectif technologique **Kernel Forge (Université de Yaoundé I)** et notre collaborateur **Ngô Xuan Nam** (Supply Chain & Sustainability, HCMUT) — prépare sa candidature à l'**EcoSkills Challenge 2027 (Groupe Eiffage / Agorize)** tout en bâtissant une solution concrète et déployable sur le terrain.

### Le constat terrain
Au Cameroun comme dans de nombreuses métropoles africaines, la gestion des déchets pèse **20 à 50 % des budgets municipaux** (Banque Mondiale), tandis que le taux de valorisation reste **inférieur à 5 %** (ONU-Habitat). Pourtant, plastiques PET, aluminium, cartons et matériaux BTP (parpaings, fers à béton, bois de coffrage) représentent une véritable mine de valeur locale.

### Notre réponse : un écosystème circulaire complet & inclusif
En une semaine de sprint intensif, nous avons conçu, architecturé et mis en production les fondations de notre plateforme multi-canaux :

1. **Inclusion totale (avec ou sans smartphone / internet)**
   - Application **Mobile Citoyen (Flutter)** pour le signalement géolocalisé (3G/4G), le suivi de collecte et les **Éco-crédits** convertibles en Mobile Money (MTN MoMo / Orange Money).
   - **Passerelle USSD (`*123#`) & SMS** pour que chaque citoyen, même sans forfait data ni smartphone, puisse signaler un dépôt sauvage ou vendre un lot trié.
   - Tester le simulateur USSD live : https://eco-ussd-gateway.vercel.app

2. **Logistique intelligente & Cartographie souveraine (0 FCFA de licence Google Maps)**
   - Serveur cartographique et routier **100 % auto-hébergé sur notre VPS** (données OpenStreetMap / CoMaps, gestion dynamique par pays, routage exact rue par rue, recherche d'adresses et calcul d'ETA) : https://voice.kernelforge.codes/
   - **Back-Office 3D de supervision** pour les opérateurs de collecte et mairies (tournées ramifiées, suivi temps réel des bennes, Heatmap des zones critiques, indicateurs MRV carbone) : https://eco-desktop-backoffice.vercel.app
   - Application **Mobile Agent Collecteur (Flutter)** intégrant un pont natif vers **CoMaps** pour le guidage GPS vocal 100 % hors-ligne sur le terrain.

3. **Valorisation & Reverse Logistics BTP**
   - **Marketplace Circulaire & Bourse BTP** connectant collecteurs, hubs de valorisation et entreprises du bâtiment pour le réemploi des surplus de chantiers avec traçabilité carbone (MRV) : https://eco-web-marketplace.vercel.app

### Une équipe internationale engagée
Un immense bravo à toute l'équipe mobilisée en relais Cameroun ↔ Vietnam :
- **Nghomsi Feukouo Ravel** — Chef d'équipe & Lead Dev
- **Ngô Xuan Nam** — Supply Chain, Reverse Logistics & Sustainability (MRV)
- **Meli William** — Backend, Bases de données, USSD & Architecture Technique
- **Oumou Tourab Aliyatou Rachid (Nadia)** — Frontend, UI/UX & Graphic Design
- **Judith Oceanne** — Design, Vidéo, Produit & QA Terrain

Notre ambition : démontrer qu'un **pilote pragmatique à Yaoundé (< 5 M FCFA)** peut générer un impact environnemental, social et économique mesurable dès la première année, avant de s'étendre à Douala, au Cameroun, puis à l'échelle africaine et internationale.

Vous êtes un acteur des collectivités, de la gestion des déchets, du BTP, du recyclage ou de l'innovation durable ? Testez nos démos live et échangeons en commentaires ou en message privé !

#EcoResponsable #EconomieCirculaire #EcoSkills2027 #Eiffage #ReverseLogistics #SmartCity #GreenTech #OpenStreetMap #CoMaps #Flutter #Appwrite #Yaounde #Cameroun #AfriqueTech #KernelForge #DeveloppementDurable
