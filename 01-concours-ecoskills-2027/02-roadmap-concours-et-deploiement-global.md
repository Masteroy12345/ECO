# Feuille de Route — Concours EcoSkills 2027 & Trajectoire Globale

**Projet :** Éco-Responsable (ID Agorize : `68322`)  
**Horizon Concours :** Décembre 2026 → Juin 2027  
**Horizon Déploiement Réel :** 2027 (Cameroun) → 2028–2029 (Afrique) → 2029–2030+ (Monde)

---

## 1. Calendrier Opérationnel du Concours (Décembre 2026 – Juin 2027)

### Phase C1 — Cadrage, Consolidation & Affinement du Dossier *(3 – 20 décembre 2026)*
- **03–06 déc. 2026 :** Validation collective des documents de cadrage (cahier des charges, supply chain/MRV, impact emploi, répartition des tâches) et confirmation définitive des stacks des 5 membres.
- **07–14 déc. 2026 :** Intégration du framework Supply Chain / Reverse Logistics / KPIs (Ngô Nam) et du volet Emploi / Tri aux points de collecte / Modèle opérateur-recycleur (William & Ravel).
- **15–20 déc. 2026 :** Refonte et affinement du **Deck officiel Eiffage** (Oumou `Nadia~` & Ravel) : UVP clarifiée, flux de matières schématisé, modèle financier par acteur & emploi, pilote Cameroun crédibilisé, pertinence BTP/Eiffage soulignée.

### Phase C2 — Construction du Prototype Démonstrateur (MVP Démo) *(21 décembre 2026 – 25 janvier 2027)*
- **21 déc. – 05 janv. 2027 :** Développement du socle technique MVP (Backend API + Base de données par William & Ravel ; Maquettes UI/UX & Frontend Web/Mobile par Oumou `Nadia~` ; Scénarios de tests & données terrain par Judith).
- **06–18 janv. 2027 :** Intégration des 3 écrans clés de la démo :
  1. Signalement citoyen + statut de tri au point de collecte.
  2. Back-office opérateur/commune (carte, tournée, volume trié, indicateurs « Ville Propre »).
  3. Marketplace circulaire (lot ménager recyclé + lot surplus chantier BTP) avec simulation de paiement et certificat d'impact.
- **19–25 janv. 2027 :** Tests bout-en-bout, stabilisation du prototype et déploiement sur un environnement de démo accessible.

### Phase C3 — Production Vidéo Teasing/Démo & Contrôle Qualité *(26 janvier – 8 février 2027)*
- **26 janv. – 02 fév. 2027 :** Tournage des séquences équipe (Cameroun + Vietnam), capture écran fluide du MVP (25–30 s), montage (1 min 45 s – 2 min 00 max, 1080p, sous-titres FR).
- **03–07 fév. 2027 :** Relecture croisée complète : cohérence chiffrée entre Deck PDF, Questionnaire Agorize, Rapport complet et Vidéo.
- **08 février 2027 (Gel interne) :** Validation finale de tous les livrables une semaine avant la deadline officielle.

### Phase C4 — Soumission Étape 1 & Préparation Étapes Suivantes *(9 février – Juin 2027)*
- **Avant le 15 février 2027 à 23h59 (UTC+1) :** Soumission définitive sur la plateforme Agorize (Deck PDF + Questionnaire + Vidéo teasing/démo).
- **Mars – Avril 2027 (Si sélection Top 10 / Étape 2 Approfondissement) :** Enrichissement du prototype avec données terrain réelles issues de l'étude pilote à Yaoundé, validation du modèle financier détaillé et coaching mentors Eiffage.
- **Mai – Juin 2027 (Finale) :** Pitch oral (3 à 5 min) + démonstration live du MVP devant le jury Eiffage.

---

## 2. Articulation entre le Concours et la Roadmap Globale de Déploiement

Pour répondre directement à la recommandation de **Ngô Xuan Nam** (*« Un pilote spécifique et réaliste rendra notre vision d'expansion mondiale beaucoup plus convaincante »*), le concours s'inscrit dans une trajectoire réaliste en **3 horizons géographiques** (détaillée dans [`../02-implementation-cameroun-roadmap/01-roadmap-generale-cameroun-afrique-monde.md`](../02-implementation-cameroun-roadmap/01-roadmap-generale-cameroun-afrique-monde.md)) :

```mermaid
flowchart LR
    C["Concours EcoSkills 2027<br/>(Déc 2026 - Juin 2027)<br/>MVP + Dossier + Mentoring Eiffage"] --> P1["Phase 1 : CAMEROUN<br/>(2027 - 2028)<br/>Pilote 1 arrondissement Yaoundé<br/>puis Douala & villes secondaires"]
    P1 --> P2["Phase 2 : AFRIQUE<br/>(2028 - 2029)<br/>Duplication CEMAC & Afrique de l'Ouest<br/>(Abidjan, Dakar, Kigali, Libreville)"]
    P2 --> P3["Phase 3 : MONDE<br/>(2029 - 2030+)<br/>Villes & chantiers Europe / Asie<br/>(Vietnam, France / partenaires Eiffage)"]
```

| Horizon | Période | Périmètre & Preuve attendue |
| :--- | :--- | :--- |
| **Étape 0 — Concours & MVP** | Déc. 2026 – Juin 2027 | Validation conceptuelle, prototype fonctionnel, visibilité & mentorat Eiffage |
| **Phase 1 — Cameroun (Socle)** | 2027 – 2028 | Pilote terrain 12 mois sur **1 arrondissement de Yaoundé** (partenariat opérateur type HYSACAM + commune), validation des KPIs, puis extension Yaoundé/Douala |
| **Phase 2 — Afrique** | 2028 – 2029 | Duplication clé en main dans 3 à 5 métropoles africaines partageant les mêmes défis (tri aux points de collecte, Mobile Money, USSD/SMS) |
| **Phase 3 — Monde** | 2029 – 2030+ | Déploiement SaaS / marque blanche en Europe et en Asie (ex. Vietnam via le réseau HCMUT, France/Europe avec module BTP/Reverse Logistics pour chantiers Eiffage) |
