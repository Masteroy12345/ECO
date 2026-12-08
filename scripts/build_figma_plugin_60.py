#!/usr/bin/env python3
"""
Génère le catalogue complet des 180 nouvelles interfaces fonctionnelles pour atteindre
EXACTEMENT 60 interfaces FR cohérentes par plateforme (300 écrans FR au total) :
  - USSD : 10 existants + 50 nouveaux = 60
  - Mobile Citoyen : 34 existants + 26 nouveaux = 60
  - Mobile Agent : 17 existants + 43 nouveaux = 60
  - Web Marketplace & BTP : 36 existants + 24 nouveaux = 60
  - Desktop Back-Office & Mairie : 23 existants + 37 nouveaux = 60

Met à jour :
  - figma-ameliorations/CATALOGUE_300_INTERFACES.md
  - figma-ameliorations/figma-plugin-retouches/code.js
  - figma-ameliorations/figma-plugin-retouches/ui.html
"""

import base64
import io
import json
from pathlib import Path
from PIL import Image

ROOT = Path("/home/Eco-Responsable")
OUT_PLUGIN = ROOT / "figma-ameliorations" / "figma-plugin-retouches"
IMG_DIR = ROOT / "assets" / "figma-images-ia"

# ---------------------------------------------------------------------------
# 1. USSD : +50 nouveaux écrans (11 -> 60)
# ---------------------------------------------------------------------------
USSD_NEW = [
    (11, "Horaires de collecte — Choix arrondissement", "Choisissez votre arrondissement (Yaoundé) :\n1. Yaoundé I\n2. Yaoundé II\n3. Yaoundé III (Melen)\n4. Yaoundé IV\n5. Yaoundé V · 6. Yaoundé VI · 7. Yaoundé VII"),
    (12, "Horaires de collecte — Planning Melen", "Collecte Melen / UY1 :\n• Lun 07h–10h (Ménager)\n• Mer 07h–10h (Tri PET)\n• Ven 07h–10h (Ménager)\n1. Activer rappel SMS\n0. Retour"),
    (13, "Rappel SMS collecte activé", "Rappel SMS activé pour Melen !\nVous recevrez un SMS gratuit la veille à 19h00.\n1. Désactiver\n0. Accueil"),
    (14, "Mes éco-crédits — Solde", "Solde actuel : 240 éco-crédits\nValeur : 1 200 FCFA\n1. Échanger MTN MoMo\n2. Échanger Orange Money\n3. Obtenir sacs de tri\n4. Historique gains"),
    (15, "Échange MTN MoMo — Montant", "Conversion MTN Mobile Money :\n1. 500 FCFA (100 crédits)\n2. 1 000 FCFA (200 crédits)\n3. 2 500 FCFA (500 crédits)\n0. Retour"),
    (16, "Échange MTN MoMo — Numéro", "Entrez le numéro MTN MoMo\n(ex: 67XXXXXXX) :\nFrais : 0 FCFA\n0. Annuler"),
    (17, "Échange MTN MoMo — Confirmation", "Confirmer transfert :\nMontant : 500 FCFA\nVers : 677 12 34 56\nSolde restant : 140 crédits\n1. Valider · 2. Annuler"),
    (18, "Échange MTN MoMo — Succès", "Transfert effectué !\n500 FCFA envoyés sur 677 12 34 56.\nRéf : ECO-MOMO-8841\nSMS de reçu envoyé.\n0. Accueil"),
    (19, "Échange Orange Money — Montant", "Conversion Orange Money :\n1. 500 FCFA (100 crédits)\n2. 1 000 FCFA (200 crédits)\n3. 2 500 FCFA (500 crédits)\n0. Retour"),
    (20, "Échange Orange Money — Numéro", "Entrez le numéro Orange Money\n(ex: 69XXXXXXX) :\nFrais : 0 FCFA\n0. Annuler"),
    (21, "Échange Orange Money — Confirmation", "Confirmer transfert :\nMontant : 500 FCFA\nVers : 699 45 67 89\n1. Valider · 2. Annuler"),
    (22, "Échange Orange Money — Succès", "Transfert effectué !\n500 FCFA envoyés sur 699 45 67 89.\nRéf : ECO-OM-7721\n0. Accueil"),
    (23, "Commander sacs de pré-tri", "Kit 3 sacs de pré-tri :\n(Plastique / Métal / Carton)\nCoût : 100 éco-crédits\nRetrait : Point pilote Melen\n1. Confirmer · 0. Retour"),
    (24, "Code retrait sacs de pré-tri", "Votre code retrait :\n#SAC-4492\nPrésentez ce code à l'agent trieur au Point Melen.\nValable 7 jours.\n0. Accueil"),
    (25, "Historique de mes gains", "Derniers gains :\n• +15 cr : Signalement EC-0248\n• +30 cr : Dépôt 6 kg PET\n• +15 cr : Signalement EC-0231\n0. Retour"),
    (26, "Vendre un lot trié (B2C) — Matière", "Vendre mes déchets triés :\n1. Bouteilles PET (150-300 F/kg)\n2. Canettes Alu (400-700 F/kg)\n3. Ferraille (100-180 F/kg)\n4. Carton propre (50-90 F/kg)"),
    (27, "Vendre un lot B2C — Poids estimé", "Poids estimé de votre lot PET :\n1. 5 à 10 kg\n2. 10 à 25 kg\n3. 25 à 50 kg\n4. Plus de 50 kg\n0. Retour"),
    (28, "Vendre un lot B2C — Point de dépôt", "Choisir le point de pesée :\n1. Point Melen (350 m)\n2. Point Biyem-Assi (1,1 km)\n3. Point Mokolo (1,8 km)\n4. Demander passage agent"),
    (29, "Vendre un lot B2C — Confirmation", "Lot enregistré #B2C-109 !\nEstimation : 3 000–6 000 FCFA\nPrésentez-vous au Point Melen.\nPaiement MoMo/OM après pesée.\n0. Accueil"),
    (30, "Points de dépôt proches — Quartier", "Trouver un point de tri :\n1. Melen / UY1\n2. Biyem-Assi\n3. Mokolo\n4. Centre-Ville / Kennedy\n5. Bastos"),
    (31, "Détail Point de dépôt Melen", "Point Pilote Melen :\nFace Marché Melen\nHoraires : 07h00 – 18h00\nAgents trieurs : 2 en poste\nAccepte : PET, Alu, Carton, Verre"),
    (32, "Signaler bac endommagé — Gravité", "État du bac public :\n1. Couvercle cassé\n2. Bac renversé / troué\n3. Bac déplacé / volé\n4. Incendie / danger immédiat"),
    (33, "Signaler caniveau bouché", "Alerte inondation / caniveau :\n1. Plastiques bloqués\n2. Déchets ménagers\n3. Débordement eau pluviale\nPriorité transmise à HYSACAM."),
    (34, "Suivi signalement — Détail En cours", "Réf #EC-0248 (Melen) :\nStatut : Agent trieur sur place\nPassage benne prévu : 14h30\n1. Recevoir SMS fin d'action\n0. Retour"),
    (35, "Suivi signalement — Résolu", "Réf #EC-0231 (Ngoa-Ekellé) :\nStatut : Collecté & Nettoyé ✓\n+15 éco-crédits ajoutés !\nNotez l'intervention (1 à 5) :"),
    (36, "Évaluation intervention — Merci", "Merci pour votre note (5/5) !\nVotre avis aide HYSACAM et la Mairie à améliorer le service.\n0. Accueil"),
    (37, "Défi Quartier Propre — Classement", "Top Quartiers Propres (Mois) :\n1. Melen / UY1 (88 pts)\n2. Kennedy (85 pts)\n3. Biyem-Assi (82 pts)\n1. Participer · 0. Retour"),
    (38, "Parrainer un voisin", "Gagnez +20 éco-crédits par voisin inscrit !\nEntrez son numéro (6XXXXXXXX) :\nUn SMS d'invitation lui sera envoyé."),
    (39, "Parrainage envoyé", "Invitation SMS envoyée !\nVous recevrez +20 éco-crédits dès son premier signalement validé.\n0. Accueil"),
    (40, "Guide rapide du pré-tri", "Comment bien trier :\n1. Plastique PET (bouteilles vides)\n2. Métaux (canettes, boîtes)\n3. Carton sec (plié)\n4. Ordures humides à part"),
    (41, "Espace Agent USSD — Connexion", "Accès Agent HYSACAM (USSD) :\nEntrez votre matricule agent\n(ex: HYS-042) :\n0. Retour"),
    (42, "Espace Agent USSD — Code PIN", "Matricule HYS-042 reconnu.\nEntrez votre code PIN (4 chiffres) :\n0. Annuler"),
    (43, "Espace Agent USSD — Menu", "Agent HYS-042 (Tournée T-012) :\n1. Pointer arrivée au point\n2. Déclarer pesée triée\n3. Déclarer incident terrain\n4. Clôturer ma tournée"),
    (44, "Agent USSD — Pointage confirmé", "Pointage enregistré !\nPoint : Marché Melen\nHeure : 08h20\nStatut synchronisé Back-Office.\n0. Menu Agent"),
    (45, "Agent USSD — Saisie pesée PET", "Pesée lot trié (Point Melen) :\nMatière : Plastique PET\nEntrez le poids en kg\n(ex: 48) :"),
    (46, "Agent USSD — Bordereau généré", "Bordereau #BD-089 enregistré !\n48 kg PET validés.\nPrime agent : +1 440 FCFA\n0. Menu Agent"),
    (47, "Agent USSD — Déclarer incident", "Type d'incident terrain :\n1. Panne camion / mécanique\n2. Route bloquée / accès impossible\n3. Déchet dangereux détecté\n4. Manque EPI / matériel"),
    (48, "Agent USSD — Incident transmis", "Incident #INC-22 transmis au superviseur HYSACAM !\nAssistance en cours.\n0. Menu Agent"),
    (49, "Agent USSD — Mes primes du mois", "Primes Agent HYS-042 :\nVolume trié : 545 kg\nPrime cumulée : 22 500 FCFA\nVersement : fin de mois MoMo\n0. Menu Agent"),
    (50, "Espace Commerce / PME — Enlèvement", "Collecte dédiée PME / Commerces :\n1. Lots cartons (> 30 kg)\n2. Bouteilles PET (> 20 kg)\n3. Ferraille / Palettes\n0. Retour"),
    (51, "Alerte météo / Pluie Yaoundé", "Info Ville Propre :\nFortes pluies annoncées.\nNe jetez aucun plastique dans les caniveaux !\n1. Signaler un caniveau bouché"),
    (52, "Changement de ville (Extension)", "Choisissez votre ville :\n1. Yaoundé (Pilote actif)\n2. Douala (Bientôt)\n3. Bafoussam · 4. Garoua\n0. Retour"),
    (53, "Mon compte — Modifier quartier", "Quartier actuel : Melen\n1. Changer de quartier\n2. Changer de langue (FR/EN)\n3. Supprimer mes données (Loi 2024/017)"),
    (54, "Confidentialité — Loi 2024/017", "Vos données sont protégées selon la Loi camerounaise n° 2024/017.\n1. Voir mes droits\n2. Révoquer mon consentement\n0. Retour"),
    (55, "Aide & Numéro vert HYSACAM", "Besoin d'aide ?\nNuméro vert : 8000 (gratuit)\nWhatsApp support : 6XX XX XX XX\nUSSD disponible 24h/24 sans data."),
    (56, "Erreur réseau / Nouvelle tentative", "Délai de session expiré.\nTapez *123# pour reprendre.\nVos signalements déjà validés sont conservés."),
    (57, "Solde insuffisant (Échange)", "Solde insuffisant : 60 crédits.\nMinimum requis : 100 crédits (500 FCFA).\nSignalez ou déposez du PET trié !\n0. Accueil"),
    (58, "Code parrainage invalide", "Numéro non reconnu.\nVeuillez saisir un numéro camerounais valide à 9 chiffres (6XXXXXXXX)."),
    (59, "Sondage propreté municipal", "Comment jugez-vous la propreté de votre rue cette semaine ?\n1. Très propre · 2. Propre\n3. Moyen · 4. Insalubre"),
    (60, "Merci — Sondage enregistré", "Merci ! Votre réponse alimente l'indice « Ville Propre » de votre mairie.\n+5 éco-crédits offerts.\n0. Accueil"),
]

# ---------------------------------------------------------------------------
# 2. MOBILE CITOYEN : +26 nouveaux écrans (35 -> 60)
# ---------------------------------------------------------------------------
MOB_CIT_NEW = [
    (35, "Vente directe B2C (Mes lots triés)", "MARKETPLACE B2C · REVENUS CITOYEN", "Vendre mon lot trié", [
        ("1. Catégorie & Poids estimé", "Plastique PET · Aluminium · Carton sec", "18 kg · Prix estimé : 5 400 FCFA", True),
        ("2. Point de pesée & validation", "Point pilote Melen — balance digitale HYSACAM", "Ouvert 07h – 18h · 350 m", False),
        ("3. Paiement instantané", "Versement automatique après pesée physique", "MTN Mobile Money / Orange Money", False),
    ], "Publier mon lot & réserver le dépôt →"),
    (36, "Navigation GPS CoMaps", "CARTOGRAPHIE OPEN SOURCE · APACHE 2.0", "Itinéraire GPS CoMaps", [
        ("Point de collecte Melen", "GPS 3.8595, 11.5015 · 350 m (4 min à pied)", "Guidage 100 % hors ligne via CoMaps", True),
        ("Matières acceptées", "PET/PEHD · Canettes Alu · Carton · Verre", "2 agents trieurs en poste", False),
        ("Protocole natif CoMaps", "Lien profond cm://route (fallback geo:)", "0 FCFA de data consommée", False),
    ], "🧭 Lancer le guidage dans CoMaps"),
    (37, "Carte 3D Isométrique Yaoundé", "OPENSTREETMAP VECTOR 3D", "Vue 3D Isométrique", [
        ("Bâtiments 3D & Points actifs", "Filtrage en temps réel : Dépôts, Tri, Collectés", "6 points pilotes visibles", True),
        ("Synchro 3G/4G résiliente", "Connexion requise pour envoi alertes temps réel", "Repli USSD *123# si zone blanche", False),
        ("Navigation rapide", "Clic sur n'importe quel pin → CoMaps", "Tournée HYSACAM affichée", False),
    ], "Basculer Vue 3D / 2D →"),
    (38, "Détail de ma vente B2C validée", "PAIEMENT REÇU · MTN MOMO", "Vente #B2C-109 payée", [
        ("Lot validé par agent HYSACAM", "18,4 kg Plastique PET · Grade A propre", "5 520 FCFA crédités", True),
        ("Impact environnemental", "Détourné de la décharge de Nkolfoulou", "30,9 kg CO₂e évités", False),
        ("Reçu numérique", "Réf MTN MoMo : ECO-88412", "Archivé dans mon historique", False),
    ], "Télécharger mon reçu PDF →"),
    (39, "Mes ventes B2C (Historique)", "REVENUS CIRCULAIRES CITOYEN", "Historique de mes ventes", [
        ("Total gagné ce trimestre", "4 lots triés vendus au Point Melen", "21 400 FCFA reçus", True),
        ("Dernier lot · 05 déc.", "18,4 kg PET · Payé MTN MoMo", "+5 520 FCFA", False),
        ("Lot précédent · 22 nov.", "12 kg Aluminium · Payé Orange Money", "+7 200 FCFA", False),
    ], "+ Vendre un nouveau lot trié"),
    (40, "Défi « Quartier Propre »", "ENGAGEMENT COMMUNAUTAIRE", "Classement des quartiers", [
        ("1er · Melen / UY1 (Votre quartier)", "420 citoyens actifs · -34 % dépôts sauvages", "88 / 100 pts · En tête 🏆", True),
        ("2e · Avenue Kennedy", "380 citoyens actifs · 12 t valorisées", "85 / 100 pts", False),
        ("3e · Biyem-Assi", "315 citoyens actifs · 9,5 t valorisées", "82 / 100 pts", False),
    ], "Partager le défi à mes voisins →"),
    (41, "Parrainage Citoyen", "GAGNER DES ÉCO-CRÉDITS", "Inviter un voisin", [
        ("Bonus parrainage actif", "Chaque voisin inscrit vous rapporte des crédits", "+20 éco-crédits / ami", True),
        ("Votre code personnel", "Partageable par WhatsApp ou SMS", "Code : ECO-MARIE237", False),
        ("Amis parrainés", "3 voisins actifs sur Melen", "+60 éco-crédits gagnés", False),
    ], "Partager sur WhatsApp / SMS →"),
    (42, "Guide illustré du tri sélectif", "ÉDUCATION CIRCULAIRE", "Bien trier chez soi", [
        ("Plastique PET & PEHD", "Bouteilles d'eau/boissons vidées et aplaties", "Valeur : 150–300 FCFA/kg", True),
        ("Aluminium & Métaux", "Canettes, boîtes propres, petits métaux", "Valeur : 400–700 FCFA/kg", False),
        ("Carton & Papier secs", "Cartons pliés à l'abri de la pluie", "Valeur : 50–90 FCFA/kg", False),
    ], "Tester mes connaissances (Quiz) →"),
    (43, "Quiz Éco-Citoyen (+10 crédits)", "APPRENTISSAGE LUDIQUE", "Question 1 / 3", [
        ("Où déposer une bouteille PET vide ?", "Choisissez la bonne réponse pour gagner des crédits", "Récompense : +10 éco-crédits", True),
        ("Option A : Bac jaune / Point de tri", "Triée puis revendue aux recycleurs locaux", "Recommandé ✓", False),
        ("Option B : Dans le caniveau", "Provoque des inondations en saison des pluies", "À éviter ✗", False),
    ], "Valider ma réponse →"),
    (44, "Mon Impact Écologique Personnel", "BILAN MRV CITOYEN", "Mon empreinte positive", [
        ("Déchets détournés (6 mois)", "Total pesé via vos dépôts & signalements", "84 kg valorisés", True),
        ("CO₂ évité vérifié", "Équivalent à 4 arbres plantés", "141 kg CO₂e évités", False),
        ("Statut Ambassadeur", "Niveau 3 — Gardien de Melen", "Badge officiel débloqué", False),
    ], "Partager mon badge d'impact →"),
    (45, "Signaler un caniveau bouché", "PRÉVENTION INONDATIONS", "Alerte Caniveau / Pluie", [
        ("Priorité Saison des Pluies", "Signalement transmis à HYSACAM & la Mairie", "Traitement prioritaire < 4h", True),
        ("Localisation GPS précise", "Carrefour Melen — descente Polytechnique", "3.8612, 11.5004", False),
        ("Photo requise (< 200 Ko)", "Permet d'évaluer le volume de plastiques bloqués", "Prêt à envoyer (3G)", False),
    ], "Envoyer l'alerte prioritaire →"),
    (46, "Calendrier des collectes spéciales", "ENCOMBRANTS & E-DÉCHETS", "Collectes spéciales", [
        ("Samedi 14 déc. · E-Déchets", "Téléphones HS, câbles, batteries usagées", "Point Melen · 08h–14h", True),
        ("Samedi 21 déc. · Verre & Bouteilles", "Collecte dédiée verre propre", "Biyem-Assi · 08h–14h", False),
        ("Rappel automatique", "Notification push + SMS la veille", "Activé ✓", False),
    ], "Ajouter à mon agenda →"),
    (47, "Repli USSD *123# (Sans Internet)", "ACCESSIBILITÉ UNIVERSELLE", "Utiliser sans forfait data", [
        ("Pas de connexion 3G/4G ?", "Les alertes app nécessitent Internet, mais le service USSD marche partout !", "Composez *123# gratuitement", True),
        ("Fonctions disponibles en USSD", "Signaler un bac, voir horaires, consulter éco-crédits", "MTN · Orange · Camtel", False),
        ("Synchronisation automatique", "Votre compte est lié à votre numéro de téléphone", "Historique unifié", False),
    ], "Composer *123# maintenant →"),
    (48, "Mes Badges & Récompenses", "GAMIFICATION VILLES PROPRES", "Collection de badges", [
        ("Premier Signalement ✓", "Débloqué le 12 nov. 2026", "+15 éco-crédits", True),
        ("Trieur Régulier (5 dépôts) ✓", "Débloqué le 01 déc. 2026", "+50 éco-crédits", False),
        ("Champion Melen (100 kg)", "Progression : 84 / 100 kg", "Bientôt débloqué !", False),
    ], "Voir les récompenses partenaires →"),
    (49, "Boutique Partenaires Locaux", "ÉCO-CRÉDITS UTILES", "Dépenser mes éco-crédits", [
        ("Bon d'achat Supermarché", "Valable chez Santa Lucia / Dovv / Mahima", "1 000 FCFA (200 crédits)", True),
        ("Recharge Data 1 Go", "MTN / Orange / Camtel instantané", "500 FCFA (100 crédits)", False),
        ("Kit 3 bacs domestiques", "Pour trier facilement à la maison", "300 crédits", False),
    ], "Choisir une récompense →"),
    (50, "Demande d'enlèvement à domicile", "COMMERCES & GRANDS FOYERS", "Collecte sur demande", [
        ("Minimum requis : 20 kg triés", "Idéal pour boutiques, restaurants et résidences", "Enlèvement gratuit", True),
        ("Créneau souhaité", "Demain matin : 08h00 – 11h00", "Agent trieur dédié", False),
        ("Paiement du lot sur place", "Pesée digitale devant vous + MoMo/OM", "Transparence 100 %", False),
    ], "Confirmer le passage agent →"),
    (51, "Mes paramètres de confidentialité", "LOI CAMEROUNAISE N° 2024/017", "Protection des données", [
        ("Consentement géolocalisation", "Utilisé uniquement lors d'un signalement", "Actif · Modifiable", True),
        ("Export de mes données", "Téléchargez l'ensemble de votre historique", "Format JSON / PDF", False),
        ("Droit à l'effacement", "Suppression complète de votre compte sous 48h", "Conforme Loi 2024/017", False),
    ], "Enregistrer mes préférences →"),
    (52, "Choisir la langue (FR / EN)", "BILINGUISME NATIF CAMEROUN", "Langue de l'interface", [
        ("Français (Actif)", "Interface, alertes SMS et guides en français", "Sélectionné ✓", True),
        ("English", "Full English interface, alerts & sorting guides", "Disponible 1 clic", False),
        ("Devise affichée", "FCFA (XAF) — adaptable EUR / USD", "Auto-détectée", False),
    ], "Appliquer la langue →"),
    (53, "Évaluer une intervention HYSACAM", "QUALITÉ DE SERVICE", "Notez l'intervention", [
        ("Signalement #EC-0248 résolu", "Photo avant / après validée par HYSACAM", "Résolu en 2h 45", True),
        ("Votre note de satisfaction", "★★★★★  5 / 5 — Très satisfait", "Commentaire optionnel", False),
        ("Bonus retour citoyen", "Votre avis améliore la propreté du quartier", "+5 éco-crédits offerts", False),
    ], "Envoyer mon évaluation →"),
    (54, "Preuve photo Avant / Après", "TRANSPARENCE VILLES PROPRES", "Intervention #EC-0248", [
        ("Avant (08h15 · Votre photo)", "Dépôt sauvage face au Marché Melen", "65 kg estimés", False),
        ("Après (11h00 · Photo Agent)", "Zone triée, collectée et balayée ✓", "42 kg valorisés · 23 kg résiduel", True),
        ("Équipe intervenante", "Tournée T-012 · HYSACAM Yaoundé III", "Certifié GPS", False),
    ], "Fermer & Partager →"),
    (55, "Chat Support & FAQ Rapide", "ASSISTANCE CITOYEN", "Besoin d'aide ?", [
        ("Questions fréquentes", "Comment gagner des crédits ? Comment utiliser CoMaps ?", "Réponses instantanées", True),
        ("Contacter le support", "Réponse en moins de 2h (FR / EN)", "WhatsApp / Chat intégré", False),
        ("Numéro vert propreté", "Appel gratuit 24h/24", "8000", False),
    ], "Démarrer une discussion →"),
    (56, "Alertes & Actualités Mairie", "INFORMATIONS OFFICIELLES CUY", "Fil d'actualités locales", [
        ("Opération « Yaoundé Propre »", "Grande journée citoyenne samedi 14 déc. à Melen", "S'inscrire (+30 crédits)", True),
        ("Nouveau point de tri ouvert", "Point pilote Campus UY1 désormais actif", "Voir sur la carte 3D", False),
        ("Bilan mensuel arrondissement", "4,8 tonnes recyclées ce mois-ci !", "Lire le rapport", False),
    ], "Voir toutes les actualités →"),
    (57, "Mon Portefeuille Mobile Money", "COMPTES LIÉS SÉCURISÉS", "Comptes de paiement", [
        ("MTN Mobile Money (Principal)", "+237 677 12 34 56 · Vérifié ✓", "Actif pour retraits", True),
        ("Orange Money", "Non lié — Ajouter un compte", "Optionnel", False),
        ("Sécurité PIN", "Code requis avant chaque retrait", "Protégé ✓", False),
    ], "+ Ajouter un compte paiement"),
    (58, "Signaler un problème sur l'app", "QUALITÉ PRODUIT", "Signaler un bug", [
        ("Type de souci", "Carte · Photo · Connexion · Éco-crédits", "Diagnostic automatique", True),
        ("Poids de l'application", "11,4 Mo installés · Cache optimisé", "Android 7+ compatible", False),
        ("Consommation data", "1,2 Mo / session moyenne (3G)", "Ultra-sobre ✓", False),
    ], "Envoyer le rapport technique →"),
    (59, "État de synchronisation des brouillons", "RÉSILIENCE RÉSEAU 3G", "File de synchronisation", [
        ("Connexion active (3G MTN)", "Tous vos signalements sont synchronisés ✓", "0 élément en attente", True),
        ("Note technique", "Une connexion est requise pour envoyer une alerte en temps réel", "Repli USSD *123# dispo", False),
        ("Dernière synchro", "Aujourd'hui à 09h40", "Succès", False),
    ], "Forcer la synchronisation →"),
    (60, "À propos d'Éco-Responsable", "KERNEL FORGE · ECOSKILLS 2027", "Notre mission circulaire", [
        ("Version 1.0 Pilote Yaoundé", "Développée par le collectif Kernel Forge (UY1)", "Open & Modulaire", True),
        ("Cartographie & GPS", "OpenStreetMap + CoMaps (Apache 2.0)", "0 traçage publicitaire", False),
        ("Partenariat local", "Conçu pour appuyer HYSACAM & les communes", "Cameroun → Afrique → Monde", False),
    ], "Retour à l'accueil →"),
]

# ---------------------------------------------------------------------------
# 3. MOBILE AGENT HYSACAM : +43 nouveaux écrans (18 -> 60)
# ---------------------------------------------------------------------------
MOB_AGT_NEW = [
    (18, "Mes primes & revenus (Trieur)", "EMPLOI FORMEL · RÉMUNÉRATION TRAÇABLE", "Mes primes du mois", [
        ("Total cumulé (Décembre 2026)", "Salaire de base formel + primes au kg trié", "87 500 FCFA (+22 500 F)", True),
        ("Volumes validés MRV", "PET 310 kg · Alu 45 kg · Carton 190 kg", "545 kg valorisés", False),
        ("Versement sécurisé", "Virement mensuel + avance MoMo", "Fiche de paie PDF", False),
    ], "Télécharger mon relevé de primes →"),
    (19, "Navigation Camion CoMaps", "TOURNÉE HYSACAM T-012 · -25 % KM", "Guidage Camion CoMaps", [
        ("Prochain arrêt : Marché Melen", "GPS 3.8732, 11.5082 · ETA 11 min", "65 kg triés prêts", True),
        ("Suite tournée optimisée", "4. Rue de la Poste → 5. Unité valorisation", "Économie : 4,2 km", False),
        ("Navigation 100 % hors ligne", "Protocole cm://route?type=vehicle", "CoMaps Apache 2.0", False),
    ], "🚛 Démarrer guidage CoMaps (Camion)"),
    (20, "Check-list EPI & Sécurité matin", "SÉCURITÉ AU TRAVAIL", "Vérification EPI avant poste", [
        ("Gants anti-coupure & Bottes", "Contrôle visuel obligatoire avant tri", "Vérifié ✓", True),
        ("Gilet haute visibilité & Masque", "Visibilité circulation & protection poussière", "Vérifié ✓", False),
        ("Balance digitale & Smartphone", "Batterie 96 % · Balance #B-04 calibrée", "Prêt pour la tournée", False),
    ], "Valider ma prise de poste →"),
    (21, "Pesée détaillée — Plastique PET", "SAISIE MRV AU POINT DE COLLECTE", "Pesée Plastique PET", [
        ("Point pilote : Marché Melen", "Balance connectée / saisie manuelle vérifiée", "Poids mesuré : 48,5 kg", True),
        ("Qualité du lot (Grade)", "Grade A : bouteilles vidées, propres, triées", "Prime : +1 455 FCFA", False),
        ("Photo obligatoire du lot", "Photo compressée + horodatage GPS", "Photo validée ✓", False),
    ], "Enregistrer le lot PET →"),
    (22, "Pesée détaillée — Aluminium & Métaux", "SAISIE MRV AU POINT DE COLLECTE", "Pesée Aluminium / Ferraille", [
        ("Fraction : Canettes Aluminium", "Très forte valeur marchande locale", "Poids mesuré : 14,2 kg", True),
        ("Destination recommandée", "Unité interne HYSACAM / ALUCAM / Marketplace", "Prime : +852 FCFA", False),
        ("Photo & scellé sac", "Sac #SAC-ALU-19 scellé", "Prêt enlèvement", False),
    ], "Enregistrer le lot Aluminium →"),
    (23, "Pesée détaillée — Carton & Papier", "SAISIE MRV AU POINT DE COLLECTE", "Pesée Carton propre", [
        ("Fraction : Carton sec plié", "Protégé de l'humidité sous bâche", "Poids mesuré : 36,0 kg", True),
        ("Qualité du lot", "Sec, sans déchets alimentaires", "Prime : +540 FCFA", False),
        ("Photo obligatoire", "Horodatée GPS", "Validée ✓", False),
    ], "Enregistrer le lot Carton →"),
    (24, "Pesée détaillée — Verre", "SAISIE MRV AU POINT DE COLLECTE", "Pesée Verre / Bouteilles", [
        ("Fraction : Bouteilles verre intactes", "Caisses dédiées anti-casse", "Poids mesuré : 28,0 kg", True),
        ("Consigne sécurité", "Manipulation avec gants renforcés obligatoire", "OK ✓", False),
        ("Destination", "Réemploi local / verrerie", "Lot enregistré", False),
    ], "Enregistrer le lot Verre →"),
    (25, "Validation achat B2C citoyen", "ACCUEIL CITOYEN AU POINT", "Valider lot citoyen #B2C-109", [
        ("Citoyen : Marie N. (Melen)", "Déclaration : ~18 kg Plastique PET", "Pesé réel : 18,4 kg", True),
        ("Montant à déclencher", "Tarif barème : 300 FCFA/kg", "5 520 FCFA (MTN MoMo)", False),
        ("Déclenchement Escrow", "Paiement instantané sur le compte du citoyen", "Zéro cash manipulé ✓", False),
    ], "Valider pesée & déclencher paiement →"),
    (26, "Photo Preuve Avant / Après", "CONTRÔLE PROPRETÉ", "Documenter le nettoyage", [
        ("Photo AVANT intervention", "Prise à 08h20 lors de l'arrivée", "Enregistrée ✓", False),
        ("Photo APRÈS nettoyage", "Zone balayée, bacs dégagés, sacs triés", "Prise à 08h55 ✓", True),
        ("Envoi Back-Office & Mairie", "Clôture automatique du ticket #EC-0248", "Preuve GPS certifiée", False),
    ], "Clôturer le signalement →"),
    (27, "Réception nouveau signalement urgent", "ALERTE TEMPS RÉEL (3G)", "Nouvelle alerte proche !", [
        ("Alerte #EC-0252 · Carrefour Melen", "Bac plein signalé il y a 4 min (à 400 m)", "Priorité Haute", True),
        ("Source : App Citoyen + USSD", "2 signalements regroupés sur le même point", "Intégré à T-012", False),
        ("Guidage immédiat", "Ouvrir directement dans CoMaps", "ETA : 5 min", False),
    ], "Accepter & Naviguer (CoMaps) →"),
    (28, "Carte 3D de ma tournée T-012", "OPENSTREETMAP 3D + COMAPS", "Vue globale tournée", [
        ("5 arrêts planifiés · 18,4 km", "Optimisation -25 % km vs. itinéraire fixe", "2 faits · 3 restants", True),
        ("Tonnage cumulé bord camion", "112 kg triés + 1,4 t résiduel", "Capacité benne : 45 %", False),
        ("Mode guidage", "Basculer vers CoMaps GPS hors ligne", "1 clic", False),
    ], "Ouvrir l'itinéraire CoMaps →"),
    (29, "Décharge Nkolfoulou — Pesée résiduel", "TRAÇABILITÉ ENFOUISSEMENT", "Dépôt fraction ultime", [
        ("Camion #CAM-07 · Tournée T-012", "Fraction non-recyclable uniquement", "1,42 tonne pesée", True),
        ("Taux de détournement tournée", "18 % détournés vers le recyclage !", "Économie enfouissement", False),
        ("Ticket pont-bascule", "Photo du bon de pesée scannée", "Synchronisé MRV", False),
    ], "Valider le dépôt résiduel →"),
    (30, "Dépôt Unité de Valorisation HYSACAM", "MODÈLE OPÉRATEUR-GROSSISTE", "Livraison lots triés", [
        ("Centre de tri & compactage", "Livraison des 4 lots triés de la tournée", "126,7 kg propres", True),
        ("Contrôle qualité réception", "Chef d'entrepôt : Jean-Paul K.", "Signature QR validée ✓", False),
        ("Mise en ligne Marketplace", "Lots prêts à la vente B2B / valorisation", "Bordereau #BD-089", False),
    ], "Confirmer la remise entrepôt →"),
    (31, "Remise directe à un recycleur (B2B)", "ENLÈVEMENT MARKETPLACE", "Remise lot #LOT-402", [
        ("Acheteur : NAMé Recycling (démo)", "Lot : 250 kg Plastique PET · 75 000 FCFA", "Code retrait : #NAM-881", True),
        ("Vérification physique", "Acheteur scanne le QR de validation", "Libère l'Escrow", False),
        ("Certificat CO₂", "Généré automatiquement pour l'acheteur", "420 kg CO₂e", False),
    ], "Scanner QR Acheteur →"),
    (32, "Check-list Camion / Carburant", "GESTION FLOTTE HYSACAM", "Relevé kilométrique & Diesel", [
        ("Camion #CAM-07 (Immat. CE-482-AA)", "Kilométrage départ : 142 310 km", "Arrivée : 142 328 km", True),
        ("Distance tournée : 18,4 km", "Économie mesurée : -6,1 km vs. baseline M0", "~2,4 L diesel économisés", False),
        ("État mécanique", "Pneus, freins, benne hydraulique", "RAS — Bon état ✓", False),
    ], "Enregistrer le relevé camion →"),
    (33, "Signaler panne mécanique camion", "URGENCE FLOTTE", "Déclarer une panne", [
        ("Véhicule : #CAM-07", "Position GPS transmise au garage HYSACAM", "3.8641, 11.5052", True),
        ("Type de panne", "Hydraulique benne · Crevaison · Moteur", "Photo ajoutée", False),
        ("Réaffectation tournée", "Les 2 points restants basculent sur #CAM-09", "Continuité assurée", False),
    ], "Envoyer l'alerte atelier →"),
    (34, "Demande de réapprovisionnement EPI", "LOGISTIQUE TERRAIN", "Commander matériel", [
        ("Stock Point Melen", "Gants (2 paires), Sacs de tri (15), Masques", "Stock faible", True),
        ("Besoin demandé", "10 paires gants + 50 grands sacs PET", "Livraison prochaine benne", False),
        ("Validation superviseur", "Notification immédiate Back-Office", "En attente", False),
    ], "Envoyer la demande matériel →"),
    (35, "Passation d'équipe (Relève)", "CONTINUITÉ POSTE TRI", "Passation de service", [
        ("Agent sortant : Paul M. (07h–13h)", "48 kg PET + 14 kg Alu déjà triés & scellés", "Stock vérifié ✓", True),
        ("Agent entrant : Samuel T. (13h–19h)", "Signature numérique + prise en charge matériel", "Balance & téléphone OK", False),
        ("Horodatage", "Passation tracée au Back-Office", "13h00 précises", False),
    ], "Confirmer la passation →"),
    (36, "Alerte déchet dangereux détecté", "PROTOCOLE SÉCURITÉ", "Déchet dangereux / Médical", [
        ("NE PAS MANIPULER SANS ÉQUIPE SPÉCIALE", "Aiguilles, produits chimiques ou batteries endommagées", "Zone balisée", True),
        ("Photo & GPS transmis", "Alerte immédiate superviseur HYSACAM + MINEPDED", "Priorité Critique", False),
        ("Consigne", "Maintenir les citoyens à distance", "Intervention dédiée", False),
    ], "Déclencher protocole urgence →"),
    (37, "Mon planning de la semaine", "GESTION RH TERRAIN", "Planning Hebdomadaire", [
        ("Lun · Mer · Ven (07h–14h)", "Point pilote Marché Melen — Tri & pesée", "Confirmé ✓", True),
        ("Mar · Jeu (08h–15h)", "Point Campus UY1 — Collecte & B2C", "Confirmé ✓", False),
        ("Samedi (08h–12h)", "Collecte spéciale E-Déchets", "Prime week-end", False),
    ], "Demander un échange de créneau →"),
    (38, "Formation continue & Bonnes pratiques", "MONTÉE EN COMPÉTENCE", "Modules de formation", [
        ("Module 1 : Reconnaître PET vs PEHD ✓", "Vidéo 3 min + quiz validé", "Certifié ✓", True),
        ("Module 2 : Utilisation Balance & MRV ✓", "Pesée fiable sans erreur", "Certifié ✓", False),
        ("Module 3 : Sécurité & Gestes postures", "En cours (2 min restantes)", "Continuer →", False),
    ], "Reprendre la formation →"),
    (39, "Messagerie Superviseur HYSACAM", "COMMUNICATION DIRECTE", "Chat Opérations", [
        ("Superviseur Zone Yaoundé III", "« Bonjour Paul, passez au Carrefour Melen avant 11h »", "Reçu à 08h42", True),
        ("Votre réponse rapide", "« Bien reçu chef, j'y suis dans 15 min »", "Envoyé ✓", False),
        ("Appels vocaux d'urgence", "Ligne directe dispatching HYSACAM", "1 clic", False),
    ], "Envoyer un message →"),
    (40, "Scan QR Code Bac Public", "INVENTAIRE BACS", "Identifier un bac HYSACAM", [
        ("Bac #BAC-YDE3-014 identifié", "Localisation : Face Marché Melen", "Capacité : 660 L", True),
        ("État de remplissage", "90 % — Plein · Prêt collecte", "Dernier vidage : hier", False),
        ("État physique", "Bon état · Couvercle fonctionnel", "RAS ✓", False),
    ], "Mettre à jour le statut du bac →"),
    (41, "Détail d'un bordereau numérique", "TRAÇABILITÉ MRV", "Bordereau #BD-2027-089", [
        ("Date & Lieu", "08 déc. 2026 · Point pilote Melen", "Agent HYS-042", True),
        ("Détail pesées", "PET 48,5 kg · Alu 14,2 kg · Carton 36 kg", "Total : 98,7 kg", False),
        ("Hash & Signature", "Signé numériquement · Synchronisé PostGIS", "Valide ✓", False),
    ], "Partager / Imprimer bordereau →"),
    (42, "Statistiques de performance agent", "SUIVI OBJECTIFS", "Mes performances (30 j)", [
        ("Tonnage trié ce mois", "545 kg valorisés (Objectif : 500 kg)", "109 % atteint 🏆", True),
        ("Taux de pureté des lots", "96,5 % acceptés sans décote", "Qualité Excellence", False),
        ("Ponctualité tournées", "22 / 22 pointages à l'heure", "100 % ✓", False),
    ], "Voir mon classement équipe →"),
    (43, "Reçu de paiement salaire & primes", "BULLETIN NUMÉRIQUE", "Reçu Décembre 2026", [
        ("Salaire de base formel", "Contrat opérateur HYSACAM", "65 000 FCFA", False),
        ("Primes au volume trié (545 kg)", "PET + Alu + Carton validés", "+22 500 FCFA", True),
        ("Net payé", "Versé par virement / MTN MoMo", "87 500 FCFA ✓", True),
    ], "Télécharger le reçu PDF →"),
    (44, "Réception lot Surplus Chantier BTP", "MODULE BTP TERRAIN", "Enlèvement Chantier Bastos", [
        ("Chantier : Résidence Bastos", "120 palettes bois + 400 kg chutes acier", "Inventaire vérifié", True),
        ("Camion retour à vide", "Mutualisation logistique inverse", "0 km à vide !", False),
        ("Signature chef de chantier", "QR code validé sur place", "Bordereau BTP créé", False),
    ], "Valider l'enlèvement chantier →"),
    (45, "Inventaire stock au point de tri", "GESTION STOCK LOCAL", "Stock actuel Point Melen", [
        ("Sacs PET prêts", "4 sacs scellés · 110 kg au total", "Enlèvement requis", True),
        ("Sacs Aluminium prêts", "2 sacs scellés · 28 kg au total", "Enlèvement requis", False),
        ("Bottes Carton", "5 bottes sèches · 95 kg", "Stock OK", False),
    ], "Demander passage camion valorisation →"),
    (46, "Alerte capacité benne atteinte", "OPTIMISATION FLOTTE", "Benne pleine à 95 %", [
        ("Camion #CAM-07 presque plein", "Redirection automatique vers décharge / entrepôt", "Calcul optimal", True),
        ("Points restants (2)", "Transférés automatiquement au camion #CAM-09", "Zéro retard", False),
        ("Guidage CoMaps", "Itinéraire direct vers entrepôt", "14 min", False),
    ], "Lancer itinéraire retour CoMaps →"),
    (47, "Mode économie batterie & data", "SOBRIÉTÉ TERRAIN", "Optimisation Terminal", [
        ("Compression photo auto", "Photos réduites à < 180 Ko avant envoi 3G", "Activé ✓", True),
        ("Consommation aujourd'hui", "1,4 Mo utilisés sur toute la matinée", "Ultra-sobre", False),
        ("Batterie restante", "74 % — Autonomie estimée : 9h", "Mode terrain actif", False),
    ], "Fermer les réglages →"),
    (48, "Déclaration absence / congé", "GESTION RH AGENT", "Signaler une indisponibilité", [
        ("Date souhaitée", "Vendredi 12 décembre 2026", "Journée complète", True),
        ("Motif", "Rendez-vous médical / Familial", "Justificatif optionnel", False),
        ("Remplacement automatique", "Superviseur notifié pour réaffecter le poste", "Sous 24h", False),
    ], "Soumettre la demande →"),
    (49, "Guide d'urgence premiers secours", "SANTÉ & SÉCURITÉ", "Conduite en cas d'accident", [
        ("Coupure / Blessure", "Laver, désinfecter (trousse camion) et prévenir chef", "Numéro urgence : 119", True),
        ("Contact produit chimique", "Rincer abondamment à l'eau claire 15 min", "Ne pas frotter", False),
        ("Assistance HYSACAM", "Appel direct médecin / responsable HSE", "1 clic", False),
    ], "Appeler le responsable HSE →"),
    (50, "Vérification qualité lot avant vente", "CONTRÔLE QUALITÉ", "Contrôle Grade A", [
        ("Absence d'humidité / boue", "Vérifié visuellement", "Conforme ✓", True),
        ("Tri mono-matière strict", "Aucun mélange plastique/verre/organique", "Conforme ✓", False),
        ("Étiquette QR apposée", "Code #LOT-YDE-409 collé sur le sac", "Prêt Marketplace", False),
    ], "Certifier le lot Grade A →"),
    (51, "Remise kits sacs aux citoyens", "DISTRIBUTION TERRAIN", "Valider retrait #SAC-4492", [
        ("Citoyen : Marie N. (USSD / App)", "Commande : 1 kit de 3 sacs de pré-tri", "100 éco-crédits payés", True),
        ("Vérification code", "Code #SAC-4492 valide ✓", "Stock point : 18 kits", False),
        ("Confirmation", "Décrémente automatiquement le stock local", "Traçable", False),
    ], "Confirmer la remise du kit →"),
    (52, "Récapitulatif hebdomadaire tournées", "BILAN SEMAINE AGENT", "Semaine 49 — Bilan", [
        ("5 tournées complétées", "25 points traités · 0 incident majeur", "100 % complété ✓", True),
        ("Total matières triées", "184 kg PET · 38 kg Alu · 115 kg Carton", "337 kg valorisés", False),
        ("Prime semaine estimée", "Calculée automatiquement sur pesées validées", "+11 400 FCFA", False),
    ], "Voir le détail par jour →"),
    (53, "Notifications & Consignes du jour", "BRIEFING MATIN HYSACAM", "Consignes Yaoundé III", [
        ("Priorité Marché Mokolo", "Forte affluence prévue — prévoir 20 sacs supplémentaires", "Note superviseur", True),
        ("Nouvelle grille prime Alu", "Prime aluminium passée à 60 FCFA/kg !", "Effectif aujourd'hui", False),
        ("Météo", "Pluie légère prévue vers 16h — protéger cartons", "Vigilance", False),
    ], "Marquer tout comme lu →"),
    (54, "Connexion par badge QR Agent", "ACCÈS RAPIDE TERRAIN", "Scan Badge HYSACAM", [
        ("Authentification rapide", "Scannez votre badge plastifié HYSACAM", "Sans saisir d'email", True),
        ("Code PIN 4 chiffres", "Validation sécurisée de votre session", "Durée : 12h", False),
        ("Terminal partagé", "Déconnexion automatique en fin de poste", "Sécurisé ✓", False),
    ], "Scanner mon badge agent →"),
    (55, "Aide & Dépannage Balance Digitale", "SUPPORT MATÉRIEL", "Étalonnage Balance", [
        ("Mise à zéro (Tare)", "Appuyer sur TARE avec le sac vide avant pesée", "Précision ±50 g", True),
        ("Pile / Batterie faible", "Remplacer piles AA (stock superviseur)", "Indicateur OK", False),
        ("Balance HS ?", "Déclarer remplacement + utiliser mode estimation", "Support rapide", False),
    ], "Signaler un souci matériel →"),
    (56, "Carte des points d'eau & repos", "CONFORT AGENTS TERRAIN", "Points d'appui Zone III", [
        ("Base HYSACAM Melen", "Eau potable, sanitaires, local EPI & recharge", "À 600 m", True),
        ("Point partenaire Campus UY1", "Point d'eau & abri pluie", "À 350 m", False),
        ("Guidage", "Ouvrir l'itinéraire dans CoMaps", "1 clic", False),
    ], "Voir sur la carte →"),
    (57, "Journal des incidents résolus", "SUIVI HSE", "Mes incidents déclarés", [
        ("#INC-22 · Route bloquée Mokolo", "Déviation validée · Résolu en 25 min", "Clôturé ✓", True),
        ("#INC-18 · Sacs épuisés Melen", "Réapprovisionné le lendemain matin", "Clôturé ✓", False),
        ("Temps moyen réponse", "Moins de 30 min par le dispatching", "Efficace", False),
    ], "+ Déclarer un nouvel incident"),
    (58, "Paramètres langue & notifications", "PRÉFÉRENCES AGENT", "Réglages Agent", [
        ("Langue", "Français / English", "Français actif", True),
        ("Alertes sonores urgentes", "Sonnerie distincte pour dépôt prioritaire", "Activé ✓", False),
        ("Application GPS par défaut", "CoMaps (100 % hors ligne)", "Configuré ✓", False),
    ], "Enregistrer les réglages →"),
    (59, "Validation fin de journée (Superviseur)", "CLÔTURE POSTE", "Signature de fin de poste", [
        ("Récapitulatif journée", "98,7 kg triés · 5/5 points · 0 incident ouvert", "Complet ✓", True),
        ("Matériel restitué", "Smartphone + Balance #B-04 + Gilet", "Vérifié", False),
        ("Synchro finale", "Toutes les données transmises au Back-Office", "Succès ✓", False),
    ], "Clôturer ma journée →"),
    (60, "Confirmation fin de journée", "MERCI POUR VOTRE TRAVAIL", "Journée validée !", [
        ("Bravo Paul M. !", "Vous avez détourné 98,7 kg de déchets aujourd'hui", "+3 150 FCFA de prime", True),
        ("Prochaine prise de poste", "Demain à 07h00 — Point Marché Melen", "Rappel activé", False),
        ("Sécurité", "Session déconnectée proprement", "À demain !", False),
    ], "Retour à l'écran de connexion →"),
]

# ---------------------------------------------------------------------------
# 4. WEB MARKETPLACE & BTP : +24 nouveaux écrans (37 -> 60)
# ---------------------------------------------------------------------------
WEB_NEW = [
    (37, "Certificat d’impact CO₂ & MRV", "TRAÇABILITÉ ESG & MRV", "Certificat Officiel de Valorisation — Lot #ECO-2027-089",
     [("Matière valorisée", "250 kg PET", "Trié & pesé · Yaoundé"), ("CO₂ évité certifié", "420 kg CO₂e", "Facteur ADEME / GIEC"), ("Emploi soutenu", "3 agents", "Trieurs formels HYSACAM"), ("Statut Escrow", "Validé ✓", "Réception physique signée")],
     [("DÉTAILS AUDITABLES DU LOT (MRV)", "• Bordereau : BD-2027-089 · Point pilote Melen\n• Opérateur : HYSACAM · Balance digitale #B-04\n• Formule CO₂ : 250 kg × 1,68 = 420 kg CO₂e évités\n• Signature cryptographique & GPS vérifiés."),
      ("UTILISATION REPORTING ESG / REP", "Atteste le détournement de la décharge de Nkolfoulou.\nUtilisable pour rapports RSE/ESG (SABC, Eiffage), conformité REP et financements climatiques.")],
     "Télécharger le Certificat MRV (PDF signé) →"),
    (38, "Paiement International (CB / SEPA / Facture B2B)", "DUPLICABILITÉ MONDIALE", "Paiement Universel Multi-Devises (EUR / USD / XAF)",
     [("Montant TTC", "1 450,00 €", "Devise : EUR"), ("Commission", "4 %", "Incluse · Escrow"), ("Lot BTP Eiffage", "120 palettes", "Bois réemployable"), ("Conformité", "RGPD / UE", "Facture B2B 30j")],
     [("PASSERELLES PLUG-AND-PLAY PAR TERRITOIRE", "• Europe : Stripe/CB, Virement SEPA, Facturation B2B 30j, Apple/Google Pay.\n• Afrique : MTN MoMo, Orange Money, Wave, M-Pesa.\n• Asie (Vietnam) : QR Pay & Virement local."),
      ("COMMANDE REVERSE LOGISTICS CHANTIER", "• Retour camion mutualisé (0 km à vide)\n• Économie vs. neuf : -42 %\n• Certificat CO₂ (620 kg) émis automatiquement.")],
     "Valider le paiement sécurisé →"),
    (39, "Contrats d'approvisionnement récurrents (B2B)", "INDUSTRIELS & RECYCLEURS", "Abonnements Mensuels de Matières Triées",
     [("Volume engagé", "2 t / mois", "Plastique PET Grade A"), ("Prix garanti", "280 F/kg", "Contrat 6 mois"), ("Fournisseur", "HYSACAM", "Lots pesés & tracés"), ("Économie", "-35 %", "vs. matière vierge importée")],
     [("SÉCURISEZ VOTRE APPROVISIONNEMENT LOCAL", "Idéal pour NAMé Recycling, Plasticam, ALUCAM, PROMETAL et industriels locaux.\nRéservation prioritaire des lots triés chaque semaine sur Yaoundé et Douala."),
      ("GARANTIE QUALITÉ & ESCROW", "Contrôle pureté > 95 %, pesée digitale contradictoire et facturation mensuelle consolidée.")],
     "Configurer un contrat récurrent →"),
    (40, "Espace Entreprise BTP — Publier un surplus", "REVERSE LOGISTICS EIFFAGE", "Déclarer un Surplus de Chantier (2 minutes)",
     [("Chantier actif", "Bastos Nord", "Yaoundé / Douala"), ("Matériaux", "Bois · Acier", "Parpaings · Carrelage"), ("Économie benne", "-60 %", "Coût évacuation évité"), ("Délai matching", "< 24 h", "Chantiers receveurs")],
     [("FORMULAIRE RAPIDE CHEF DE CHANTIER", "• Catégorie : Maçonnerie, Métaux, Bois, Finitions, Toiture\n• Quantité, dimensions, état (Neuf / Bon état / Réutilisable)\n• Photos horodatées + créneau d'enlèvement chantier."),
      ("LOGISTIQUE INVERSE MUTUALISÉE", "Le système propose automatiquement un camion en retour à vide pour limiter les kilomètres et émissions CO₂.")],
     "Publier le surplus sur la Marketplace →"),
    (41, "Matching Logistique Inverse (Retours à vide)", "OPTIMISATION TRANSPORT BTP", "Planifier un Enlèvement Mutualisé",
     [("Trajet mutualisé", "Bastos → Mvan", "11,2 km"), ("Km à vide évités", "100 %", "Camion retour chantier"), ("Coût transport", "-45 %", "Partagé"), ("CO₂ transport évité", "18 kg", "Diesel économisé")],
     [("CAMIONS DISPONIBLES SUR VOTRE AXE", "• Camion plateau #BTP-14 : départ Bastos 14h00 → capacité libre 3,5 t\n• Camion benne #HYS-07 : retour zone industrielle 16h30."),
      ("GUIDAGE GPS COMAPS", "Envoi direct de l'itinéraire optimisé au chauffeur via CoMaps (hors ligne).")],
     "Réserver le transport mutualisé →"),
    (42, "Comparateur de prix matières (Barème local)", "TRANSPARENCE MARCHÉ", "Barème Indicatif des Matières Recyclables (Cameroun)",
     [("Plastique PET", "150–450 F", "par kg (trié/broyé)"), ("Aluminium", "400–800 F", "par kg (canettes)"), ("Ferraille", "100–200 F", "par kg"), ("Carton sec", "50–100 F", "par kg")],
     [("INDICE DE PRIX TRANSPARENT", "Mis à jour mensuellement selon la demande industrielle locale (Yaoundé & Douala).\nPermet aux opérateurs, recycleurs et citoyens d'échanger au juste prix."),
      ("HISTORIQUE & TENDANCES", "Suivi des cours matières secondaires vs. prix des matières vierges importées.")],
     "Télécharger la grille tarifaire →"),
    (43, "Gestion des litiges & Médiation Escrow", "CONFIANCE MARKETPLACE", "Centre de Résolution Sécurisé",
     [("Taux sans litige", "98,4 %", "Transactions validées"), ("Fonds protégés", "100 %", "Séquestre Escrow"), ("Délai arbitrage", "< 24 h", "Sur preuves photos"), ("Remboursement", "Automatique", "Si lot non conforme")],
     [("COMMENT FONCTIONNE LA PROTECTION ESCROW ?", "1. L'acheteur paie (MoMo/OM/CB) → fonds bloqués.\n2. Vérification physique & pesée à la réception.\n3. En cas d'écart de poids ou pureté, arbitrage rapide sur photos horodatées."),
      ("OUVRIR UN TICKET MÉDIATION", "Sélectionnez la commande, joignez la photo de pesée contradictoire et obtenez une résolution transparente.")],
     "Ouvrir une demande d'arbitrage →"),
    (44, "Factures & Comptabilité B2B", "ESPACE FINANCIER ENTREPRISE", "Mes Factures & Bordereaux Fiscaux",
     [("Achats trimestre", "2,4 M FCFA", "14 lots achetés"), ("Économie vs neuf", "890 k FCFA", "Gain marge brute"), ("Factures PDF", "14 / 14", "Conformes TVA"), ("Certificats CO₂", "3,8 t CO₂e", "Consolidés")],
     [("HISTORIQUE DES FACTURES TÉLÉCHARGEABLES", "• #FAC-2027-089 · 75 000 FCFA · 250 kg PET · Payée\n• #FAC-2027-074 · 456 000 FCFA · 1 200 Parpaings · Payée\n• #FAC-2027-061 · 60 000 FCFA · 100 kg Alu · Payée."),
      ("EXPORT COMPTABLE & ESG", "Export CSV / Excel pour votre logiciel comptable + synthèse RSE annuelle PDF.")],
     "Exporter tout le dossier comptable (ZIP) →"),
    (45, "Espace Sponsoring « Villes Propres » (RSE)", "MARQUES & GRANDES ENTREPRISES", "Parrainer un Quartier Propre (RSE / REP)",
     [("Quartiers ouverts", "7 arrond.", "Yaoundé & Douala"), ("Visibilité marque", "5 000+ hab.", "App + Panneaux tri"), ("Rapport MRV", "Mensuel", "Tonnes & emplois"), ("Conformité REP", "100 %", "Bouteilles PET/Alu")],
     [("POUR SABC, SOURCE DU PAYS, UCB, CARREFOUR, MTN...", "Co-financez des bacs de pré-tri, des kits EPI ou des défis « Quartier Propre » et recevez des certificats MRV vérifiés de vos tonnages récupérés."),
      ("SIMULATEUR D'IMPACT RSE", "1 M FCFA investi = ~15 tonnes PET collectées + 4 emplois jeunes soutenus.")],
     "Demander une proposition RSE sur-mesure →"),
    (46, "Offres SaaS B2G / B2B & Tarification", "MODÈLE ÉCONOMIQUE", "Nos Offres Plateforme (Villes, Opérateurs & BTP)",
     [("Pilote An 1 (Ydé)", "4,8 M FCFA", "Prototype clé en main"), ("SaaS Ville / An 2", "2–4 M / an", "Cloud + USSD + SLA"), ("Marketplace", "3 – 5 %", "Commission au succès"), ("Marque Blanche", "Sur devis", "Europe / Afrique / Asie")],
     [("OFFRE COLLECTIVITÉS & OPÉRATEURS (B2G)", "Back-office tournées, carte 3D, USSD/SMS, app agents trieurs, portail Mairie « Villes Propres » et audit MRV."),
      ("OFFRE ENTREPRISES BTP & INDUSTRIE (B2B)", "Inventaire surplus chantiers, Reverse Logistics, Escrow multi-devises et reporting ESG/REP.")],
     "Demander une démonstration personnalisée →"),
    (47, "Documentation API & Intégration ERP", "DÉVELOPPEURS & GRANDS COMPTES", "API REST Éco-Responsable & Webhooks",
     [("Format", "REST / JSON", "OpenAPI 3.1"), ("Connecteurs", "ERP · SAP", "MoMo · OM · Stripe"), ("Cartographie", "PostGIS", "OSM & CoMaps"), ("Disponibilité", "99,5 %", "Webhooks temps réel")],
     [("ENDPOINTS PRINCIPAUX", "• POST /api/v1/reports (Signalements App & USSD)\n• POST /api/v1/lots (Lots triés & surplus BTP)\n• GET /api/v1/mrv/impact (Indicateurs CO₂ & tonnages)\n• POST /api/v1/escrow/release (Validation réception)."),
      ("SÉCURITÉ & CONFORMITÉ", "Authentification OAuth2 / JWT, chiffrement TLS 1.3, RGPD & Loi camerounaise n° 2024/017.")],
     "Consulter la documentation Swagger →"),
    (48, "Annuaire des Recycleurs & Industriels Vérifiés", "ÉCOSYSTÈME LOCAL", "Acteurs Vérifiés de la Boucle Circulaire",
     [("Filière Plastique", "PET / PEHD", "Granulation & recyclage"), ("Filière Métaux", "Alu / Acier", "Sidérurgie locale"), ("Filière Carton", "Papier sec", "Emballages"), ("Filière BTP", "Chantiers", "Réemploi matériaux")],
     [("PROFILS VÉRIFIÉS (KYC ENTREPRISE)", "Chaque acheteur et recycleur présente son RCCM, son NIU et ses capacités de traitement pour garantir des transactions fiables."),
      ("ACTEURS CIBLES AU CAMEROUN", "Écosystème illustratif : HYSACAM, NAMé Recycling, SABC, Source du Pays, UCB, ALUCAM, PROMETAL, METAFRIQUE, Cimencam, Razel.")],
     "Inscrire mon entreprise dans l'annuaire →"),
    (49, "Messagerie Acheteur ↔ Opérateur HYSACAM", "NÉGOCIATION & LOGISTIQUE", "Messagerie Sécurisée par Lot", [
        ("Conversations actives", "3 lots", "Réponse < 1h"), ("Lot en cours", "#LOT-402", "250 kg PET"), ("Enlèvement", "Demain 10h", "Point Melen"), ("Traçabilité", "100 %", "Archivé Escrow")],
     [("FIL DE DISCUSSION LOT #LOT-402", "• Acheteur : « Bonjour, le lot de 250 kg PET est-il déjà compacté en balles ? »\n• Agent HYSACAM : « Oui, 5 balles de 50 kg pesées ce matin, prêtes au chargement. »"),
      ("PIÈCES JOINTES & RENDEZ-VOUS", "Partagez vos photos complémentaires et confirmez le créneau d'enlèvement en 1 clic.")],
     "Envoyer un message →"),
    (50, "Alertes personnalisées de nouveaux lots", "VEILLE MATIÈRES", "Configurer mes Alertes Matières",
     [("Alertes actives", "3 règles", "Email + SMS + Push"), ("Matière suivie", "PET & Alu", "Yaoundé & Douala"), ("Volume min.", "≥ 100 kg", "Grade A uniquement"), ("Fréquence", "Temps réel", "Dès publication")],
     [("NE MANQUEZ AUCUN LOT STRATÉGIQUE", "Recevez une alerte instantanée dès qu'HYSACAM ou un chantier BTP publie un lot correspondant à vos critères."),
      ("CRITÈRES FILTRABLES", "Ville, matière, quantité minimale, prix plafond et certification qualité.")],
     "Enregistrer mes alertes →"),
    (51, "Carte interactive des lots disponibles (3D)", "VISUALISATION GÉOGRAPHIQUE", "Carte 3D des Lots & Surplus BTP",
     [("Lots disponibles", "18 lots", "Yaoundé & environs"), ("Tonnage total", "14,2 tonnes", "Ménager + BTP"), ("Distance max", "15 km", "Optimisé CoMaps"), ("Mise à jour", "Temps réel", "Synchro PostGIS")],
     [("EXPLOREZ LES LOTS PAR PROXIMITÉ", "Visualisez sur la carte 3D OpenStreetMap l'emplacement exact des points de tri HYSACAM et des chantiers BTP ayant du surplus."),
      ("CALCUL D'ITINÉRAIRE INSTANTANÉ", "Estimez vos frais de transport avant de réserver et lancez le GPS dans CoMaps.")],
     "Ouvrir la Carte 3D plein écran →"),
    (52, "Portail Transparence & Impact Public", "DONNÉES OUVERTES MRV", "Tableau de Bord Public Éco-Responsable",
     [("Tonnage cumulé", "12,4 t", "Pilote Yaoundé"), ("CO₂ évité", "21,8 t", "Calcul ADEME/GIEC"), ("Emplois formels", "38 agents", "Trieurs & valorisation"), ("Dépôts résolus", "312", "Preuves photo")],
     [("TRANSPARENCE TOTALE ENVERS LES CITOYENS & BAILLEURS", "Toutes les données agrégées (anonymisées) sont consultables publiquement pour démontrer l'efficacité réelle du dispositif."),
      ("MÉTHODOLOGIE MRV OUVERTE", "Accès libre aux formules de calcul, facteurs d'émission et audits périodiques.")],
     "Télécharger le Rapport d'Impact Public →"),
    (53, "Vérification KYC Entreprise (Pièces)", "CONFORMITÉ B2B", "Vérification de mon Compte Entreprise",
     [("Statut KYC", "En cours", "Validation < 24h"), ("RCCM / NIU", "Uploadé ✓", "PDF vérifié"), ("Représentant", "Validé ✓", "CNI / Passeport"), ("Accès Escrow", "Débloqué", "Après validation")],
     [("POURQUOI LA VÉRIFICATION KYC ?", "Garantit que seuls des acheteurs, recycleurs et entreprises BTP légitimes opèrent sur la marketplace."),
      ("DOCUMENTS REQUIS", "Registre de commerce (RCCM), Numéro d'Identifiant Unique (NIU) et RIB / Compte Mobile Money entreprise.")],
     "Soumettre mes pièces KYC →"),
    (54, "Gestion multi-utilisateurs (Équipe B2B)", "COMPTES ENTREPRISE", "Rôles & Accès de mon Entreprise",
     [("Administrateur", "1 membre", "Achats & factures"), ("Acheteurs", "2 membres", "Réservation lots"), ("Chefs chantier", "3 membres", "Publication BTP"), ("Comptable", "1 membre", "Export PDF / TVA")],
     [("COLLABORATION SÉCURISÉE", "Donnez à vos chefs de chantier l'accès pour publier des surplus BTP pendant que votre service achats valide les paiements."),
      ("JOURNAL D'AUDIT", "Chaque action (publication, commande, validation) est horodatée par utilisateur.")],
     "+ Inviter un collaborateur →"),
    (55, "Évaluations & Avis Acheteurs / Vendeurs", "RÉPUTATION CONFIANCE", "Notes & Avis Vérifiés",
     [("Note HYSACAM", "4,9 / 5", "42 lots livrés"), ("Pureté moyenne", "96,5 %", "Grade A confirmé"), ("Ponctualité", "98 %", "Enlèvements à l'heure"), ("Avis vérifiés", "100 %", "Post-transaction")],
     [("DERNIERS AVIS SUR LOTS LIVRÉS", "• « Lot de 250 kg PET parfaitement trié et sec, pesée exacte. » — ★★★★★\n• « 1 200 parpaings neufs livrés en retour camion, -40 % d'économie ! » — ★★★★★"),
      ("FIABILITÉ GARANTIE", "Seuls les acheteurs ayant finalisé une transaction Escrow peuvent noter un lot.")],
     "Laisser un avis sur ma commande →"),
    (56, "Centre d'aide — Politique RGPD & Loi 2024/017", "CONFIDENTIALITÉ", "Protection des Données Personnelles",
     [("Cameroun", "Loi 2024/017", "100 % conforme"), ("Europe / UE", "RGPD", "Privacy-by-Design"), ("Hébergement", "Chiffré", "TLS 1.3 + AES-256"), ("Souveraineté", "Garantie", "Données opérateur")],
     [("NOS ENGAGEMENTS JURIDIQUES", "• Minimisation des données collectées\n• Aucune revente de données personnelles\n• Souveraineté totale des données de flotte pour HYSACAM et les collectivités."),
      ("EXERCER VOS DROITS", "Accès, rectification, portabilité ou suppression sous 48h ouvrées.")],
     "Télécharger la Charte Confidentialité →"),
    (57, "Page Partenaires Institutionnels & Bailleurs", "CO-FINANCEMENT VERT", "Espace Bailleurs & Institutions (AFD / GIZ / FEICOM)",
     [("Pilote An 1", "4,8 M FCFA", "Yaoundé · 5 points"), ("Scale An 2", "15–25 M", "Yaoundé + Douala"), ("Impact An 3", "2 500+ t", "2 500–3 750 emplois"), ("Audit MRV", "Inclus", "Données vérifiées")],
     [("UN PROJET PRÊT POUR LES FINANCEMENTS CLIMAT", "Traçabilité de bout en bout (pesée, GPS, emplois formels, CO₂ évité) répondant aux standards des bailleurs internationaux."),
      ("DOSSIER INSTITUTIONNEL COMPLET", "Accès direct au Cahier des Charges, à l'étude économique/emploi et au protocole MRV.")],
     "Télécharger le Dossier Bailleurs (PDF) →"),
    (58, "Page Concours EcoSkills Challenge 2027", "VITRINE INTERNATIONALE", "Éco-Responsable × EcoSkills Challenge 2027 (Eiffage)",
     [("ID Agorize", "68322", "Économie circulaire"), ("Équipe", "CM & VN", "5 talents UY1/HCMUT"), ("Démo MVP", "Live ✓", "3 parcours complets"), ("Vision", "3 ans", "CM → Afrique → Monde")],
     [("NOTRE CANDIDATURE INTERNATIONALE", "Version complète du projet soumise au Tech Challenge EcoSkills 2027 du Groupe Eiffage."),
      ("ACCÈS RAPIDE JURY", "Deck 14 slides unifié, Prototype interactif, Carte 3D Isométrique et Vidéo Teasing 1080p.")],
     "Ouvrir la Démo Interactive Jury →"),
    (59, "Mode Maintenance / Statut des Services", "FIABILITÉ PLATEFORME", "État des Services en Temps Réel",
     [("API Backend", "Opérationnel", "99,8 % uptime"), ("Passerelle USSD", "Opérationnel", "MTN · Orange · Camtel"), ("Paiements Escrow", "Opérationnel", "MoMo · OM · Stripe"), ("Cartes 3D OSM", "Opérationnel", "Latence < 180 ms")],
     [("SURVEILLANCE 24H/24", "Monitoring continu des serveurs, de la base PostGIS et des passerelles télécoms."),
      ("HISTORIQUE INCIDENTS", "Aucun incident critique au cours des 30 derniers jours.")],
     "S'abonner aux alertes statut →"),
    (60, "Confirmation de déconnexion sécurisée", "SÉCURITÉ COMPTE", "Vous êtes déconnecté en toute sécurité",
     [("Session", "Fermée ✓", "Token révoqué"), ("Commandes", "Sécurisées", "Escrow intact"), ("Alertes", "Actives", "Email & SMS"), ("Support", "24h/24", "Aide disponible")],
     [("MERCI D'ENTRER DANS LA BOUCLE", "Votre session entreprise a été fermée proprement. Vos lots et certificats MRV restent accessibles à tout moment."),
      ("RECONNEXION RAPIDE", "Accédez à votre espace entreprise ou explorez librement la marketplace publique.")],
     "Se reconnecter à mon espace →"),
]

# ---------------------------------------------------------------------------
# 5. DESKTOP BACK-OFFICE HYSACAM & MAIRIE : +37 nouveaux écrans (24 -> 60)
# ---------------------------------------------------------------------------
DESK_NEW = [
    (24, "Portail Mairie « Villes Propres »", "ESPACE COLLECTIVITÉS (CUY / CUD)", "Tableau de Bord Municipal « Villes Propres »",
     [("Dépôts sauvages", "-30 %", "Cible pilote 12 mois"), ("Délai résolution", "3 h 12", "Preuves avant/après"), ("Tonnage détourné", "12,4 t", "Allègement Nkolfoulou"), ("Caniveaux protégés", "18 zones", "Prévention inondations")],
     [("CLASSEMENT PROPRETÉ PAR QUARTIER", "• Melen / UY1 : 88/100 (+14 pts) · 420 citoyens\n• Avenue Kennedy : 85/100 (+7 pts)\n• Biyem-Assi : 82/100 (+9 pts)\n• Marché Mokolo : 74/100 (+11 pts)"),
      ("EXPORT BAILLEURS VERTS (AFD / GIZ / FEICOM)", "Export PDF/Excel certifié : points noirs résorbés, emplois jeunes créés, tonnages détournés et conformité Loi 2024/017.")],
     "Exporter le Rapport Municipal (PDF) →"),
    (25, "Unité de Valorisation & Revenus (Modèle Camtel)", "DIRECTION FINANCIÈRE HYSACAM", "Pilotage Financier : Économies Flotte + Recettes Recyclage",
     [("Coût Prototype An 1", "4,8 M FCFA", "0,032 % budget Yaoundé"), ("Économies km", "15–25 M", "Carburant & entretien"), ("Recettes Recyclage", "10–18 M", "Vente lots + unité"), ("Bénéfice Net An 1", "25–43 M", "Amorti en 3–6 mois")],
     [("MODÈLE OPÉRATEUR-GROSSISTE (ANALOGIE CAMTEL)", "1. Vente lots pré-triés aux recycleurs tiers (NAMé, Plasticam, ALUCAM, PROMETAL).\n2. Traitement/revente directe par HYSACAM.\nPrix indicatifs : PET 150–450 · Alu 400–800 · Ferraille 100–200 F/kg."),
      ("RÉSILIENCE TRÉSORERIE & EMPLOIS", "Réduit la dépendance aux arriérés publics (7,7–13 Mds FCFA) et autofinance les salaires des trieurs. An 2 Yaoundé : > 570 M FCFA/an.")],
     "Exporter le Bilan Financier & ROI →"),
    (26, "Gestion des Agents Trieurs & Paie Primes", "RH & EMPLOI FORMEL", "Suivi des Agents Trieurs & Calcul Automatique des Primes",
     [("Agents actifs", "24 agents", "10 points pilotes"), ("Tonnage mois", "4,8 t", "Pesé & validé MRV"), ("Masse primes", "192 k F", "Auto-calculée au kg"), ("Taux pureté", "96,5 %", "Qualité Grade A")],
     [("TABLEAU DE PAIE TRAÇABLE", "• Paul M. (Melen) : 545 kg → Salaire 65 000 + Prime 22 500 = 87 500 FCFA\n• Samuel T. (Mokolo) : 480 kg → Salaire 65 000 + Prime 19 200 = 84 200 FCFA\n• Export paie directe vers MTN MoMo / Virement bancaire."),
      ("DOTATION EPI & FORMATION", "Suivi des équipements fournis (gants, bottes, gilets) et certifications sécurité.")],
     "Valider & Déclencher les primes du mois →"),
    (27, "Suivi Carburant & Maintenance Flotte", "EXPLOITATION BENNES HYSACAM", "Optimisation Carburant Diesel & Entretien Parc",
     [("Km évités", "-25 %", "vs. baseline M0"), ("Diesel économisé", "1 420 L", "Ce mois (pilote)"), ("Économie brute", "1,18 M F", "Carburant seul"), ("Bennes actives", "5 / 5", "100 % disponibilité")],
     [("COMPARAISON TOURNÉES FIXES vs. OPTIMISÉES", "Suivi GPS des bennes : ratio km parcourus / tonne collectée en baisse continue.\nAlerte préventive vidange, freins et vérins hydrauliques."),
      ("IMPACT CO₂ FLOTTE", "1 420 L diesel × 2,68 kg CO₂e/L = 3,8 tonnes de CO₂ évitées rien que sur le carburant !")],
     "Télécharger le Rapport Flotte & Diesel →"),
    (28, "Carte 3D Isométrique Temps Réel (Dispatch)", "DISPATCHING OPENSTREETMAP 3D", "Centre de Contrôle 3D — Yaoundé",
     [("Points critiques", "4 alertes", "Temps réel 3G/USSD"), ("Bennes suivies", "5 camions", "Position GPS live"), ("Trieurs en poste", "12 agents", "Pointage actif"), ("Guidage", "CoMaps", "Envoi itinéraire 1 clic")],
     [("SUPERPOSITION COUCHE 3D", "Vue isométrique des dépôts sauvages, remplissage bacs, tracé des tournées et zones inondables."),
      ("AFFECTATION INSTANTANÉE", "Glisser-déposer d'un signalement vers le camion le plus proche → notification directe sur l'app Agent + CoMaps.")],
     "Ouvrir le Dispatching 3D plein écran →"),
    (29, "Gestion des Points de Collecte & Bacs QR", "INFRASTRUCTURE TERRAIN", "Inventaire des Points Pilotes & Bacs",
     [("Points pilotes", "10 zones", "Yaoundé III / VI"), ("Bacs déployés", "30 bacs", "Tri PET/Alu/Carton"), ("Taux remplissage", "68 %", "Moyenne temps réel"), ("Bacs à réparer", "1 bac", "Ticket atelier ouvert")],
     [("INVENTAIRE PAR QR CODE", "• #BAC-YDE3-014 (Marché Melen) · 90 % · 2 agents trieurs\n• #BAC-YDE3-008 (Campus UY1) · 65 % · 2 agents trieurs\n• #BAC-YDE6-003 (Biyem-Assi) · 40 % · Collecté."),
      ("NOUVEAU POINT PILOTE", "Ajout géolocalisé + génération automatique de la plaque QR bilingue FR/EN à imprimer.")],
     "+ Ajouter un point de collecte →"),
    (30, "Suivi Décharge de Nkolfoulou (Allègement)", "IMPACT ENVIRONNEMENTAL", "Suivi des Tonnages Détournés de Nkolfoulou",
     [("Résiduel enfoui", "82 %", "En baisse continue"), ("Détourné recyclage", "18 %", "Objectif An 2 : 30 %"), ("Rotations évitées", "14 trajets", "Ce mois"), ("Durée vie gagnée", "+18 %", "Projection 3 ans")],
     [("BILAN DES PESÉES PONT-BASCULE", "Rapprochement automatique entre le tonnage collecté en ville, le tonnage valorisé et la fraction ultime enfouie."),
      ("ARGUMENTAIRE COLLECTIVITÉS", "Preuve chiffrée pour la Communauté Urbaine de Yaoundé (CUY) et le MINEPDED.")],
     "Exporter le Bilan Nkolfoulou →"),
    (31, "Validation des Lots avant Marketplace", "CONTRÔLE QUALITÉ HYSACAM", "File d'Approbation des Lots Triés",
     [("Lots en attente", "4 lots", "Pesés ce matin"), ("Tonnage total", "610 kg", "PET · Alu · Carton"), ("Valeur estimée", "195 k F", "Prix marché local"), ("Taux validation", "97 %", "Grade A")],
     [("CONTRÔLE EN 1 CLIC", "• #LOT-409 : 250 kg PET (Melen) · Photos nettes · Balance #B-04 → [Approuver & Publier]\n• #LOT-410 : 100 kg Alu (Mokolo) · Grade A → [Approuver & Publier]."),
      ("TRAÇABILITÉ", "Chaque lot publié hérite automatiquement de son bordereau MRV et de son estimation CO₂.")],
     "Publier les 4 lots validés →"),
    (32, "Suivi Transactions Escrow & Recettes", "TRÉSORERIE MARKETPLACE", "Tableau des Ventes & Séquestres",
     [("Ventes du mois", "1,45 M F", "18 lots vendus"), ("Fonds en Escrow", "285 k F", "En attente enlèvement"), ("Fonds libérés", "1,16 M F", "Encaissés HYSACAM"), ("Commission platef.", "4 %", "Transparente")],
     [("JOURNAL DES ENCAISSEMENTS", "• NAMé Recycling (démo) : 75 000 FCFA · MTN MoMo · Libéré ✓\n• Unité Plasturgie : 140 000 FCFA · Virement · Libéré ✓\n• Chantier Bastos : 456 000 FCFA · Facture B2B · Escrow."),
      ("RAPPROCHEMENT BANCAIRE", "Export comptable automatique vers la direction financière HYSACAM.")],
     "Exporter le journal de trésorerie →"),
    (33, "Gestion des Acheteurs & Recycleurs B2B", "CRM INDUSTRIEL", "Portefeuille Acheteurs & Contrats",
     [("Acheteurs actifs", "14 PME", "KYC validé ✓"), ("Contrats récurrents", "4 actifs", "Volumes garantis"), ("Panier moyen", "185 k F", "Par commande"), ("Satisfaction", "4,9 / 5", "Notes vérifiées")],
     [("PRINCIPAUX DÉBOUCHÉS LOCAUX", "Suivi des volumes achetés par filière (Plastique PET/PEHD, Aluminium, Ferraille, Carton, BTP) et relance des contrats."),
      ("VALIDATION KYC", "Approuver les nouveaux acheteurs industriels sur vérification RCCM / NIU.")],
     "+ Ajouter un acheteur partenaire →"),
    (34, "Pilotage Module Réemploi BTP (Chantiers)", "REVERSE LOGISTICS BTP", "Supervision des Surplus de Chantiers",
     [("Chantiers actifs", "14 sites", "Yaoundé & Douala"), ("Références BTP", "128 lots", "Bois · Fer · Parpaings"), ("Valeur surplus", "4,2 M F", "En cours"), ("CO₂ BTP évité", "12 t", "Certificats ESG")],
     [("GESTION DES FLUX CHANTIERS", "Validation des inventaires chantiers, planification des camions en retour à vide et émission des certificats ESG pour constructeurs (Eiffage, Razel, Sogea-Satom)."),
      ("RENTABILITÉ B2B", "Forte marge complémentaire venant renforcer l'équilibre financier de la collecte ménagère.")],
     "Planifier un enlèvement chantier →"),
    (35, "Passerelle USSD / SMS — Monitoring", "TÉLÉCOMS CAMEROUN", "Supervision Flux USSD (*123#) & SMS",
     [("Sessions USSD / j", "142", "MTN · Orange · Camtel"), ("Signalements USSD", "38 %", "Du total citoyen"), ("SMS envoyés", "410 / j", "Confirmations & rappels"), ("Coût mensuel", "25 k F", "Budget maîtrisé")],
     [("INCLUSION SANS INTERNET", "Suivi en temps réel du trafic USSD par opérateur télécom, taux de complétion des menus et solde de crédits SMS."),
      ("QUALITÉ RÉSEAU", "Alerte automatique en cas de latence sur un agrégateur télécom.")],
     "Recharger les crédits SMS/USSD →"),
    (36, "Gestion des Campagnes « Villes Propres »", "COMMUNICATION & RSE", "Campagnes Citoyennes & Sponsors",
     [("Campagnes actives", "2 zones", "Melen & Biyem-Assi"), ("Sponsors RSE", "3 marques", "Co-financement"), ("Citoyens touchés", "5 200", "App + USSD + Terrain"), ("Impact propreté", "+14 pts", "Score quartier")],
     [("ANIMATION TERRITORIALE", "Création de défis mensuels entre quartiers/écoles, distribution de kits sacs et suivi de la visibilité offerte aux sponsors (SABC, Source du Pays, Carrefour)."),
      ("BILAN SPONSOR", "Génération automatique d'un rapport RSE chiffré pour chaque marque partenaire.")],
     "+ Lancer une nouvelle campagne →"),
    (37, "Audit MRV & Crédits Carbone (Vision 3 Ans)", "FINANCE CLIMAT", "Protocole MRV & Certification Carbone",
     [("CO₂ évité cumulé", "21,8 t", "Vérifié M1–M6"), ("Méthodologie", "ADEME/GIEC", "Auditable 100 %"), ("Preuves archivées", "1 240", "Pesées + GPS + Photos"), ("Potentiel An 3", "1 800 t", "Monétisation CO₂")],
     [("PISTE D'AUDIT COMPLÈTE", "Chaque tonne de CO₂ évitée est reliée à ses bordereaux de pesée, photos et relevés kilométriques GPS."),
      ("PRÉPARATION CRÉDITS CARBONE", "Export standardisé prêt pour les organismes certificateurs (Verra / Gold Standard) dès l'An 3.")],
     "Générer le Dossier d'Audit MRV →"),
    (38, "Gestion des Incidents Terrain & HSE", "SÉCURITÉ OPÉRATIONNELLE", "Suivi des Incidents & Sécurité",
     [("Incidents ouverts", "2 tickets", "1 mécanique · 1 accès"), ("Temps réponse", "24 min", "Moyenne dispatching"), ("Accidents graves", "0", "Objectif zéro accident"), ("Conformité EPI", "100 %", "Check-lists matin")],
     [("TRAITEMENT RAPIDE", "• #INC-25 : Accès bloqué Marché Mokolo → déviation validée\n• #INC-24 : Besoin 20 sacs PET Point UY1 → livraison 11h."),
      ("PRÉVENTION HSE", "Statistiques mensuelles sécurité et rappels de formation aux équipes.")],
     "Assigner une intervention HSE →"),
    (39, "Gestion des Stocks Matériel & EPI", "LOGISTIQUE INTERNE", "Inventaire Smartphones, Balances, Bacs & EPI",
     [("Smartphones", "5 / 5", "Actifs sur points"), ("Balances digitales", "5 / 5", "Calibrées ✓"), ("Kits EPI", "10 actifs", "4 en réserve"), ("Sacs de pré-tri", "180 u", "Seuil alerte : 50")],
     [("SUIVI DU MATÉRIEL PILOTE", "Affectation nominative de chaque terminal et balance, historique de maintenance et réapprovisionnement automatique."),
      ("COÛT MAÎTRISÉ", "Traçabilité complète du matériel financé sur le budget pilote An 1 (1,15 M FCFA).")],
     "+ Enregistrer une entrée de stock →"),
    (40, "Prévisions IA des Pics de Déchets (An 2)", "INTELLIGENCE ARTIFICIELLE", "Prédiction de Remplissage & Tournées IA",
     [("Précision modèle", "89 %", "Apprentissage continu"), ("Pic prévu", "Samedi", "Marché Mokolo +40 %"), ("Pluie prévue", "Vendredi", "Alerte caniveaux"), ("Gain km futur", "-32 %", "Cible IA An 2")],
     [("ANTICIPATION DES DÉBORDEMENTS", "Croise l'historique des signalements, les jours de marché, les fêtes et la météo pour ajuster automatiquement le nombre de camions."),
      ("CAPTEURS IoT (OPTION AN 2)", "Prêt à recevoir les niveaux de remplissage des bacs connectés stratégiques.")],
     "Appliquer la suggestion IA aux tournées →"),
    (41, "Gestion Multi-Villes (Yaoundé → Douala → National)", "PASSAGE À L'ÉCHELLE", "Console Multi-Territoires Cameroun",
     [("Yaoundé (Actif)", "Pilote", "1 → 7 arrondissements"), ("Douala (An 2)", "En prép.", "2 700 t/j · BTP"), ("Villes sec. (An 3)", "4 villes", "Bafoussam · Garoua · Kribi"), ("Duplication", "CEMAC", "Kit clé en main")],
     [("DÉPLOIEMENT EN 1 CLIC D'UNE NOUVELLE VILLE", "Créez une nouvelle agence HYSACAM, importez le fond OpenStreetMap, configurez les zones et la devise (XAF / EUR / USD)."),
      ("CONSOLIDATION NATIONALE", "Vue agrégée de tous les tonnages, revenus et emplois sur tout le Cameroun.")],
     "+ Initialiser une nouvelle ville →"),
    (42, "Comparatif Baseline M0 vs. Résultats Pilote", "ÉVALUATION GO / NO-GO", "Bilan Avant / Après (M0 vs. M12)",
     [("Dépôts sauvages", "-30 %", "Objectif atteint"), ("Km collecte", "-25 %", "Objectif atteint"), ("Tonnage valorisé", "50 t", "Objectif An 1"), ("Décision", "GO Scale", "Passage An 2")],
     [("PREUVE SCIENTIFIQUE DU PILOTE", "Compare automatiquement les relevés initiaux M0 (cartographie points noirs + km tournées fixes) aux résultats mesurés sur 12 mois."),
      ("PRÉSENTATION DIRECTION GÉNÉRALE", "Synthèse visuelle prête pour la validation du déploiement sur les 7 arrondissements.")],
     "Exporter le Bilan Go / No-Go (PDF) →"),
    (43, "Gestion des Éco-Crédits & Budget Récompenses", "INCITATION CITOYENNE", "Pilotage Programme Éco-Crédits",
     [("Crédits émis", "42 500 cr", "212 500 FCFA équiv."), ("Taux conversion", "68 %", "MoMo · OM · Sacs"), ("Coût / tonne", "4 250 F", "Très rentable"), ("Sponsors", "60 %", "Co-financé marques")],
     [("PARAMÉTRAGE DES BARÈMES", "Ajustez le nombre de crédits par signalement validé (+15), dépôt trié (+5/kg) ou parrainage (+20) selon les objectifs du quartier."),
      ("ANTI-FRAUDE", "Validation photo obligatoire + plafonnement journalier par compte.")],
     "Modifier les règles d'attribution →"),
    (44, "Contrôle Anti-Fraude & Modération Signalements", "QUALITÉ DONNÉES", "File de Modération & Doublons",
     [("Doublons fusionnés", "18 %", "Auto-regroupés GPS"), ("Faux signalements", "< 2 %", "Filtrés photo"), ("Temps modération", "45 sec", "Par ticket"), ("Précision GPS", "< 15 m", "Vérifiée")],
     [("FUSION AUTOMATIQUE", "Les signalements citoyens situés dans un rayon de 25 mètres sont regroupés en un seul ticket prioritaire."),
      ("QUALITÉ GARANTIE", "Évite tout déplacement inutile des bennes HYSACAM.")],
     "Traiter la file de modération →"),
    (45, "Gestion des Rôles & Permissions (RBAC)", "SÉCURITÉ & GOUVERNANCE", "Matrice des Rôles Back-Office",
     [("Super-Admin", "2 comptes", "Direction HYSACAM"), ("Superviseurs", "5 comptes", "Tournées & trieurs"), ("Mairie (CUY)", "3 comptes", "Lecture « Villes Propres »"), ("Auditeur MRV", "2 comptes", "Bailleurs & ESG")],
     [("SOUVERAINETÉ DES DONNÉES", "Les mairies voient les indicateurs de propreté sans accéder aux secrets d'exploitation de la flotte HYSACAM."),
      ("SÉCURITÉ", "Authentification 2FA, expiration de session et journalisation complète.")],
     "+ Créer un rôle personnalisé →"),
    (46, "Journal d'Audit & Conformité Loi 2024/017", "JURIDIQUE & SÉCURITÉ", "Logs d'Accès & Protection des Données",
     [("Conformité CM", "Loi 2024/017", "100 % respectée"), ("Conformité UE", "RGPD", "Prêt Phase 3"), ("Demandes droits", "0 en retard", "Traitement < 48h"), ("Chiffrement", "AES-256", "Base & sauvegardes")],
     [("TRAÇABILITÉ DES ACCÈS", "Historique horodaté de toutes les connexions, exports et modifications de données sensibles."),
      ("GESTION DES CONSENTEMENTS", "Registre automatisé des consentements citoyens (App & USSD).")],
     "Exporter le Registre de Conformité →"),
    (47, "Gestion des Plannings & Relèves Agents", "ORGANISATION TERRAIN", "Calendrier Équipes & Points Pilotes",
     [("Couverture poste", "100 %", "07h – 19h continu"), ("Équipes", "2 rotations", "Matin & Après-midi"), ("Absences", "1 remplacée", "Continuité OK"), ("Points couverts", "10 / 10", "Yaoundé III")],
     [("VUE CALENDRIER HEBDOMADAIRE", "Affectation visuelle des agents trieurs et chauffeurs par point de collecte et gestion instantanée des remplacements."),
      ("NOTIFICATION AUTOMATIQUE", "Chaque modification envoie un SMS/Push à l'agent concerné.")],
     "Publier le planning de la semaine →"),
    (48, "Portail Partenaires Industriels (SABC / NAMé)", "ESPACE GRANDS COMPTES", "Suivi des Engagements RSE / REP",
     [("Partenaires cibles", "6 filières", "Boissons · Métaux · BTP"), ("PET tracé", "6,2 t", "Certifié MRV"), ("Co-financement", "Actif", "Bacs & campagnes"), ("Rapports", "Mensuels", "PDF personnalisés")],
     [("VALORISER L'ÉCOSYSTÈME HYSACAM", "Offre aux grands producteurs d'emballages un tableau de bord dédié mesurant leur contribution concrète à la collecte et au recyclage."),
      ("LEVIER COMMERCIAL", "Transforme la RSE des grandes marques en source de co-financement durable.")],
     "Générer un rapport partenaire →"),
    (49, "Gestion des Contrats & Délégations (CUY/CUD)", "SUIVI CONTRACTUEL", "Indicateurs Contractuels de Service Public",
     [("Taux collecte zone", "94 %", "En hausse +12 %"), ("Respect horaires", "91 %", "Traçable GPS"), ("Points noirs", "-30 %", "Preuves photo"), ("Dossier factur.", "Prêt", "Pièces justificatives")],
     [("JUSTIFICATIFS DE SERVICE FAIT", "Génère automatiquement les preuves GPS et photos d'exécution des tournées pour accélérer la validation des décomptes publics."),
      ("TRANSPARENCE INSTITUTIONNELLE", "Renforce la relation entre HYSACAM, les communes et le Trésor public.")],
     "Exporter le Dossier Service Fait →"),
    (50, "Simulateur de Passage à l'Échelle (An 1 → An 3)", "STRATÉGIE DIRECTION", "Simulateur ROI & Capacité (1 à 7 Arrond.)",
     [("Arrondissements", "7 / 7", "Yaoundé complet"), ("Tonnage projeté", "600–1 000 t", "An 2"), ("Emplois créés", "1 000–1 500", "Directs & indirects"), ("Bénéfice estimé", "> 570 M F", "Économies + recyclage")],
     [("OUTIL D'AIDE À LA DÉCISION", "Faites varier le nombre de points de tri, les effectifs trieurs et les prix matières pour simuler instantanément le ROI et les besoins matériels."),
      ("SCÉNARIOS PRUDENT / CENTRAL / AMBITIEUX", "Permet de sécuriser chaque décision d'investissement auprès du Conseil d'Administration.")],
     "Enregistrer le scénario An 2 →"),
    (51, "Gestion des Points Noirs Historiques", "CARTOGRAPHIE LONG TERME", "Registre des Points Noirs Éradiqués",
     [("Recensés à M0", "28 points", "Yaoundé III"), ("Éradiqués", "11 points", "Propres > 30 jours"), ("Sous contrôle", "13 points", "Collecte régulière"), ("Critiques", "4 points", "Plan d'action actif")],
     [("SUIVI CHRONOLOGIQUE", "Fiches individuelles avec photos mensuelles permettant de prouver visuellement la transformation durable du quartier."),
      ("ALERTES RÉCIDIVE", "Notification immédiate si un point éradiqué reçoit de nouveaux signalements.")],
     "Exporter l'Atlas des Points Noirs →"),
    (52, "Suivi des Collectes Spéciales (E-Déchets / Verre)", "FILIÈRES SPÉCIFIQUES", "Planification Collectes Thématiques",
     [("Prochaine date", "14 déc.", "E-Déchets Melen"), ("Inscrits", "84 citoyens", "App + USSD"), ("Partenaire", "Filière DEEE", "Traitement agréé"), ("Volume visé", "450 kg", "Composants valorisables")],
     [("DIVERSIFICATION DES FLUX", "Prépare l'extension vers les déchets électroniques, piles, huiles usagées et textiles."),
      ("MOBILISATION", "Envoi ciblé de rappels SMS aux habitants de la zone concernée.")],
     "+ Programmer une collecte spéciale →"),
    (53, "Centre de Notifications & Escalades", "RÉACTIVITÉ OPÉRATIONS", "Alertes Opérationnelles & Escalades SLA",
     [("SLA dépassé (> 4h)", "1 ticket", "Escalade superviseur"), ("Stock plein", "2 points", "Enlèvement requis"), ("Paiement Escrow", "3 reçus", "À préparer"), ("Système", "100 % OK", "Serveurs & USSD")],
     [("RÈGLES D'ESCALADE AUTOMATIQUE", "Si un dépôt critique n'est pas pris en charge sous 4h, escalade automatique au chef de secteur."),
      ("ZERO TICKET OUBLIÉ", "Garantit un délai moyen d'intervention inférieur à 3h15.")],
     "Configurer les seuils d'escalade →"),
    (54, "Gestion des Tarifs & Barèmes B2C / B2B", "PILOTAGE PRIX", "Configuration des Prix d'Achat & Revente",
     [("Achat B2C PET", "250 F/kg", "Payé au citoyen"), ("Revente B2B PET", "350 F/kg", "Vendu industrie"), ("Marge brute", "+100 F/kg", "Finance tri & collecte"), ("Mise à jour", "Instantanée", "App & USSD")],
     [("PILOTAGE FIN DES MARGES", "Permet à HYSACAM d'ajuster dynamiquement ses prix d'achat B2C et ses prix de revente B2B selon les cours du marché."),
      ("HISTORIQUE DES BARÈMES", "Chaque transaction conserve le tarif exact en vigueur au jour de la pesée.")],
     "Publier la nouvelle grille tarifaire →"),
    (55, "Export Automatisé Rapports (Hebdo / Mensuel)", "REPORTING DIRECTION", "Planificateur de Rapports Automatiques",
     [("Rapport Hebdo", "Lundi 08h", "Direction Opérations"), ("Rapport Mensuel", "1er du mois", "DG HYSACAM & CUY"), ("Rapport MRV", "Trimestriel", "Bailleurs AFD / GIZ"), ("Formats", "PDF · XLSX", "Envoi email auto")],
     [("ZÉRO REPORTING MANUEL", "Tous les tableaux de bord (tonnages, km, carburant, recettes, emplois) sont compilés et envoyés automatiquement aux destinataires choisis."),
      ("PERSONNALISATION", "Choisissez les indicateurs inclus par profil de destinataire.")],
     "+ Planifier un rapport automatique →"),
    (56, "Gestion des Partenariats Télécoms & Paiements", "INTÉGRATIONS LOCALES", "Configuration MTN MoMo, Orange Money & USSD",
     [("MTN MoMo API", "Connecté ✓", "Paiements & Primes"), ("Orange Money API", "Connecté ✓", "Marketplace B2B/B2C"), ("Passerelle USSD", "*123# actif", "MTN · Orange · Camtel"), ("Stripe / SEPA", "Prêt", "Phase 3 Europe")],
     [("MONITORING DES PASSERELLES", "Suivi des taux de succès de paiement, des frais de transaction et des soldes de comptes marchands."),
      ("MODE SANDBOX / PRODUCTION", "Bascule sécurisée entre environnement de test et production.")],
     "Tester les connexions API →"),
    (57, "Base de Connaissances & Formation Back-Office", "ACCOMPAGNEMENT ÉQUIPES", "Guides Superviseurs & Procédures",
     [("Guides vidéo", "8 modules", "2–4 min chacun"), ("Manuels PDF", "FR & EN", "Téléchargeables"), ("Support Kernel Forge", "SLA < 4h", "Ticket direct"), ("Onboarding", "30 min", "Prise en main rapide")],
     [("AUTONOMIE DES ÉQUIPES HYSACAM", "Documentation claire pour former en 30 minutes tout nouveau superviseur, dispatcher ou responsable financier."),
      ("SUPPORT CONTINU", "Assistance dédiée assurée par le collectif Kernel Forge pendant toute l'Année 1.")],
     "Ouvrir un ticket support technique →"),
    (58, "Suivi de la Qualité de Données & Synchronisation", "FIABILITÉ TECHNIQUE", "Santé Base PostGIS & Terminaux Terrain",
     [("Terminaux en ligne", "5 / 5", "Synchro < 1 min"), ("Photos compressées", "165 Ko", "Moyenne (sobre 3G)"), ("Sauvegarde BDD", "03h00 ✓", "Chiffrée quotidienne"), ("Espace stockage", "12 %", "Largement suffisant")],
     [("SURVEILLANCE INFRASTRUCTURE", "Garantit qu'aucun bordereau de pesée ni signalement ne soit perdu même en cas de micro-coupure 3G sur le terrain."),
      ("ALERTES SYNCHRO", "Signale immédiatement un terminal resté non synchronisé > 4h.")],
     "Lancer un diagnostic système →"),
    (59, "Gestion des Sauvegardes & Export Souverain", "SOUVERAINETÉ HYSACAM", "Export Intégral des Données Propriétaires",
     [("Propriétaire", "HYSACAM", "100 % souverain"), ("Format export", "SQL · CSV", "GeoJSON · PDF"), ("Fréquence", "À la demande", "1 clic sécurisé"), ("Réversibilité", "Garantie", "Zéro enfermement")],
     [("CLAUSE DE SOUVERAINETÉ TOTALE", "Conformément au Cahier des Charges, HYSACAM peut exporter à tout moment l'intégralité de ses données d'exploitation, tournées et pesées."),
      ("ARCHIVE CHIFFRÉE", "Téléchargement sécurisé validé par double authentification.")],
     "Télécharger une sauvegarde complète →"),
    (60, "Centre de Décision Exécutif (Comité de Pilotage)", "COMITÉ HYSACAM × KERNEL FORGE", "Synthèse Comité de Pilotage Trimestriel",
     [("Avancement Pilote", "En avance", "Jalons M1–M12"), ("ROI Pilote", "Amorti ✓", "3 à 6 mois"), ("Emplois créés", "38 directs", "180+ indirects"), ("Prochaine étape", "Douala", "Extension An 2")],
     [("ORDRE DU JOUR AUTOMATISÉ", "1. Bilan propreté & tonnages valorisés\n2. Bilan financier (économies carburant + recettes recyclage)\n3. Recrutement & satisfaction agents trieurs\n4. Validation calendrier d'extension aux arrondissements suivants."),
      ("SYNERGIE INTERNATIONALE", "Suivi des retombées du Tech Challenge EcoSkills 2027 (Eiffage) et des dossiers bailleurs.")],
     "Exporter le Support Comité de Pilotage →"),
]

assert len(USSD_NEW) == 50
assert len(MOB_CIT_NEW) == 26
assert len(MOB_AGT_NEW) == 43
assert len(WEB_NEW) == 24
assert len(DESK_NEW) == 37
print(f"Verified exact counts: USSD +{len(USSD_NEW)}, MobCit +{len(MOB_CIT_NEW)}, MobAgt +{len(MOB_AGT_NEW)}, Web +{len(WEB_NEW)}, Desk +{len(DESK_NEW)} = {50+26+43+24+37} new screens -> 60/platform (300 total)!")

# 1. Write CATALOGUE_300_INTERFACES.md
cat_md = [
    "# Catalogue Complet des 300 Interfaces Fonctionnelles (60 par Plateforme)",
    "",
    "Ce document recense les **180 nouvelles interfaces fonctionnelles** ajoutées aux **120 interfaces FR existantes** du fichier Figma **ECO** afin d'atteindre **exactement 60 interfaces cohérentes et fonctionnelles par plateforme** :",
    "",
    "| Plateforme | Écrans FR existants | Nouveaux écrans ajoutés | Total FR |",
    "| :--- | :---: | :---: | :---: |",
    "| **USSD (`*123#`, `320×490`)** | 10 (`01`–`10`) | **+50** (`11`–`60`) | **60** |",
    "| **Mobile Citoyen (`390×844`)** | 34 (`01`–`34`) | **+26** (`35`–`60`) | **60** |",
    "| **Mobile Agent HYSACAM (`390×844`)** | 17 (`01`–`17`) | **+43** (`18`–`60`) | **60** |",
    "| **Web Marketplace & BTP (`1440×1024`)** | 36 (`01`–`36`) | **+24** (`37`–`60`) | **60** |",
    "| **Desktop Back-Office & Mairie (`1440×1024`)** | 23 (`01`–`23`) | **+37** (`24`–`60`) | **60** |",
    "| **TOTAL** | **120** | **+180** | **300** |",
    "",
]

def add_cat_section(title, prefix, items):
    cat_md.append(f"## {title}")
    for item in items:
        num, name = item[0], item[1]
        cat_md.append(f"- `{prefix} · {num:02d} {name}`")
    cat_md.append("")

add_cat_section("1. USSD (+50 écrans → 60 total)", "USSD", USSD_NEW)
add_cat_section("2. Mobile Citoyen (+26 écrans → 60 total)", "Mobile citoyen", MOB_CIT_NEW)
add_cat_section("3. Mobile Agent HYSACAM (+43 écrans → 60 total)", "Mobile agent", MOB_AGT_NEW)
add_cat_section("4. Web Marketplace & BTP (+24 écrans → 60 total)", "Web", WEB_NEW)
add_cat_section("5. Desktop Back-Office HYSACAM & Mairie (+37 écrans → 60 total)", "Desktop", DESK_NEW)

(ROOT / "figma-ameliorations" / "CATALOGUE_300_INTERFACES.md").write_text("\n".join(cat_md), encoding="utf-8")

# 2. Build embedded images base64 for ui.html
img_map = {
    "pet": IMG_DIR / "lot_pet_bouteilles_triees.jpg",
    "alu": IMG_DIR / "lot_canettes_aluminium_compactees.jpg",
    "carton": IMG_DIR / "lot_cartons_propres_tries.jpg",
    "parpaing": IMG_DIR / "btp_parpaings_creux_15.jpg",
    "fer": IMG_DIR / "btp_fers_a_beton_12.jpg",
    "bois": IMG_DIR / "btp_bois_coffrage.jpg",
}
b64_map = {}
for k, p in img_map.items():
    im = Image.open(p).convert("RGB")
    im.thumbnail((960, 540), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, format="JPEG", quality=82)
    b64_map[k] = base64.b64encode(buf.getvalue()).decode("ascii")

# 3. Write upgraded ui.html with per-platform + all-in-one buttons
ui_html = f"""<!DOCTYPE html>
<html>
<head><meta charset="utf-8"><style>
body{{font-family:Inter,sans-serif;padding:14px;background:#FAF9F5;color:#14281D;margin:0}}
h3{{color:#114B36;margin:0 0 6px;font-size:15px}}
p{{font-size:11.5px;color:#475569;line-height:1.4;margin:0 0 10px}}
button{{width:100%;padding:9px 10px;border:none;border-radius:9px;font-weight:700;font-size:12px;cursor:pointer;margin-bottom:6px}}
.b-main{{background:#114B36;color:#fff}}
.b-gold{{background:#E2B04A;color:#0B3526}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:4px}}
.b-sub{{background:#E8F4EE;color:#114B36;border:1px solid #C6DFD1;font-size:11px;padding:8px 6px;margin:0}}
.b-sub:hover{{background:#D4EBDD}}
#log{{margin-top:8px;font-size:11px;background:#E8F4EE;padding:8px;border-radius:8px;color:#114B36;display:none;line-height:1.35}}
</style></head>
<body>
  <h3>Éco-Responsable · Suite Figma (300 écrans)</h3>
  <p>1) Retouches + 6 photos IA · 2) Génération des <b>180 écrans manquants</b> pour atteindre <b>60 interfaces cohérentes par plateforme</b>.</p>
  <button class="b-main" onclick="runFix()">1. Appliquer retouches + 6 photos IA</button>
  <button class="b-gold" onclick="runCreate('ALL')">2. Générer TOUTES les 180 interfaces (60/plateforme)</button>
  <p style="margin:6px 0 4px;font-weight:700;color:#114B36">Ou générer plateforme par plateforme (recommandé) :</p>
  <div class="grid">
    <button class="b-sub" onclick="runCreate('USSD')">USSD (+50 → 60)</button>
    <button class="b-sub" onclick="runCreate('MOB_CIT')">Mobile Citoyen (+26 → 60)</button>
    <button class="b-sub" onclick="runCreate('MOB_AGT')">Mobile Agent (+43 → 60)</button>
    <button class="b-sub" onclick="runCreate('WEB')">Web B2B/BTP (+24 → 60)</button>
    <button class="b-sub" style="grid-column:span 2" onclick="runCreate('DESK')">Desktop Back-Office &amp; Mairie (+37 → 60)</button>
  </div>
  <div id="log"></div>
  <script>
    const IMAGES = {json.dumps(b64_map)};
    function b64ToBytes(b64){{const bin=atob(b64),arr=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)arr[i]=bin.charCodeAt(i);return arr;}}
    function setLog(txt){{const l=document.getElementById('log');l.style.display='block';l.textContent=txt;}}
    function runFix(){{
      setLog('Application des retouches et photos IA en cours...');
      const payload={{}};
      for(const k of Object.keys(IMAGES)) payload[k]=b64ToBytes(IMAGES[k]);
      parent.postMessage({{pluginMessage:{{type:'APPLY_ALL',images:payload}}}},'*');
    }}
    function runCreate(target){{
      setLog('Création des interfaces (' + target + ') en cours... Patientez quelques secondes.');
      parent.postMessage({{pluginMessage:{{type:'CREATE_MISSING',target}}}},'*');
    }}
    window.onmessage=(e)=>{{
      const m=e.data.pluginMessage;
      if(m && m.type==='DONE') setLog(m.summary);
    }};
  </script>
</body>
</html>"""
(OUT_PLUGIN / "ui.html").write_text(ui_html, encoding="utf-8")

# 4. Write upgraded code.js with all 180 structured screen specs
payload_js = json.dumps({
    "USSD": USSD_NEW,
    "MOB_CIT": MOB_CIT_NEW,
    "MOB_AGT": MOB_AGT_NEW,
    "WEB": WEB_NEW,
    "DESK": DESK_NEW,
}, ensure_ascii=False)

code_js = f"""// Plugin Figma complet : Retouches + 6 photos IA + Générateur 180 écrans (60 interfaces/plateforme)
figma.showUI(__html__, {{ width: 380, height: 390 }});

const SPECS = {payload_js};

const COL = {{
  forest: {{ r: 17/255, g: 75/255, b: 54/255 }},
  forestDark: {{ r: 11/255, g: 53/255, b: 38/255 }},
  gold: {{ r: 226/255, g: 176/255, b: 74/255 }},
  goldSoft: {{ r: 253/255, g: 246/255, b: 228/255 }},
  cream: {{ r: 250/255, g: 249/255, b: 245/255 }},
  mint: {{ r: 232/255, g: 244/255, b: 238/255 }},
  white: {{ r: 1, g: 1, b: 1 }},
  ink: {{ r: 20/255, g: 40/255, b: 29/255 }},
  muted: {{ r: 91/255, g: 110/255, b: 99/255 }},
  border: {{ r: 226/255, g: 232/255, b: 228/255 }},
  ussdBg: {{ r: 15/255, g: 23/255, b: 42/255 }},
  ussdCard: {{ r: 30/255, g: 41/255, b: 59/255 }},
}};

function solid(color) {{ return [{{ type: 'SOLID', color }}]; }}

function addRect(p, x, y, w, h, col, r=14, stroke=null) {{
  const n = figma.createRectangle();
  n.x = x; n.y = y; n.resize(w, h); n.cornerRadius = r;
  n.fills = solid(col);
  if (stroke) {{ n.strokes = solid(stroke); n.strokeWeight = 1; }}
  p.appendChild(n);
  return n;
}}

function addText(p, chars, x, y, w, size, style, col) {{
  const t = figma.createText();
  t.fontName = {{ family: 'Inter', style }};
  t.characters = chars;
  t.fontSize = size;
  t.fills = solid(col);
  t.resize(w, Math.max(size * 1.4, 20));
  t.textAutoResize = 'HEIGHT';
  t.x = x; t.y = y;
  p.appendChild(t);
  return t;
}}

async function buildPlatform(key) {{
  await figma.loadFontAsync({{ family: 'Inter', style: 'Regular' }});
  await figma.loadFontAsync({{ family: 'Inter', style: 'Medium' }});
  await figma.loadFontAsync({{ family: 'Inter', style: 'Semi Bold' }});
  await figma.loadFontAsync({{ family: 'Inter', style: 'Bold' }});

  const page = figma.currentPage;
  let maxY = 0;
  for (const ch of page.children) {{
    if ('y' in ch && 'height' in ch) maxY = Math.max(maxY, ch.y + ch.height);
  }}
  const baseY = maxY + 220;
  const created = [];
  const items = SPECS[key] || [];
  const existingNames = new Set(page.children.map(c => c.name));

  if (key === 'USSD') {{
    const cols = 10;
    items.forEach(([num, title, body], idx) => {{
      const name = `USSD · ${{String(num).padStart(2,'0')}} ${{title}}`;
      if (existingNames.has(name)) return;
      const col = idx % cols, row = Math.floor(idx / cols);
      const f = figma.createFrame();
      f.name = name; f.resize(320, 490);
      f.x = col * 360; f.y = baseY + row * 540;
      f.fills = solid(COL.ussdBg); f.cornerRadius = 24;
      addRect(f, 18, 18, 284, 34, COL.forest, 8);
      addText(f, 'USSD *123# · SANS INTERNET', 30, 27, 260, 11, 'Bold', COL.gold);
      addText(f, title, 20, 66, 280, 14, 'Bold', COL.white);
      addRect(f, 18, 106, 284, 256, COL.ussdCard, 14, COL.forest);
      addText(f, body, 30, 120, 260, 12, 'Medium', COL.white);
      addRect(f, 18, 380, 284, 40, COL.white, 10);
      addText(f, 'Votre choix : _', 30, 392, 240, 12, 'Semi Bold', COL.ink);
      addRect(f, 18, 432, 136, 36, COL.gold, 10);
      addText(f, 'Envoyer', 56, 442, 80, 12, 'Bold', COL.forestDark);
      addRect(f, 166, 432, 136, 36, COL.forest, 10);
      addText(f, '0. Retour', 200, 442, 80, 12, 'Semi Bold', COL.white);
      page.appendChild(f); created.push(f);
    }});
  }} else if (key === 'MOB_CIT' || key === 'MOB_AGT') {{
    const cols = 8;
    const prefix = key === 'MOB_CIT' ? 'Mobile citoyen' : 'Mobile agent';
    const navTxt = key === 'MOB_CIT'
      ? 'Accueil     Carte     [📷 Signaler]     Collecte     Profil'
      : 'Tournée        Scanner        [⚖️ Pesée]        Historique        Profil';
    items.forEach(([num, screenName, badge, title, cards, cta], idx) => {{
      const name = `${{prefix}} · ${{String(num).padStart(2,'0')}} ${{screenName}}`;
      if (existingNames.has(name)) return;
      const col = idx % cols, row = Math.floor(idx / cols);
      const f = figma.createFrame();
      f.name = name; f.resize(390, 844);
      f.x = col * 430; f.y = baseY + row * 900;
      f.fills = solid(COL.cream); f.cornerRadius = 32;
      addText(f, '9:41   FR / EN', 24, 16, 160, 12, 'Semi Bold', COL.ink);
      addText(f, 'Synchro 3G ●', 280, 16, 90, 12, 'Semi Bold', COL.forest);
      addRect(f, 20, 50, 350, 114, COL.forest, 20);
      addText(f, badge, 36, 66, 318, 10, 'Bold', COL.gold);
      addText(f, title, 36, 88, 318, 20, 'Bold', COL.white);
      let cy = 184;
      for (const [ct, cd, cv, hi] of cards) {{
        addRect(f, 20, cy, 350, 112, hi ? COL.mint : COL.white, 16, hi ? COL.forest : COL.border);
        addText(f, ct, 36, cy + 14, 318, 13.5, 'Bold', COL.forest);
        addText(f, cd, 36, cy + 38, 318, 11.5, 'Regular', COL.muted);
        if (cv) addText(f, cv, 36, cy + 74, 318, 14, 'Bold', COL.ink);
        cy += 126;
      }}
      addRect(f, 20, 692, 350, 50, COL.gold, 14);
      addText(f, cta, 38, 708, 314, 13.5, 'Bold', COL.forestDark);
      addRect(f, 0, 774, 390, 70, COL.white, 0, COL.border);
      addText(f, navTxt, 24, 800, 344, 10.5, 'Semi Bold', COL.forest);
      page.appendChild(f); created.push(f);
    }});
  }} else if (key === 'WEB' || key === 'DESK') {{
    const cols = 4;
    const prefix = key === 'WEB' ? 'Web' : 'Desktop';
    items.forEach(([num, screenName, headerSub, title, kpis, blocks, cta], idx) => {{
      const name = `${{prefix}} · ${{String(num).padStart(2,'0')}} ${{screenName}}`;
      if (existingNames.has(name)) return;
      const col = idx % cols, row = Math.floor(idx / cols);
      const f = figma.createFrame();
      f.name = name; f.resize(1440, 1024);
      f.x = col * 1520; f.y = baseY + row * 1100;
      f.fills = solid(COL.cream);
      addRect(f, 0, 0, 1440, 80, COL.forestDark, 0);
      addText(f, 'Éco-Responsable  ·  ' + headerSub, 48, 28, 860, 17, 'Bold', COL.white);
      addText(f, 'FR / EN   ·   Mon espace', 1180, 30, 220, 13, 'Semi Bold', COL.gold);
      addText(f, title, 48, 108, 1340, 26, 'Bold', COL.forest);
      let kx = 48;
      kpis.forEach(([kl, kv, ks], i) => {{
        const bg = i === 2 ? COL.forest : (i === 3 ? COL.goldSoft : COL.white);
        addRect(f, kx, 164, 318, 118, bg, 18, i === 3 ? COL.gold : COL.border);
        addText(f, kl, kx + 20, 182, 278, 11, 'Bold', i === 2 ? COL.gold : COL.muted);
        addText(f, kv, kx + 20, 208, 278, 26, 'Bold', i === 2 ? COL.white : COL.forest);
        addText(f, ks, kx + 20, 248, 278, 12, 'Regular', i === 2 ? COL.mint : COL.muted);
        kx += 342;
      }});
      let bx = 48;
      blocks.forEach(([bh, bb]) => {{
        addRect(f, bx, 312, 660, 560, COL.white, 20, COL.border);
        addRect(f, bx, 312, 660, 50, COL.forest, 0);
        addText(f, bh, bx + 24, 327, 610, 14, 'Bold', COL.white);
        addText(f, bb, bx + 24, 384, 610, 14, 'Regular', COL.ink);
        bx += 684;
      }});
      addRect(f, 48, 906, 440, 54, COL.gold, 14);
      addText(f, cta, 72, 923, 396, 14.5, 'Bold', COL.forestDark);
      page.appendChild(f); created.push(f);
    }});
  }}

  if (created.length > 0) figma.viewport.scrollAndZoomIntoView(created);
  return created.length;
}}

figma.ui.onmessage = async (msg) => {{
  try {{
    if (msg.type === 'APPLY_ALL') {{
      await figma.loadAllPagesAsync();
      const hashes = {{}};
      for (const k of Object.keys(msg.images)) hashes[k] = figma.createImage(new Uint8Array(msg.images[k])).hash;
      let fixedOverflow = 0, fixedDraft = 0, fixedOffline = 0, swappedImages = 0;

      for (const node of figma.root.findAllWithCriteria({{ types: ['TEXT'] }})) {{
        const txt = node.characters || '', low = txt.toLowerCase();
        const loadF = async () => {{
          if (!node.characters.length) return;
          for (const f of node.getRangeAllFontNames(0, node.characters.length)) await figma.loadFontAsync(f);
        }};
        if (txt.trim() === 'Bac endommagé' || txt.trim() === 'Dépôt sauvage' || txt.trim() === 'Damaged bin') {{
          await loadF();
          if (typeof node.fontSize === 'number' && node.fontSize > 13) node.fontSize = 13;
          node.textAutoResize = 'HEIGHT'; fixedOverflow++;
        }}
        if (low.includes('photographie illustrative issue du dossier projet')) {{ node.visible = false; fixedDraft++; }}
        if (low.includes('tester le mode hors ligne')) {{ await loadF(); node.characters = 'Tester le repli USSD (*123#)'; fixedOffline++; }}
        else if (low.includes('vous êtes hors ligne')) {{ await loadF(); node.characters = 'Connexion requise · Utilisez USSD *123#'; fixedOffline++; }}
        else if (txt.trim() === 'Mode hors ligne') {{ await loadF(); node.characters = 'Synchronisation & Repli USSD'; fixedOffline++; }}
        else if (low.includes('hors ligne · en attente de synchronisation')) {{ await loadF(); node.characters = 'Synchro en attente · Connexion requise pour alertes'; fixedOffline++; }}
      }}

      const rules = [
        {{ match: ['parpaings', 'hollow blocks', 'cinder'], key: 'parpaing' }},
        {{ match: ['fers à béton', 'rebar', 'steel rod'], key: 'fer' }},
        {{ match: ['bois de coffrage', 'formwork', 'timber'], key: 'bois' }},
        {{ match: ['bouteilles pet', 'sorted pet', 'pet bottles'], key: 'pet' }},
        {{ match: ['canettes compactées', 'compacted cans', 'aluminum cans'], key: 'alu' }},
        {{ match: ['cartons propres', 'clean cardboard', 'cardboard'], key: 'carton' }},
      ];
      for (const fr of figma.root.findAllWithCriteria({{ types: ['FRAME'] }})) {{
        if (fr.width < 280 || fr.width > 520 || fr.height < 220 || fr.height > 480) continue;
        const cardTxt = fr.findAllWithCriteria({{ types: ['TEXT'] }}).map(t => (t.characters || '').toLowerCase()).join(' ');
        const rule = rules.find(r => r.match.some(m => cardTxt.includes(m)));
        if (!rule || !hashes[rule.key]) continue;
        const cands = fr.findAll(n => (n.type === 'RECTANGLE' || n.type === 'FRAME') && n.width >= 240 && n.height >= 90 && n.height <= 240);
        if (cands.length > 0) {{
          cands[0].fills = [{{ type: 'IMAGE', imageHash: hashes[rule.key], scaleMode: 'FILL' }}];
          if (cands[0].type === 'FRAME' && cands[0].children) for (const ch of cands[0].children) ch.visible = false;
          swappedImages++;
        }}
      }}
      const s = `Retouches : ${{swappedImages}} photos IA, ${{fixedOverflow}} débordements, ${{fixedDraft}} brouillons, ${{fixedOffline}} libellés USSD.`;
      figma.notify(s, {{ timeout: 6000 }});
      figma.ui.postMessage({{ type: 'DONE', summary: s }});
    }}

    if (msg.type === 'CREATE_MISSING') {{
      const keys = msg.target === 'ALL' ? ['USSD', 'MOB_CIT', 'MOB_AGT', 'WEB', 'DESK'] : [msg.target];
      let total = 0;
      for (const k of keys) total += await buildPlatform(k);
      const s = `${{total}} nouvelles interfaces fonctionnelles créées (${{msg.target}}) — 60 écrans cohérents par plateforme !`;
      figma.notify(s, {{ timeout: 7000 }});
      figma.ui.postMessage({{ type: 'DONE', summary: s }});
    }}
  }} catch (err) {{
    figma.notify('Erreur : ' + String(err), {{ error: true }});
    figma.ui.postMessage({{ type: 'DONE', summary: 'Erreur : ' + String(err) }});
  }}
}};
"""
(OUT_PLUGIN / "code.js").write_text(code_js, encoding="utf-8")
print("Wrote upgraded Figma plugin (code.js + ui.html) + CATALOGUE_300_INTERFACES.md!")
