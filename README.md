# ÉCO-RESPONSABLE — Dépôt Officiel de Documentation

> **« Être écoresponsable, c'est entrer dans la boucle »**  
> Plateforme numérique modulaire de gestion des déchets ménagers, de recyclage inclusif et d'économie circulaire urbaine et industrielle.

---

## Architecture du Dépôt

Ce dépôt est volontairement organisé en **deux sous-dossiers de travail complémentaires** afin de séparer clairement les exigences du concours international de la feuille de route d'implémentation réelle sur le terrain :

### 1. [`01-concours-ecoskills-2027/`](./01-concours-ecoskills-2027/README.md) — Documentation spécifique au Concours
Dossier dédié à la candidature **EcoSkills Challenge 2027 (Eiffage / Agorize — Catégorie Économie circulaire, ID Agorize `68322`)** :
- [`01-cahier-des-charges-concours.md`](./01-concours-ecoskills-2027/01-cahier-des-charges-concours.md) — Spécifications fonctionnelles & Proposition de Valeur Unique (UVP)
- [`02-roadmap-concours-et-deploiement-global.md`](./01-concours-ecoskills-2027/02-roadmap-concours-et-deploiement-global.md) — Calendrier concours (Déc. 2026 → Juin 2027) aligné sur la vision globale
- [`03-supply-chain-reverse-logistics-et-impact.md`](./01-concours-ecoskills-2027/03-supply-chain-reverse-logistics-et-impact.md) — Supply Chain, logistique inverse BTP (pertinence Eiffage), flux matières, économie/emploi & méthodologie de mesure d'impact (MRV)
- [`04-repartition-taches-equipe-et-echeances.md`](./01-concours-ecoskills-2027/04-repartition-taches-equipe-et-echeances.md) — Répartition complète des tâches des 5 membres avec échéances et livrables
- [`05-plan-affinement-presentation-et-demo-mvp.md`](./01-concours-ecoskills-2027/05-plan-affinement-presentation-et-demo-mvp.md) — Plan d'affinement du deck Eiffage, spécifications de la démo MVP et scénario vidéo
- [`docs-existants/`](./01-concours-ecoskills-2027/docs-existants/) — Documents de base initiaux extraits de `Archive.zip`

### 2. [`02-implementation-cameroun-roadmap/`](./02-implementation-cameroun-roadmap/README.md) — Implémentation Cadre Général Cameroun *(dans la Roadmap Globale)*
Dossier dédié à la mise en œuvre opérationnelle réelle du projet, **en commençant par le Cameroun (Phase 1)** comme socle de validation terrain, avant la **duplication en Afrique (Phase 2)** puis l'**ouverture à l'international (Phase 3)** :
- [`01-roadmap-generale-cameroun-afrique-monde.md`](./02-implementation-cameroun-roadmap/01-roadmap-generale-cameroun-afrique-monde.md) — Roadmap générale en 3 horizons : Cameroun → Afrique → Monde
- [`02-cahier-des-charges-implementation-cameroun.md`](./02-implementation-cameroun-roadmap/02-cahier-des-charges-implementation-cameroun.md) — Cahier des charges complet adapté au contexte camerounais (App mobile légère avec synchronisation, USSD/SMS, HYSACAM, tri aux points de collecte, modèle opérateur-recycleur, loi n° 2024/017)
- [`03-contributions-economie-emploi-villes-propres.md`](./02-implementation-cameroun-roadmap/03-contributions-economie-emploi-villes-propres.md) — Impact sur l'emploi (collecteurs, trieurs, recycleurs), création de richesse locale et initiatives « Villes Propres »
- [`04-flux-operationnels-et-gouvernance-locale.md`](./02-implementation-cameroun-roadmap/04-flux-operationnels-et-gouvernance-locale.md) — Flux physiques de matières, coûts opérationnels (CAPEX/OPEX) et responsabilités de chaque partie prenante
- [`05-plan-execution-equipe-cameroun.md`](./02-implementation-cameroun-roadmap/05-plan-execution-equipe-cameroun.md) — Plan d'exécution technique (sprints MVP, pilote Yaoundé, extension Douala et villes secondaires)

---

## Positionnement Stratégique Unifié (Synthèse de l'équipe)

À la suite des échanges de l'équipe du 3 décembre 2026, le projet repose sur un équilibre clair :
1. **Cœur primaire du système :** La **gestion quotidienne des déchets ménagers et leur recyclage**, conçu spécifiquement pour permettre aux territoires où le tri sélectif n'est pas encore une habitude culturelle d'y parvenir opérationnellement (signalement citoyen, tri assisté aux points de collecte avant le passage des camions, valorisation par des recycleurs tiers **et** par les opérateurs de collecte eux-mêmes sur un modèle grossiste/infrastructure type *Camtel / MTN / Orange*).
2. **Modules complémentaires à forte valeur stratégique :** La **Marketplace circulaire B2B/B2C** et le module **Réemploi de matériaux de construction & Logistique inverse (Reverse Logistics)**, qui renforcent la viabilité financière, maximisent la pertinence pour le jury **Eiffage**, et préparent le déploiement dans les métropoles internationales.
3. **Trajectoire réaliste « Global-First, Local-Proven » :** Prouver le modèle sur un **pilote concret au Cameroun** (Yaoundé, puis Douala et villes secondaires) pour démontrer sa robustesse en conditions exigeantes, puis le dupliquer en **Afrique** et à l'**international**.

---

## Équipe Porteuse (5 Membres — Cameroun & Vietnam)

| Membre | Pays / Établissement | Pôle & Compétences principales |
| :--- | :--- | :--- |
| **Nghomsi Feukouo Ravel** *(Chef d'équipe & **Lead Dev** / « The codex »)* | Cameroun — UY1 / Kernel Forge | Project Management, **Lead Dev (Full-Stack)** & Architecture produit/technique |
| **Ngô Xuan Nam** | Vietnam — HCMUT (École de commerce) | Supply Chain Management, Reverse Logistics, Sustainability & Business Analytics |
| **Meli William** *(ICT4D)* | Cameroun — UY1 / Kernel Forge | Backend, Bases de données, Mobile, Réseaux & Génie logiciel |
| **Oumou Tourab Aliyatou Rachid** *(alias `Nadia~`)* | Cameroun — UY1 (École d'ingénieur) | Frontend, Graphic Design, UI/UX & Software Development (Flutter, React, Java, JS, HTML/CSS) |
| **Judith Oceanne** | Cameroun — Faculté d'informatique | Informatique, Produit, QA & Terrain *(confirmation stack WhatsApp en cours)* |

> **Exports & Génération automatique :**
> - Chaque document des deux sous-dossiers dispose de son export **Word (`.docx`)** et **PDF (`.pdf`)** illustré avec le logo officiel dans `exports-docx/` et `exports-pdf/`.
> - Le PowerPoint amélioré (14 slides) se trouve dans [`01-concours-ecoskills-2027/Presentation_Eco_Responsable_EcoSkills2027_v2_Amelioree.pptx`](./01-concours-ecoskills-2027/Presentation_Eco_Responsable_EcoSkills2027_v2_Amelioree.pptx).
> - Les scripts de régénération automatique sont dans [`scripts/build_docs.py`](./scripts/build_docs.py) et [`scripts/build_pptx.py`](./scripts/build_pptx.py), et les logos/visuels dans [`assets/`](./assets/).
> - **Archive d'origine :** Le fichier [`Archive.zip`](./Archive.zip) est conservé comme sauvegarde initiale.
