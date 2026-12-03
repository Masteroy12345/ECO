#!/usr/bin/env python3
"""
Construit 100 % from scratch Presentation_Generale_Concours_EcoSkills2027_v3.pptx (14 slides)
avec UNE SEULE charte graphique unifiée, rigoureusement alignée sur la trame officielle
du Formulaire de Participation EcoSkills Challenge 2027 (Eiffage / Agorize) :
  - Section A / Présentation du projet (Problématique & Impacts MRV)
  - Section B / L'Innovation (Solution, Flux, BTP Eiffage, Benchmark/UVP, Bénéfices & Limites assumées)
  - Section C / Le Coût & Modèle Économique sur 1, 2 et 3 ans (Budget, Revenus par acteur, ROI)
  - Section D / Déploiement, Planning Démo/Vidéo & Équipe Internationale (5 avatars)
"""

from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

ROOT = Path("/home/Eco-Responsable")
LOGO_PATH = ROOT / "assets" / "logos" / "logo_eco_responsable_transparent.png"
VIS_IA = ROOT / "assets" / "visuels-ia"
AVATARS = ROOT / "assets" / "avatars"
OUT_PPTX = ROOT / "01-concours-ecoskills-2027" / "Presentation_Generale_Concours_EcoSkills2027_v3.pptx"

# Charte graphique unifiée Éco-Responsable
C_PRIMARY = RGBColor(0x1B, 0x5E, 0x20)      # Vert forêt profond
C_SECOND = RGBColor(0x2E, 0x7D, 0x32)       # Vert éco
C_TEAL = RGBColor(0x0F, 0x76, 0x6E)         # Bleu-vert industriel (Eiffage/BTP)
C_MINT = RGBColor(0xE8, 0xF5, 0xE9)         # Menthe douce
C_ZEBRA = RGBColor(0xF4, 0xF9, 0xF4)        # Ligne tableau alternée
C_BG = RGBColor(0xF8, 0xFA, 0xFC)           # Fond de slide épuré
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
C_DARK = RGBColor(0x1E, 0x29, 0x3B)         # Texte principal ardoise
C_MUTED = RGBColor(0x47, 0x55, 0x69)        # Texte secondaire
C_BORDER = RGBColor(0xCB, 0xD5, 0xE1)       # Bordure subtile
C_BADGE_TXT = RGBColor(0xBB, 0xF7, 0xD0)    # Vert clair lisible sur fond sombre
C_RED = RGBColor(0xB9, 0x1C, 0x1C)
C_RED_BG = RGBColor(0xFE, 0xF2, 0xF2)

FOOTER_TXT = "ÉCO-RESPONSABLE (ID Agorize 68322)  ·  ECO SKILLS CHALLENGE 2027 (Eiffage)  ·  Catégorie : Économie circulaire"


def add_slide_chrome(slide, section_tag, title_text, subtitle_text, page_num, total_pages=14):
    # Clean uniform background
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(10), Inches(5.625))
    bg.fill.solid()
    bg.fill.fore_color.rgb = C_BG
    bg.line.fill.background()

    # Unified top header banner
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(10), Inches(0.88))
    bar.fill.solid()
    bar.fill.fore_color.rgb = C_PRIMARY
    bar.line.fill.background()

    # Thin teal accent line under header
    acc = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0.88), Inches(10), Inches(0.035))
    acc.fill.solid()
    acc.fill.fore_color.rgb = C_TEAL
    acc.line.fill.background()

    if LOGO_PATH.exists():
        slide.shapes.add_picture(str(LOGO_PATH), Inches(0.22), Inches(0.11), height=Inches(0.66))

    # Section tag + Title + Subtitle
    tb = slide.shapes.add_textbox(Inches(1.02), Inches(0.06), Inches(8.68), Inches(0.78))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    r_tag = tf.paragraphs[0].add_run()
    r_tag.text = section_tag.upper()
    r_tag.font.name = "Calibri"
    r_tag.font.size = Pt(8.2)
    r_tag.font.bold = True
    r_tag.font.color.rgb = C_BADGE_TXT

    p_t = tf.add_paragraph()
    r_t = p_t.add_run()
    r_t.text = title_text
    r_t.font.name = "Calibri"
    r_t.font.size = Pt(16.0)
    r_t.font.bold = True
    r_t.font.color.rgb = C_WHITE

    p_s = tf.add_paragraph()
    r_s = p_s.add_run()
    r_s.text = subtitle_text
    r_s.font.name = "Calibri"
    r_s.font.size = Pt(9.2)
    r_s.font.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)

    # Unified footer
    fline = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.35), Inches(5.26), Inches(9.30), Inches(0.015))
    fline.fill.solid()
    fline.fill.fore_color.rgb = C_BORDER
    fline.line.fill.background()

    ftb = slide.shapes.add_textbox(Inches(0.35), Inches(5.30), Inches(8.0), Inches(0.24))
    ftb.text_frame.margin_left = ftb.text_frame.margin_top = 0
    fr = ftb.text_frame.paragraphs[0].add_run()
    fr.text = FOOTER_TXT
    fr.font.name = "Calibri"
    fr.font.size = Pt(7.8)
    fr.font.color.rgb = C_MUTED

    ptb = slide.shapes.add_textbox(Inches(8.6), Inches(5.30), Inches(1.05), Inches(0.24))
    ptb.text_frame.margin_right = ptb.text_frame.margin_top = 0
    pp = ptb.text_frame.paragraphs[0]
    pp.alignment = PP_ALIGN.RIGHT
    pr = pp.add_run()
    pr.text = f"{page_num:02d} / {total_pages:02d}"
    pr.font.name = "Calibri"
    pr.font.size = Pt(8.5)
    pr.font.bold = True
    pr.font.color.rgb = C_PRIMARY


def add_card(slide, left, top, width, height, title, bullets, header_color=C_PRIMARY, bg_color=C_WHITE, font_size=8.9):
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    box.fill.solid()
    box.fill.fore_color.rgb = bg_color
    box.line.color.rgb = C_BORDER
    box.line.width = Pt(0.75)

    hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(0.32))
    hdr.fill.solid()
    hdr.fill.fore_color.rgb = header_color
    hdr.line.fill.background()

    htb = slide.shapes.add_textbox(Inches(left + 0.11), Inches(top + 0.045), Inches(width - 0.22), Inches(0.24))
    htb.text_frame.word_wrap = True
    htb.text_frame.margin_left = htb.text_frame.margin_top = 0
    hr = htb.text_frame.paragraphs[0].add_run()
    hr.text = title
    hr.font.name = "Calibri"
    hr.font.size = Pt(9.8)
    hr.font.bold = True
    hr.font.color.rgb = C_WHITE

    btb = slide.shapes.add_textbox(Inches(left + 0.11), Inches(top + 0.38), Inches(width - 0.22), Inches(height - 0.42))
    btf = btb.text_frame
    btf.word_wrap = True
    btf.margin_left = btf.margin_top = btf.margin_right = 0
    for idx, b in enumerate(bullets):
        p = btf.paragraphs[0] if idx == 0 else btf.add_paragraph()
        p.space_after = Pt(3.2)
        r = p.add_run()
        r.text = f"▪  {b}"
        r.font.name = "Calibri"
        r.font.size = Pt(font_size)
        r.font.color.rgb = C_DARK


def add_kpi(slide, left, top, width, height, num, label, sub, accent=C_PRIMARY, bg=C_WHITE):
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    box.fill.solid()
    box.fill.fore_color.rgb = bg
    box.line.color.rgb = accent
    box.line.width = Pt(1.1)

    tb = slide.shapes.add_textbox(Inches(left + 0.10), Inches(top + 0.06), Inches(width - 0.20), Inches(height - 0.12))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = 0
    r1 = tf.paragraphs[0].add_run()
    r1.text = num
    r1.font.name = "Calibri"
    r1.font.size = Pt(16.5)
    r1.font.bold = True
    r1.font.color.rgb = accent

    r2 = tf.add_paragraph().add_run()
    r2.text = label
    r2.font.name = "Calibri"
    r2.font.size = Pt(9.0)
    r2.font.bold = True
    r2.font.color.rgb = C_DARK

    r3 = tf.add_paragraph().add_run()
    r3.text = sub
    r3.font.name = "Calibri"
    r3.font.size = Pt(7.8)
    r3.font.color.rgb = C_MUTED


def add_table(slide, left, top, width, height, headers, rows, col_widths=None, font_size=8.0):
    tshape = slide.shapes.add_table(1 + len(rows), len(headers), Inches(left), Inches(top), Inches(width), Inches(height))
    tbl = tshape.table
    if col_widths:
        for i, cw in enumerate(col_widths):
            tbl.columns[i].width = Inches(cw)
    for j, h in enumerate(headers):
        c = tbl.cell(0, j)
        c.fill.solid()
        c.fill.fore_color.rgb = C_PRIMARY
        c.vertical_anchor = MSO_ANCHOR.MIDDLE
        r = c.text_frame.paragraphs[0].add_run()
        r.text = h
        r.font.name = "Calibri"
        r.font.size = Pt(font_size + 0.4)
        r.font.bold = True
        r.font.color.rgb = C_WHITE
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = tbl.cell(i + 1, j)
            c.fill.solid()
            c.fill.fore_color.rgb = C_ZEBRA if i % 2 == 1 else C_WHITE
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
            r = c.text_frame.paragraphs[0].add_run()
            r.text = val
            r.font.name = "Calibri"
            r.font.size = Pt(font_size)
            r.font.bold = (j == 0)
            r.font.color.rgb = C_PRIMARY if j == 0 else C_DARK


def add_framed_image(slide, img_path, left, top, width, height):
    frame = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left - 0.03), Inches(top - 0.03), Inches(width + 0.06), Inches(height + 0.06))
    frame.fill.solid()
    frame.fill.fore_color.rgb = C_WHITE
    frame.line.color.rgb = C_BORDER
    frame.line.width = Pt(1.0)
    slide.shapes.add_picture(str(img_path), Inches(left), Inches(top), width=Inches(width), height=Inches(height))


def main():
    prs = Presentation()
    prs.slide_width = Inches(10.0)
    prs.slide_height = Inches(5.625)
    blank = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 01 — COUVERTURE OFFICIELLE UNIFIÉE
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    bg = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(10), Inches(5.625))
    bg.fill.solid()
    bg.fill.fore_color.rgb = C_PRIMARY
    bg.line.fill.background()

    # Right accent strip
    strip = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.12), Inches(0), Inches(0.06), Inches(5.625))
    strip.fill.solid()
    strip.fill.fore_color.rgb = C_TEAL
    strip.line.fill.background()

    # Right AI visuals (2 harmonious 16:9 panels)
    s1.shapes.add_picture(str(VIS_IA / "ia_ecosysteme_cameroun_afrique_monde.jpg"), Inches(5.32), Inches(0.42), width=Inches(4.36), height=Inches(2.45))
    s1.shapes.add_picture(str(VIS_IA / "ia_btp_reverse_logistics_eiffage.jpg"), Inches(5.32), Inches(3.04), width=Inches(4.36), height=Inches(2.16))

    if LOGO_PATH.exists():
        s1.shapes.add_picture(str(LOGO_PATH), Inches(0.42), Inches(0.38), height=Inches(1.05))

    tb = s1.shapes.add_textbox(Inches(0.42), Inches(1.56), Inches(4.52), Inches(3.65))
    tf = tb.text_frame
    tf.word_wrap = True
    r0 = tf.paragraphs[0].add_run()
    r0.text = "ECO SKILLS CHALLENGE 2027 · GROUPE EIFFAGE / AGORIZE"
    r0.font.name = "Calibri"
    r0.font.size = Pt(9.5)
    r0.font.bold = True
    r0.font.color.rgb = C_BADGE_TXT

    p1 = tf.add_paragraph()
    p1.space_before = Pt(6)
    r1 = p1.add_run()
    r1.text = "ÉCO-RESPONSABLE"
    r1.font.name = "Calibri"
    r1.font.size = Pt(28)
    r1.font.bold = True
    r1.font.color.rgb = C_WHITE

    p2 = tf.add_paragraph()
    p2.space_before = Pt(4)
    r2 = p2.add_run()
    r2.text = "« Être écoresponsable, c'est entrer dans la boucle »"
    r2.font.name = "Calibri"
    r2.font.size = Pt(11.5)
    r2.font.italic = True
    r2.font.color.rgb = C_BADGE_TXT

    p3 = tf.add_paragraph()
    p3.space_before = Pt(10)
    r3 = p3.add_run()
    r3.text = "La plateforme circulaire modulaire qui transforme les déchets ménagers quotidiens et les surplus de chantiers BTP en ressources valorisées, emplois formels et « Villes Propres »."
    r3.font.name = "Calibri"
    r3.font.size = Pt(10.8)
    r3.font.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)

    p4 = tf.add_paragraph()
    p4.space_before = Pt(14)
    r4 = p4.add_run()
    r4.text = (
        "Catégorie : Économie circulaire  ·  ID Agorize : 68322\n"
        "Équipe internationale (5 membres) : Cameroun (UY1 / Kernel Forge) · Vietnam (HCMUT)"
    )
    r4.font.name = "Calibri"
    r4.font.size = Pt(8.8)
    r4.font.color.rgb = C_BADGE_TXT

    # =========================================================================
    # SLIDE 02 — A/ PRÉSENTATION : RÉSUMÉ & PROBLÉMATIQUE SOURCÉE
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    add_slide_chrome(
        s2, "A / PRÉSENTATION DU PROJET",
        "Résumé Exécutif & Le Défi Mondial / Local de l'Économie Circulaire",
        "Une rupture urgente : passer d'un modèle linéaire coûteux à une boucle circulaire mesurable et duplicable",
        2,
    )
    add_framed_image(s2, VIS_IA / "ia_transformation_lineaire_vs_circulaire.jpg", 0.35, 1.04, 5.15, 2.90)
    add_card(s2, 5.68, 1.04, 3.97, 2.90, "LA PROBLÉMATIQUE (CHIFFRES SOURCÉS)", [
        "Monde : > 2 milliards de tonnes de déchets municipaux / an (Banque Mondiale, What a Waste 2.0).",
        "Europe : les déchets BTP (construction & démolition) dépassent 35 % du total (Commission européenne).",
        "Terrains émergents (ex. Cameroun) : > 80 % en décharge à ciel ouvert, < 4 % recyclé ; 20 à 50 % des budgets municipaux absorbés par la collecte (Banque Mondiale / ONU-Habitat).",
        "Rupture de la boucle : absence d'un outil unique reliant citoyens, tri terrain, collecte et revente traçable.",
    ], header_color=C_PRIMARY, bg_color=C_WHITE, font_size=8.8)
    add_kpi(s2, 0.35, 4.10, 2.22, 1.02, "> 2 Mds t/an", "Déchets municipaux", "Source : Banque Mondiale", C_PRIMARY, C_MINT)
    add_kpi(s2, 2.71, 4.10, 2.22, 1.02, "> 35 %", "Déchets BTP en Europe", "Source : Commission UE", C_TEAL, C_WHITE)
    add_kpi(s2, 5.07, 4.10, 2.22, 1.02, "< 4 %", "Recyclage formel local", "Pilote Cameroun (ONU-Habitat)", C_RED, C_RED_BG)
    add_kpi(s2, 7.43, 4.10, 2.22, 1.02, "100 %", "Global-First, Local-Proven", "Prouvé au Cameroun → Monde", C_SECOND, C_MINT)

    # =========================================================================
    # SLIDE 03 — A/ PRÉSENTATION : IMPACTS ENVIRONNEMENTAUX & MÉTHODOLOGIE MRV
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    add_slide_chrome(
        s3, "A / PRÉSENTATION DU PROJET — IMPACTS ENVIRONNEMENTAUX",
        "Objectifs d'Impact Pilote (12 mois) & Méthodologie de Mesure (MRV)",
        "Transparence concours : des cibles mesurables dès M0 par des protocoles vérifiables (aucun résultat non acquis revendiqué)",
        3,
    )
    add_kpi(s3, 0.35, 1.04, 2.22, 0.98, "-30 %", "Dépôts sauvages actifs", "Périmètre 1 arrondissement", C_PRIMARY, C_MINT)
    add_kpi(s3, 2.71, 1.04, 2.22, 0.98, "-25 %", "Km collecte & Diesel", "À volume collecté égal", C_TEAL, C_WHITE)
    add_kpi(s3, 5.07, 1.04, 2.22, 0.98, "50 tonnes", "Matières valorisées An 1", "Détournées de la décharge", C_SECOND, C_MINT)
    add_kpi(s3, 7.43, 1.04, 2.22, 0.98, "5 000", "Utilisateurs engagés", "Citoyens, PME & chantiers", C_PRIMARY, C_WHITE)

    add_table(
        s3, 0.35, 2.18, 9.30, 2.94,
        ["Objectif Pilote (12 mois)", "Hypothèse & Baseline M0", "Méthode de Mesure & Vérification (MRV)"],
        [
            ["-30 % dépôts sauvages", "Cartographie GPS + photos des points noirs à M0 (1 arrondissement pilote)", "Suivi mensuel back-office : nombre de dépôts non résolus > 48h & délai moyen d'intervention"],
            ["-25 % km de collecte", "Relevé kilométrique moyen des tournées fixes actuelles sur 30 jours (M0)", "Tracking GPS des bennes : ratio km parcourus / tonne collectée avant vs. après optimisation"],
            ["50 t valorisées (An 1)", "~140 kg/jour sur 10 points pilotes (~14 kg/point/jour — hypothèse prudente)", "Pesée électronique systématique à chaque point de tri + bordereaux signés sur la marketplace"],
            ["CO2 évité (auditable)", "Facteurs reconnus ADEME / GIEC + diesel économisé (2,68 kg CO2e/litre)", "Formule transparente : CO2 = Σ(Poids_matière × Facteur) + (Litres_diesel_économisés × 2,68)"],
            ["Emplois verts formels", "0 agent trieur structuré aux points de collecte à M0", "Registres opérateur partenaire + comptes agents actifs rémunérés (fixe + prime au kg)"],
        ],
        col_widths=[1.90, 3.35, 4.05], font_size=8.0,
    )

    # =========================================================================
    # SLIDE 04 — B/ L'INNOVATION : ARCHITECTURE MODULAIRE 2-EN-1
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    add_slide_chrome(
        s4, "B / L'INNOVATION DU PROJET — SOLUTION",
        "Architecture Modulaire 2-en-1 : Cœur Déchets Ménagers + Modules B2B & BTP",
        "Une colonne vertébrale numérique unique reliant collecte quotidienne, tri terrain créateur d'emplois et valorisation",
        4,
    )
    add_card(s4, 0.35, 1.04, 4.52, 2.48, "NIVEAU 1 — CŒUR PRIMAIRE : DÉCHETS MÉNAGERS", [
        "Conçu pour permettre aux villes où le tri domestique n'est pas encore acquis d'entrer concrètement dans la boucle.",
        "App Mobile légère (< 15 Mo, 3G/4G) : signalement photo + GPS, horaires de passage, synchronisation résiliente (connexion requise pour alertes temps réel).",
        "Passerelle USSD (*XXX#) & SMS : inclusion totale des téléphones basiques sans forfait Internet.",
        "Back-office Multi-Opérateurs & Communes : carte thermique, tournées optimisées, pilotage « Villes Propres ».",
    ], header_color=C_PRIMARY, bg_color=C_MINT, font_size=8.8)

    add_card(s4, 5.13, 1.04, 4.52, 2.48, "NIVEAU 2 — MODULES STRATÉGIQUES (B2B & EIFFAGE)", [
        "Marketplace Circulaire B2B/B2C : vente traçable de lots triés (plastique, métal, carton, verre) avec Escrow sécurisé.",
        "Paiements Universels Plug-and-Play : Mobile Money (MTN MoMo, Orange Money) en Afrique · CB/Stripe, SEPA/SWIFT & facturation B2B en Europe.",
        "Module Réemploi BTP & Reverse Logistics : inventaire surplus chantiers (bois, palettes, aciers) + mutualisation retours à vide.",
        "Reporting ESG / REP & Certificats CO2 automatisés pour entreprises et collectivités.",
    ], header_color=C_TEAL, bg_color=C_WHITE, font_size=8.8)

    add_card(s4, 0.35, 3.68, 9.30, 1.44, "EXIGENCES D'INGÉNIERIE & CONFORMITÉ INTERNATIONALE", [
        "Sobriété & Accessibilité : App < 15 Mo, < 2 Mo/session, Android 7+ (2 Go RAM), temps de réponse < 2 s en 3G, interface bilingue FR/EN native.",
        "Souveraineté & Privacy-by-Design : les données d'exploitation flotte restent propriété de l'opérateur ; conformité RGPD (UE) et Loi camerounaise n° 2024/017.",
    ], header_color=C_SECOND, bg_color=C_WHITE, font_size=9.0)

    # =========================================================================
    # SLIDE 05 — B/ L'INNOVATION : FLUX DE MATIÈRES, TRI TERRAIN & MODÈLE CAMTEL
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    add_slide_chrome(
        s5, "B / L'INNOVATION DU PROJET — MODÈLE OPÉRATIONNEL",
        "Flux de Matières, Tri aux Points de Collecte & Modèle « Opérateur-Grossiste »",
        "Comment créer le tri sur le terrain avant le passage du camion et rentabiliser les opérateurs de collecte",
        5,
    )
    add_framed_image(s5, VIS_IA / "ia_hysacam_ville_propre_tri.jpg", 0.35, 1.04, 5.10, 2.87)
    add_card(s5, 5.63, 1.04, 4.02, 2.87, "FLUX PHYSIQUE EN 4 ÉTAPES", [
        "1. Ménages & Commerces : dépôt aux points identifiés + signalement App (3G/4G) ou USSD/SMS.",
        "2. Tri Assisté avant Collecte : des agents trieurs recrutés trient & pèsent PET, PEHD, Alu, Ferraille, Carton AVANT le camion.",
        "3. Collecte Optimisée : tournées guidées par le back-office (-25 % km), tonnage enfoui réduit.",
        "4. Double Valorisation : revente aux recycleurs tiers + traitement interne par l'opérateur.",
    ], header_color=C_PRIMARY, bg_color=C_WHITE, font_size=8.8)
    add_card(s5, 0.35, 4.06, 9.30, 1.08, "INNOVATION ÉCONOMIQUE : LE MODÈLE « OPÉRATEUR-GROSSISTE » (ANALOGIE CAMTEL / MTN / ORANGE)", [
        "À l'image de Camtel (fournisseur d'infrastructure qui commercialise aussi ses propres services face à MTN/Orange), la société de collecte (ex. HYSACAM) alimente les recycleurs tiers ET peut exploiter sa propre unité de valorisation pour revendre directement les matières recyclées sur le marché.",
    ], header_color=C_TEAL, bg_color=C_MINT, font_size=8.9)

    # =========================================================================
    # SLIDE 06 — B/ L'INNOVATION : MODULE BTP & REVERSE LOGISTICS (EIFFAGE)
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    add_slide_chrome(
        s6, "B / L'INNOVATION DU PROJET — SYNERGIE EIFFAGE",
        "Module Réemploi Chantiers & Logistique Inverse (Reverse Logistics BTP)",
        "Un accélérateur B2B à forte valeur ajoutée répondant directement aux enjeux bas-carbone du Groupe Eiffage",
        6,
    )
    add_framed_image(s6, VIS_IA / "ia_btp_reverse_logistics_eiffage.jpg", 0.35, 1.04, 5.20, 2.93)
    add_card(s6, 5.73, 1.04, 3.92, 4.10, "FONCTIONNEMENT SUR CHANTIER", [
        "1. Inventaire numérique rapide : les chefs de chantier déclarent les surplus (bois, palettes, aciers, panneaux, équipements) avant évacuation en benne.",
        "2. Matching circulaire : mise en ligne sur le module BTP avec photos, quantités, dimensions et disponibilité.",
        "3. Logistique inverse : mutualisation des retours à vide des camions d'approvisionnement pour livrer un chantier receveur ou une matériauthèque.",
        "4. Traçabilité ESG / REP : certificat automatique de réemploi et d'émissions CO2 évitées.",
        "Déployable en marque blanche SaaS sur les chantiers Eiffage (Europe & international).",
    ], header_color=C_TEAL, bg_color=C_WHITE, font_size=8.8)
    add_kpi(s6, 0.35, 4.12, 2.52, 1.02, "> 35 %", "Part du BTP en Europe", "Gisement massif de réemploi", C_PRIMARY, C_MINT)
    add_kpi(s6, 3.03, 4.12, 2.52, 1.02, "0 km à vide", "Logistique inverse", "Retours camions mutualisés", C_TEAL, C_WHITE)

    # =========================================================================
    # SLIDE 07 — B/ L'INNOVATION : BENCHMARK & UVP
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    add_slide_chrome(
        s7, "B / L'INNOVATION DU PROJET — DIFFÉRENCIATION",
        "Benchmark Solutions Existantes & Proposition de Valeur Unique (UVP)",
        "Ce qu'Éco-Responsable apporte de mieux que les plateformes de signalement ou marketplaces isolées",
        7,
    )
    add_table(
        s7, 0.35, 1.04, 9.30, 3.25,
        ["Solution existante", "Modèle actuel", "Limite principale", "Avantage décisif d'ÉCO-RESPONSABLE"],
        [
            ["NAMé Recycling (CM)", "Recyclage plastique PET/PEHD", "Ne digitalise pas la collecte municipale globale", "Partenaire complémentaire : nous l'alimentons en lots propres triés"],
            ["Wecyclers / Coliba (AF)", "Collecte incitative tricycles", "Hors opérateur historique ; pas de flotte lourde ni BTP", "S'intègre à l'opérateur leader + tri structuré aux points de collecte"],
            ["Mr. Green Africa (KE)", "Rachat plastique informel", "Mono-matière (plastique) ; réseau séparé", "Multi-flux (plastique, métal, carton, verre, BTP) sur 1 plateforme"],
            ["FixMyStreet / DansMaRue", "Signalement propreté (UE)", "Coût pur pour la ville ; smartphone + 4G requis", "Transforme le signalement en revenus + USSD/SMS sans data"],
            ["Backacia / Excess Mat.", "Marketplace réemploi BTP (UE)", "Marchés matures BTP uniquement ; 0 déchet ménager", "2-en-1 : cœur ménager quotidien + module Reverse Logistics BTP"],
        ],
        col_widths=[1.85, 2.00, 2.35, 3.10], font_size=8.0,
    )
    add_card(s7, 0.35, 4.40, 9.30, 0.74, "UVP EN UNE PHRASE", [
        "Éco-Responsable unifie collecte municipale participative (App 3G + USSD/SMS), tri assisté créateur d'emplois et marketplace circulaire B2B/B2C (incluant le réemploi BTP) sur une architecture duplicable partout dans le monde.",
    ], header_color=C_PRIMARY, bg_color=C_MINT, font_size=8.8)

    # =========================================================================
    # SLIDE 08 — B/ L'INNOVATION : BÉNÉFICES EMPLOI & LIMITES ASSUMÉES (EXIGENCE EIFFAGE)
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    add_slide_chrome(
        s8, "B / L'INNOVATION DU PROJET — BÉNÉFICES & LIMITES ASSUMÉES",
        "Création d'Emplois Verts, « Villes Propres » & Maîtrise des Risques",
        "Une approche lucide combinant fort impact social mesurable et réponses concrètes aux limites identifiées",
        8,
    )
    add_framed_image(s8, VIS_IA / "ia_valorisation_emplois_verts.jpg", 0.35, 1.04, 4.45, 2.50)
    add_card(s8, 0.35, 3.68, 4.45, 1.46, "BÉNÉFICES EMPLOI & « VILLES PROPRES »", [
        "An 1 Pilote : 30–60 emplois directs (trieurs + valorisation) & 150–200 acteurs formalisés.",
        "An 3 (Yaoundé + Douala) : 2 500 à 3 750 emplois impactés.",
        "Caniveaux dégagés (moins d'inondations) & cadre de vie assaini.",
    ], header_color=C_PRIMARY, bg_color=C_MINT, font_size=8.6)

    add_table(
        s8, 4.98, 1.04, 4.67, 4.10,
        ["Limite assumée", "Mesure d'atténuation intégrée"],
        [
            ["Tri domestique non acquis", "Agents trieurs aux points de collecte avant le camion + éco-crédits"],
            ["Connectivité 3G/4G inégale", "App légère (< 15 Mo) + sync résiliente (data requise pour alertes) + USSD/SMS"],
            ["Pureté variable des lots", "Formation trieurs, pesée + photos obligatoires, paiement Escrow à validation"],
            ["Trésorerie initiale pilote", "Périmètre maîtrisé (1 arrondissement) co-financé avant passage à l'échelle"],
            ["Données flotte & RGPD", "Propriété exclusive opérateur · Conformité RGPD (UE) & Loi CM 2024/017"],
            ["Stade idéation / MVP", "Protocole MRV dès M0 : aucune donnée terrain non vérifiée revendiquée"],
        ],
        col_widths=[1.72, 2.95], font_size=7.9,
    )

    # =========================================================================
    # SLIDE 09 — C/ LE COÛT DU PROJET : BUDGET PROTOTYPE AN 1 (≤ 5 M FCFA) & 3 ANS
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    add_slide_chrome(
        s9, "C / LE COÛT DU PROJET — PROTOTYPE AN 1 & TRAJECTOIRE 3 ANS",
        "Un Prototype Pilote Yaoundé Maîtrisé (4,8 M FCFA / 7 320 €) & Passage à l'Échelle sur 3 Ans",
        "Budget lean de démarrage (forfait équipe en bloc unique) avant montée en charge financée par les résultats",
        9,
    )
    add_table(
        s9, 0.35, 1.04, 9.30, 2.38,
        ["Poste budgétaire (Prototype Pilote An 1 — Yaoundé, 5 points)", "Contenu", "EUR (€)", "FCFA (XAF)", "Part"],
        [
            ["A. Création Prototype & Ingénierie Équipe (bloc unique)", "Forfait global : Architecture, Backend/API, Web, Mobile <15Mo, SMS/USSD, MoMo/OM & QA", "3 505 €", "2 300 000", "47,9 %"],
            ["B. Matériel Pilote Essentiel (5 points)", "5 smartphones agents, 5 balances digitales, 10 kits EPI, 10 bacs/sacs pré-tri FR/EN", "1 755 €", "1 150 000", "24,0 %"],
            ["C. Cloud léger, SMS/USSD, Formation & Support An 1", "VPS/SSL 12 mois, crédits SMS/data, formation HYSACAM/trieurs, maintenance MRV", "1 450 €", "950 000", "19,8 %"],
            ["D. Provision imprévus (~8,3 %)", "Marge de sécurité technique et déploiement terrain", "610 €", "400 000", "8,3 %"],
            ["TOTAL PROTOTYPE PILOTE AN 1 (≤ 5 M FCFA)", "Soit seulement 0,032 % de la dépense annuelle Yaoundé (~15 Mds FCFA)", "7 320 €", "4 800 000", "100 %"],
        ],
        col_widths=[2.55, 3.65, 1.05, 1.25, 0.80], font_size=7.9,
    )
    add_card(s9, 0.35, 3.56, 2.96, 1.58, "AN 1 (2027) · PROTOTYPE YAOUNDÉ", [
        "Coût lean : 4,8 M FCFA (7 320 €) sur 1 arrondissement (5 points).",
        "Flux matières : 10–18 M FCFA · Bénéfice total opérateur : 25–43 M.",
    ], header_color=C_TEAL, bg_color=C_WHITE, font_size=8.6)
    add_card(s9, 3.52, 3.56, 2.96, 1.58, "AN 2 (2028) · SCALE CAMEROUN", [
        "Budget scale : 15–25 M FCFA (7 arr. Yaoundé + Douala, 50+ points).",
        "Co-financé par les résultats An 1 · Flux recyclage : 120–200 M FCFA.",
    ], header_color=C_SECOND, bg_color=C_MINT, font_size=8.6)
    add_card(s9, 6.69, 3.56, 2.96, 1.58, "AN 3 (2029–2030) · AFRIQUE & MONDE", [
        "Autofinancement SaaS B2G/B2B + Marketplace + marque blanche BTP.",
        "Flux circulaires : 500–800 M FCFA (760 k€–1,2 M€) + crédits CO2.",
    ], header_color=C_PRIMARY, bg_color=C_WHITE, font_size=8.6)

    # =========================================================================
    # SLIDE 10 — C/ MODÈLE ÉCONOMIQUE : BÉNÉFICE ENTREPRISE SUR 1 AN & REVENUS PAR ACTEUR
    # =========================================================================
    s10 = prs.slides.add_slide(blank)
    add_slide_chrome(
        s10, "C / MODÈLE ÉCONOMIQUE — BÉNÉFICE ENTREPRISE SUR 1 AN",
        "Prise en Charge de l'App vs. Revenus & Dépense Générale Annuelle (Preuve ROI)",
        "Comparatif sur 1 an : 0,032 % de la dépense générale investie pour un retour net en 3 à 6 mois",
        10,
    )
    add_kpi(s10, 0.35, 1.02, 2.22, 0.96, "15 Mds FCFA", "Dépense générale / an", "Yaoundé (EcoMatin / DG HYSACAM)", C_RED, C_RED_BG)
    add_kpi(s10, 2.71, 1.02, 2.22, 0.96, "4,8 M (0,032%)", "Prototype Pilote An 1", "Puis ~2–4 M/an SaaS dès An 2", C_TEAL, C_WHITE)
    add_kpi(s10, 5.07, 1.02, 2.22, 0.96, "25 – 43 M", "Bénéfice An 1 (1 arr.)", "Amorti en 3–6 mois (km + 50 t)", C_SECOND, C_MINT)
    add_kpi(s10, 7.43, 1.02, 2.22, 0.96, "> 570 M / an", "Bénéfice An 2 (Yaoundé)", "Économies flotte + 120–200 M rec.", C_PRIMARY, C_MINT)

    add_table(
        s10, 0.35, 2.12, 9.30, 2.28,
        ["Acteur de la chaîne", "Comment il gagne de l'argent (ou réduit ses coûts)", "Impact économique & durabilité"],
        [
            ["Opérateur (ex. HYSACAM)", "Prototype An 1 = 0,032 % des dépenses · Gain : -25 % km/carburant + vente matières (Camtel)", "Amorti en 3–6 mois · Moins dépendant des arriérés"],
            ["Agents Trieurs & Valoris.", "Salaire fixe formel + prime variable au kg trié et pesé", "Sortie de l'informel · 30–60 emplois directs An 1"],
            ["Citoyens & Ménages", "Éco-crédits convertibles + vente directe B2C (Mobile Money / CB)", "Ancre le tri & la participation citoyenne"],
            ["Recycleurs & Entreprises BTP", "Matières propres locales moins chères + revente surplus chantiers", "Hausse marges industrielles & baisse coûts décharge"],
            ["Municipalités & Plateforme", "Mairies : moins de curage + fonds verts MRV · Plateforme : SaaS + 3–5 % Marketplace", "« Villes Propres » + modèle autonome & scalable"],
        ],
        col_widths=[1.95, 4.65, 2.70], font_size=7.8,
    )
    add_card(s10, 0.35, 4.48, 9.30, 0.68, "BILAN ENTREPRISE SUR 1 AN", [
        "Investissement Prototype An 1 (4,8 M FCFA) << Bénéfice combiné An 1 sur 1 seul arrondissement (15–25 M économies carburant/entretien + 10–18 M recyclage = 25–43 M FCFA). Acteurs de validation : HYSACAM, NAMé, SABC, ALUCAM, PROMETAL, Eiffage.",
    ], header_color=C_PRIMARY, bg_color=C_MINT, font_size=8.4)

    # =========================================================================
    # SLIDE 11 — D/ DÉPLOIEMENT : VISION 3 ANS CAMEROUN → AFRIQUE → MONDE
    # =========================================================================
    s11 = prs.slides.add_slide(blank)
    add_slide_chrome(
        s11, "D / DÉPLOIEMENT & DUPLICABILITÉ INTERNATIONALE",
        "Vision sur 3 Ans (2027 – 2030) : Cameroun → Afrique → Monde",
        "« Qui fonctionne en contexte contraint se déploie partout » : preuve terrain locale puis expansion globale",
        11,
    )
    add_framed_image(s11, VIS_IA / "ia_ecosysteme_cameroun_afrique_monde.jpg", 0.35, 1.04, 5.00, 2.81)
    add_card(s11, 5.53, 1.04, 4.12, 1.28, "PHASE 1 · CAMEROUN (2027–2028)", [
        "Pilote 1 arrondissement Yaoundé (HYSACAM + CUY) → 7 arrondissements + Douala (2 700 t/j) + 4 villes secondaires.",
    ], header_color=C_PRIMARY, bg_color=C_MINT, font_size=8.8)
    add_card(s11, 5.53, 2.44, 4.12, 1.28, "PHASE 2 · AFRIQUE (2029)", [
        "Duplication CEMAC (Libreville, Brazzaville) puis Afrique Ouest/Est (Abidjan, Dakar, Kigali) : USSD + Mobile Money.",
    ], header_color=C_SECOND, bg_color=C_WHITE, font_size=8.8)
    add_card(s11, 5.53, 3.84, 4.12, 1.28, "PHASE 3 · MONDE (2030+)", [
        "Asie du Sud-Est (Vietnam via réseau HCMUT) & Europe en marque blanche SaaS (Reverse Logistics BTP & ESG Eiffage).",
    ], header_color=C_TEAL, bg_color=C_WHITE, font_size=8.8)
    add_kpi(s11, 0.35, 4.00, 2.42, 1.12, "IA + IoT", "Évolution technologique", "Tournées prédictives & capteurs", C_PRIMARY, C_MINT)
    add_kpi(s11, 2.93, 4.00, 2.42, 1.12, "Crédits CO2", "Monétisation climat", "Revenus carbone certifiés MRV", C_TEAL, C_WHITE)

    # =========================================================================
    # SLIDE 12 — D/ DÉPLOIEMENT : PILOTE CAMEROUN & ÉCOSYSTÈME PARTENAIRES
    # =========================================================================
    s12 = prs.slides.add_slide(blank)
    add_slide_chrome(
        s12, "D / ANCRAGE TERRAIN — PILOTE CAMEROUN",
        "Un Pilote Spécifique, Réaliste et Fédérateur (HYSACAM + Industriels)",
        "Pourquoi démarrer à Yaoundé rend notre vision d'expansion mondiale immédiatement crédible",
        12,
    )
    add_table(
        s12, 0.35, 1.04, 9.30, 3.10,
        ["Secteur", "Partenaires / Acheteurs cibles (Cameroun & International)", "Rôle dans la validation du pilote"],
        [
            ["Collecte urbaine", "HYSACAM (4 000–5 000 t/j au Cameroun)", "Opérateur pilote (10 points Yaoundé, flotte & agents trieurs)"],
            ["Boissons & Agro (PET)", "SABC (Brasseries), Source du Pays, UCB, Guinness, Nestlé CM", "Co-financement RSE/REP & récupération bouteilles PET/canettes"],
            ["Recyclage & Métaux", "NAMé Recycling, Plasticam, ALUCAM/SOCATRAL, PROMETAL, METAFRIQUE", "Acheteurs industriels garantis sur la marketplace B2B"],
            ["Distribution & Télécoms", "Carrefour, Super U, Santa Lucia · MTN, Orange, Camtel", "Points partenaires, éco-crédits, USSD/SMS & MoMo/OM"],
            ["BTP & Bailleurs Verts", "Eiffage, Razel, Sogea-Satom, Cimencam · CUY, FEICOM, AFD, GIZ, PNUD", "Reverse Logistics BTP & co-financements verts MRV"],
        ],
        col_widths=[1.80, 4.10, 3.40], font_size=8.1,
    )
    add_card(s12, 0.35, 4.28, 9.30, 0.86, "CONDITIONS DE PASSAGE À L'ÉCHELLE (GO / NO-GO À M12)", [
        "1) ≥ 25–30 % de baisse des dépôts sauvages mesurés  ·  2) ≥ 50 tonnes pesées et vendues sur la marketplace  ·  3) Rentabilité terrain prouvée pour l'opérateur et les agents trieurs.",
    ], header_color=C_TEAL, bg_color=C_MINT, font_size=8.9)

    # =========================================================================
    # SLIDE 13 — D/ EXÉCUTION : PLANNING CONCOURS, DÉMO MVP & VIDÉO
    # =========================================================================
    s13 = prs.slides.add_slide(blank)
    add_slide_chrome(
        s13, "D / EXÉCUTION — FEUILLE DE ROUTE CONCOURS",
        "Planning Maître : Documentation, Démo MVP Live & Vidéo Agorize",
        "Exécution rigoureuse jusqu'à la soumission Étape 1 (15 février 2027) et la Finale Eiffage",
        13,
    )
    add_table(
        s13, 0.35, 1.04, 9.30, 2.55,
        ["Jalon / Livrable", "Période", "Responsables", "Contenu livré"],
        [
            ["L1 · Documentation complète", "03 – 12 déc. 2026", "Ravel, Ngô Nam, William", "Cahiers des charges, Supply Chain/MRV, Emploi, Dossier HYSACAM"],
            ["L2 · Deck Concours v3 unifié", "12 – 20 déc. 2026", "Oumou (Nadia~), Ravel, Nam", "Présentation 14 slides charte unifiée + visuels IA"],
            ["L3 · Prototype Démo MVP Live", "21 déc. – 25 janv. 2027", "Ravel (Lead Dev), William, Oumou, Judith", "3 parcours live : Citoyen/Trieur + Back-office + Marketplace/BTP"],
            ["L4 · Vidéo Démo/Teasing 1080p", "26 janv. – 05 fév. 2027", "Ravel, Oumou (Nadia~), Tous (CM+VN)", "Vidéo 1 min 45–2 min sous-titrée FR intégrant démo live"],
            ["L5 · Publication page Agorize", "09 – 12 fév. 2027 (≤ 15 fév.)", "Ravel + audit des 5 membres", "Deck PDF + Vidéo + Lien Démo MVP + Questionnaire (ID 68322)"],
        ],
        col_widths=[2.15, 1.65, 2.15, 3.35], font_size=8.0,
    )
    add_card(s13, 0.35, 3.74, 9.30, 1.40, "LES 3 PARCOURS DÉMONTRÉS DANS NOTRE PROTOTYPE MVP (PRÉSENTÉ HONNÊTEMENT COMME PROTOTYPE)", [
        "Parcours 1 (Mobile + USSD) : Signalement photo/GPS par un citoyen + saisie d'un lot trié (PET/Alu) par un agent trieur au point de collecte.",
        "Parcours 2 (Back-office Opérateur/Commune) : Carte temps réel Yaoundé, affectation tournée optimisée et compteurs « Villes Propres ».",
        "Parcours 3 (Marketplace & Module BTP Eiffage) : Achat d'un lot recyclé + d'un lot surplus chantier (palettes/aciers) avec paiement simulé & certificat CO2.",
    ], header_color=C_PRIMARY, bg_color=C_MINT, font_size=8.7)

    # =========================================================================
    # SLIDE 14 — D/ ÉQUIPE : NOTRE ÉQUIPE INTERNATIONALE (5 MEMBRES + AVATARS)
    # =========================================================================
    s14 = prs.slides.add_slide(blank)
    add_slide_chrome(
        s14, "D / ÉQUIPE PORTEUSE INTERNATIONALE",
        "5 Talents Complémentaires — Cameroun (UY1 / Kernel Forge) & Vietnam (HCMUT)",
        "Une synergie unique entre génie logiciel full-stack, supply chain durable, design produit et ancrage terrain",
        14,
    )
    members = [
        ("Nghomsi F. Ravel", "Chef d'équipe & Lead Dev", "Cameroun · UY1 / Kernel Forge", "Architecture produit, Lead Dev Full-Stack, coordination & soumission Agorize", "avatar_ravel.png", C_PRIMARY),
        ("Ngô Xuan Nam", "Supply Chain & MRV", "Vietnam · HCMUT (Commerce)", "Supply Chain, Reverse Logistics BTP, durabilité, business analytics & audit MRV", "avatar_nam.png", C_TEAL),
        ("Meli William", "Backend & Modèle Terrain", "Cameroun · UY1 / Kernel Forge", "Backend API, bases de données, réseaux, USSD & modèle opérateur-recycleur", "avatar_william.png", C_SECOND),
        ("Oumou T. A. Rachid (Nadia~)", "Frontend, UI/UX & Design", "Cameroun · UY1 (Ingénieur)", "Frontend Web/Mobile (Flutter, React), Graphic Design, UI/UX & montage vidéo", "avatar_oumou.png", C_TEAL),
        ("Judith Oceanne", "Produit, QA & Terrain", "Cameroun · Fac. Informatique", "Tests QA du MVP, scénarios terrain, données pilotes & checklist qualité", "avatar_judith.png", C_PRIMARY),
    ]
    for idx, (name, role, org, desc, av_file, accent) in enumerate(members):
        x = 0.35 + idx * 1.89
        card = s14.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(1.06), Inches(1.76), Inches(3.22))
        card.fill.solid()
        card.fill.fore_color.rgb = C_WHITE
        card.line.color.rgb = C_BORDER
        card.line.width = Pt(0.8)

        top_bar = s14.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(1.06), Inches(1.76), Inches(0.10))
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = accent
        top_bar.line.fill.background()

        av_path = AVATARS / av_file
        if av_path.exists():
            s14.shapes.add_picture(str(av_path), Inches(x + 0.43), Inches(1.26), width=Inches(0.90), height=Inches(0.90))

        tb = s14.shapes.add_textbox(Inches(x + 0.08), Inches(2.24), Inches(1.60), Inches(1.98))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = 0

        p_n = tf.paragraphs[0]
        p_n.alignment = PP_ALIGN.CENTER
        rn = p_n.add_run()
        rn.text = name
        rn.font.name = "Calibri"
        rn.font.size = Pt(9.5)
        rn.font.bold = True
        rn.font.color.rgb = C_DARK

        p_r = tf.add_paragraph()
        p_r.alignment = PP_ALIGN.CENTER
        p_r.space_before = Pt(2)
        rr = p_r.add_run()
        rr.text = role
        rr.font.name = "Calibri"
        rr.font.size = Pt(8.5)
        rr.font.bold = True
        rr.font.color.rgb = accent

        p_o = tf.add_paragraph()
        p_o.alignment = PP_ALIGN.CENTER
        p_o.space_before = Pt(2)
        ro = p_o.add_run()
        ro.text = org
        ro.font.name = "Calibri"
        ro.font.size = Pt(7.5)
        ro.font.italic = True
        ro.font.color.rgb = C_MUTED

        p_d = tf.add_paragraph()
        p_d.alignment = PP_ALIGN.CENTER
        p_d.space_before = Pt(5)
        rd = p_d.add_run()
        rd.text = desc
        rd.font.name = "Calibri"
        rd.font.size = Pt(7.8)
        rd.font.color.rgb = C_DARK

    # Closing call-to-action bar
    cta = s14.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.35), Inches(4.42), Inches(9.30), Inches(0.72))
    cta.fill.solid()
    cta.fill.fore_color.rgb = C_PRIMARY
    cta.line.fill.background()
    ctb = s14.shapes.add_textbox(Inches(0.50), Inches(4.50), Inches(9.00), Inches(0.56))
    ctb.text_frame.word_wrap = True
    cp = ctb.text_frame.paragraphs[0]
    cp.alignment = PP_ALIGN.CENTER
    cr = cp.add_run()
    cr.text = "AVEC ÉCO-RESPONSABLE, FAISONS ENTRER CHAQUE VILLE ET CHAQUE CHANTIER DANS LA BOUCLE CIRCULAIRE.\nÉquipe ÉCO-RESPONSABLE (ID Agorize : 68322)  ·  Cameroun & Vietnam  ·  EcoSkills Challenge 2027 (Eiffage)"
    cr.font.name = "Calibri"
    cr.font.size = Pt(9.8)
    cr.font.bold = True
    cr.font.color.rgb = C_WHITE

    OUT_PPTX.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT_PPTX))
    print(f"OK  Rebuilt 100% uniform 14-slide Deck v3: {OUT_PPTX.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
