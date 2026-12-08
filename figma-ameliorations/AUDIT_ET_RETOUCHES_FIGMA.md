# Audit UX/UI Complet & Plan de Retouches — Fichier Figma « ECO »

**Fichier analysé :** `ECO` (`https://www.figma.com/design/Hmd267VTx65G8cuegHRfe6/ECO`)  
**Volume analysé :** **247 écrans (frames)** répartis en 6 familles :
- **Web Marketplace & BTP :** 72 frames (FR + EN)
- **Mobile Citoyen :** 68 frames (FR + EN)
- **Desktop Back-office HYSACAM :** 46 frames (FR + EN)
- **Mobile Agent HYSACAM :** 34 frames (FR + EN)
- **USSD (`*123#`) :** 20 frames (FR + EN)
- **Design System :** 7 frames (`Charte graphique`, `Bibliothèque de composants`, `Icônes et illustrations`, `Matrice des rôles`, etc.)
- **Liens de prototypage existants :** **4 340 connexions** (0 écran orphelin — excellente base !)

> **Point technique important sur l'API Figma :** L'API REST officielle de Figma est en **lecture seule** pour les calques du canvas (elle ne permet pas de modifier directement un fichier `.fig` à distance). Pour te permettre d'appliquer toutes les corrections **en 1 clic dans Figma**, j'ai créé le plugin prêt à importer dans [`figma-plugin-retouches/`](./figma-plugin-retouches/) (`Plugins → Development → Import plugin from manifest...`), accompagné des **6 nouvelles images IA** dans [`../assets/figma-images-ia/`](../assets/figma-images-ia/) et d'un **prototype interactif v2 complet** ([`../demo-prototype-v2/index.html`](../demo-prototype-v2/index.html)).

---

## 1. Problèmes UX/UI Détectés & Corrections Exactes

| # | Écran(s) concerné(s) | Problème détecté lors de l'inspection visuelle | Correction appliquée / à appliquer |
| :-: | :--- | :--- | :--- |
| **1** | `Mobile citoyen · 10 Signaler` (`9:50`) + version EN | **Débordement de texte (Text Overflow) :** le `é` de `Bac endommagé` sort hors de la bordure droite de la carte, et `Dépôt sauvage` touche le bord droit. | Réduire légèrement la taille de police (`13px` au lieu de `15px`), activer `textAutoResize = HEIGHT` + padding horizontal `12px` et icône `32px` *(corrigé automatiquement par le plugin Figma)*. |
| **2** | `Mobile citoyen · 08 Accueil` (`9:46`), `09 Carte` (`39:128`), `10 Signaler` (`9:50`) | **Incohérence de la barre de navigation inférieure :** l'icône centrale (FAB doré) change entre un triangle `⚠` (Accueil) et un appareil photo `📷` (Carte/Signaler), et l'onglet actif reste parfois vert sur `Accueil` même sur `Signaler`. | Unifier le bouton central FAB (icône `📷` ou `⚠` constante sur tout le parcours) et synchroniser l'état actif `#114B36` sur l'onglet courant. |
| **3** | `Web · 10 Réemploi BTP` (`9:126`) + version EN | **Images template répétées :** sur 178 emplacements d'images dans le fichier, seules **4 images** sont répétées partout. Les 6 cartes BTP (*Parpaings creux 15*, *Fers à béton Ø12*, *Bois de coffrage*, *Carrelage*, *Gravier*, *Tôles*) réutilisent les mêmes 2 photos génériques. | Remplacer par nos **véritables photos produits IA haute résolution** générées dans `assets/figma-images-ia/` (parpaings, fers à béton, bois de coffrage…). |
| **4** | `Web · 05 Marketplace` (`9:106`) + version EN | **Cartes produits avec aplats plats + mention brouillon :** les 3 cartes (*Bouteilles PET*, *Canettes compactées*, *Cartons propres*) affichent de simples rectangles colorés + icônes, et la mention `"Photographie illustrative issue du dossier projet"` apparaît sous la bannière. | Remplacer les 3 aplats par nos **3 photos IA réalistes** (`lot_pet_bouteilles_triees.jpg`, `lot_canettes_aluminium_compactees.jpg`, `lot_cartons_propres_tries.jpg`) et supprimer la mention brouillon *(supprimée automatiquement par le plugin Figma)*. |
| **5** | `Mobile citoyen · 09 Carte` (`39:128`) & `Desktop · 03 Vue d'ensemble` (`9:138`) | **Fausse carte géométrique grise/verte :** la carte de Yaoundé est une grille statique schématique. | Remplacer par notre **véritable carte 3D Isométrique OpenStreetMap (MapLibre GL)** centrée sur Yaoundé + bouton **`🧭 Itinéraire (CoMaps)`** (`cm://route` / `geo:`). |
| **6** | `Mobile citoyen · 20 Profil`, `22 Hors ligne`, `Mobile agent · 13 Profil`, `Bibliothèque` | **Ancienne mention « mode hors ligne » :** 4 écrans mentionnent encore le fonctionnement hors ligne alors que la connexion Internet est requise pour l'envoi temps réel des alertes (avec synchronisation résiliente et repli USSD `*123#`). | Remplacer par `"Connexion requise pour les alertes · Repli USSD *123# sans Internet"` *(corrigé automatiquement par le plugin Figma)*. |

---

## 2. Catalogue des 6 Nouvelles Images IA de Remplacement (`assets/figma-images-ia/`)

| Fichier généré | Où l'appliquer dans Figma |
| :--- | :--- |
| `lot_pet_bouteilles_triees.jpg` | `Web · 05 Marketplace` (carte *Bouteilles PET triées*) & `Web · 06 Détail du lot` |
| `lot_canettes_aluminium_compactees.jpg` | `Web · 05 Marketplace` (carte *Canettes compactées*) |
| `lot_cartons_propres_tries.jpg` | `Web · 05 Marketplace` (carte *Cartons propres et triés*) |
| `btp_parpaings_creux_15.jpg` | `Web · 10 Réemploi BTP` (carte *Parpaings creux 15*) |
| `btp_fers_a_beton_12.jpg` | `Web · 10 Réemploi BTP` (carte *Fers à béton Ø12*) |
| `btp_bois_coffrage.jpg` | `Web · 10 Réemploi BTP` (carte *Bois de coffrage*) |

---

## 3. Les 10 Interfaces Manquantes Créées Automatiquement (2 par Plateforme)

Le plugin Figma génère désormais en 1 clic les **10 écrans manquants** alignés sur la charte `#114B36` / `#E2B04A` / `#FAF9F5` :
- **USSD (`320×490`) :** `USSD · 11 Horaires de collecte` · `USSD · 12 Mes éco-crédits`
- **Mobile Citoyen (`390×844`) :** `Mobile citoyen · 35 Vente directe B2C (Mes lots triés)` · `Mobile citoyen · 36 Navigation GPS CoMaps`
- **Mobile Agent HYSACAM (`390×844`) :** `Mobile agent · 18 Mes primes & revenus (Trieur)` · `Mobile agent · 19 Navigation Camion CoMaps`
- **Web Marketplace & BTP (`1440×1024`) :** `Web · 37 Certificat d'impact CO2 & MRV` · `Web · 38 Paiement International (CB / SEPA / Facture B2B)`
- **Desktop Back-Office (`1440×1024`) :** `Desktop · 24 Portail Mairie « Villes Propres »` · `Desktop · 25 Unité de Valorisation & Revenus (Modèle Camtel)`

---

## 4. Comment Appliquer les Retouches & Créer les 10 Écrans en 1 Clic dans Figma

1. Ouvre ton fichier **ECO** dans **Figma Desktop**.
2. Menu **Plugins → Development → Import plugin from manifest...**
3. Sélectionne [`figma-ameliorations/figma-plugin-retouches/manifest.json`](./figma-plugin-retouches/manifest.json).
4. Clique sur **Bouton 1** (*Appliquer toutes les retouches + 6 photos IA*), puis sur **Bouton 2** (*Créer les 10 interfaces manquantes*) : le plugin génère les 10 écrans complets directement sur ton canvas et zoome dessus !
