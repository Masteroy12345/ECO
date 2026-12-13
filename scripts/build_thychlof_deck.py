#!/usr/bin/env python3
"""
Construit le PowerPoint officiel sur-mesure pour la Direction Générale de THYCHLOF S.A.R.L. (12 slides) :
  - Logo Éco-Responsable + VRAI Logo Officiel THYCHLOF S.A.R.L. sur la couverture et chaque slide
  - Logo Kernel Forge sur couverture & slide contact
  - 5 véritables visuels IA intégrés
  - Design ultra-propre, clair et précis : PAS de liste détaillée de dépenses (celle-ci est
    intégralement détaillée dans les 2 Cahiers des Charges), mais une slide dédiée percutante
    comparant sur 1 an : Dépense annuelle THYCHLOF S.A.R.L. vs. Besoin système vs. Bénéfice rapporté.
"""

from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

ROOT = Path("/home/Eco-Responsable")
LOGO_ECO = ROOT / "assets" / "logos" / "logo_eco_responsable_transparent.png"
LOGO_PARTNER = ROOT / "assets" / "logos" / "logo_kernel_forge.png"
LOGO_KF = ROOT / "assets" / "logos" / "logo_kernel_forge.png"
VIS_IA = ROOT / "assets" / "visuels-ia"
OUT_THYCHLOF = ROOT / "02-implementation-cameroun-roadmap" / "Presentation_Officielle_Partenariat_THYCHLOF_SARL.pptx"

C_PRIMARY = RGBColor(0x1B, 0x5E, 0x20)
C_SECOND = RGBColor(0x2E, 0x7D, 0x32)
C_TEAL = RGBColor(0x0F, 0x76, 0x6E)
C_MINT = RGBColor(0xE8, 0xF5, 0xE9)
C_ZEBRA = RGBColor(0xF4, 0xF9, 0xF4)
C_BG = RGBColor(0xF8, 0xFA, 0xFC)
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
C_DARK = RGBColor(0x1E, 0x29, 0x3B)
C_MUTED = RGBColor(0x47, 0x55, 0x69)
C_BORDER = RGBColor(0xCB, 0xD5, 0xE1)
C_BADGE_TXT = RGBColor(0xBB, 0xF7, 0xD0)
C_RED = RGBColor(0xB9, 0x1C, 0x1C)
C_RED_BG = RGBColor(0xFE, 0xF2, 0xF2)

FOOTER_TXT = "ÉCO-RESPONSABLE × THYCHLOF S.A.R.L.  ·  Partenariat Pilote Salubrité & BTP — Yaoundé (Kernel Forge / UY1)"


def add_chrome(slide, title_text, subtitle_text, page_num, total_pages=12):
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(10), Inches(5.625))
    bg.fill.solid()
    bg.fill.fore_color.rgb = C_BG
    bg.line.fill.background()

    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(10), Inches(0.86))
    bar.fill.solid()
    bar.fill.fore_color.rgb = C_PRIMARY
    bar.line.fill.background()

    acc = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0.86), Inches(10), Inches(0.035))
    acc.fill.solid()
    acc.fill.fore_color.rgb = C_TEAL
    acc.line.fill.background()

    # Left: Logo Éco-Responsable
    if LOGO_ECO.exists():
        slide.shapes.add_picture(str(LOGO_ECO), Inches(0.20), Inches(0.11), height=Inches(0.64))

    # Right: Official THYCHLOF S.A.R.L. Logo inside a crisp white rounded badge
    if LOGO_PARTNER.exists():
        badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.18), Inches(0.14), Inches(1.62), Inches(0.58))
        badge.fill.solid()
        badge.fill.fore_color.rgb = C_WHITE
        badge.line.fill.background()
        slide.shapes.add_picture(str(LOGO_PARTNER), Inches(8.26), Inches(0.17), width=Inches(1.46))

    # Center: Title & Subtitle
    tb = slide.shapes.add_textbox(Inches(0.96), Inches(0.09), Inches(7.10), Inches(0.68))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    r1 = tf.paragraphs[0].add_run()
    r1.text = title_text
    r1.font.name = "Calibri"
    r1.font.size = Pt(15.2)
    r1.font.bold = True
    r1.font.color.rgb = C_WHITE

    r2 = tf.add_paragraph().add_run()
    r2.text = subtitle_text
    r2.font.name = "Calibri"
    r2.font.size = Pt(9.2)
    r2.font.color.rgb = C_BADGE_TXT

    # Footer
    fline = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.32), Inches(5.26), Inches(9.36), Inches(0.015))
    fline.fill.solid()
    fline.fill.fore_color.rgb = C_BORDER
    fline.line.fill.background()

    ftb = slide.shapes.add_textbox(Inches(0.32), Inches(5.30), Inches(7.9), Inches(0.24))
    ftb.text_frame.margin_left = ftb.text_frame.margin_top = 0
    fr = ftb.text_frame.paragraphs[0].add_run()
    fr.text = FOOTER_TXT
    fr.font.name = "Calibri"
    fr.font.size = Pt(7.8)
    fr.font.color.rgb = C_MUTED

    ptb = slide.shapes.add_textbox(Inches(8.55), Inches(5.30), Inches(1.13), Inches(0.24))
    ptb.text_frame.margin_right = ptb.text_frame.margin_top = 0
    pp = ptb.text_frame.paragraphs[0]
    pp.alignment = PP_ALIGN.RIGHT
    pr = pp.add_run()
    pr.text = f"{page_num:02d} / {total_pages:02d}"
    pr.font.name = "Calibri"
    pr.font.size = Pt(8.5)
    pr.font.bold = True
    pr.font.color.rgb = C_PRIMARY


def add_card(slide, left, top, width, height, title, bullets, header_color=C_PRIMARY, bg_color=C_WHITE, font_size=9.0):
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    box.fill.solid()
    box.fill.fore_color.rgb = bg_color
    box.line.color.rgb = C_BORDER
    box.line.width = Pt(0.75)

    hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(0.33))
    hdr.fill.solid()
    hdr.fill.fore_color.rgb = header_color
    hdr.line.fill.background()

    htb = slide.shapes.add_textbox(Inches(left + 0.11), Inches(top + 0.05), Inches(width - 0.22), Inches(0.24))
    htb.text_frame.word_wrap = True
    htb.text_frame.margin_left = htb.text_frame.margin_top = 0
    hr = htb.text_frame.paragraphs[0].add_run()
    hr.text = title
    hr.font.name = "Calibri"
    hr.font.size = Pt(10.0)
    hr.font.bold = True
    hr.font.color.rgb = C_WHITE

    btb = slide.shapes.add_textbox(Inches(left + 0.11), Inches(top + 0.39), Inches(width - 0.22), Inches(height - 0.43))
    btf = btb.text_frame
    btf.word_wrap = True
    btf.margin_left = btf.margin_top = btf.margin_right = 0
    for idx, b in enumerate(bullets):
        p = btf.paragraphs[0] if idx == 0 else btf.add_paragraph()
        p.space_after = Pt(3.5)
        r = p.add_run()
        r.text = f"▪  {b}"
        r.font.name = "Calibri"
        r.font.size = Pt(font_size)
        r.font.color.rgb = C_DARK


def add_kpi(slide, left, top, width, height, big_num, label, sub, accent=C_PRIMARY, bg=C_WHITE):
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    box.fill.solid()
    box.fill.fore_color.rgb = bg
    box.line.color.rgb = accent
    box.line.width = Pt(1.2)
    tb = slide.shapes.add_textbox(Inches(left + 0.12), Inches(top + 0.08), Inches(width - 0.24), Inches(height - 0.14))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = 0
    r1 = tf.paragraphs[0].add_run()
    r1.text = big_num
    r1.font.name = "Calibri"
    r1.font.size = Pt(18.5)
    r1.font.bold = True
    r1.font.color.rgb = accent
    r2 = tf.add_paragraph().add_run()
    r2.text = label
    r2.font.name = "Calibri"
    r2.font.size = Pt(9.5)
    r2.font.bold = True
    r2.font.color.rgb = C_DARK
    r3 = tf.add_paragraph().add_run()
    r3.text = sub
    r3.font.name = "Calibri"
    r3.font.size = Pt(8.2)
    r3.font.color.rgb = C_MUTED


def add_table(slide, left, top, width, height, headers, rows, col_widths=None, font_size=8.1):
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
    # SLIDE 01 — COUVERTURE OFFICIELLE : ÉCO-RESPONSABLE × THYCHLOF S.A.R.L. (AVEC 3 LOGOS)
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    bg = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(10), Inches(5.625))
    bg.fill.solid()
    bg.fill.fore_color.rgb = C_PRIMARY
    bg.line.fill.background()

    # Right AI visuals
    s1.shapes.add_picture(str(VIS_IA / "ia_hysacam_ville_propre_tri.jpg"), Inches(5.20), Inches(0.45), width=Inches(4.48), height=Inches(2.52))
    s1.shapes.add_picture(str(VIS_IA / "ia_valorisation_emplois_verts.jpg"), Inches(5.20), Inches(3.12), width=Inches(4.48), height=Inches(2.05))

    # Top-left Co-branding bar: Logo Eco-Responsable + "×" + Official Logo THYCHLOF S.A.R.L. (on crisp white pill)
    if LOGO_ECO.exists():
        s1.shapes.add_picture(str(LOGO_ECO), Inches(0.40), Inches(0.36), height=Inches(0.92))

    x_tb = s1.shapes.add_textbox(Inches(1.40), Inches(0.55), Inches(0.35), Inches(0.50))
    xr = x_tb.text_frame.paragraphs[0].add_run()
    xr.text = "×"
    xr.font.name = "Calibri"
    xr.font.size = Pt(24)
    xr.font.bold = True
    xr.font.color.rgb = C_BADGE_TXT

    if LOGO_PARTNER.exists():
        hpill = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.80), Inches(0.42), Inches(2.25), Inches(0.82))
        hpill.fill.solid()
        hpill.fill.fore_color.rgb = C_WHITE
        hpill.line.fill.background()
        s1.shapes.add_picture(str(LOGO_PARTNER), Inches(1.90), Inches(0.47), width=Inches(2.05))

    tb = s1.shapes.add_textbox(Inches(0.40), Inches(1.48), Inches(4.62), Inches(3.75))
    tf = tb.text_frame
    tf.word_wrap = True
    r0 = tf.paragraphs[0].add_run()
    r0.text = "PROPOSITION DE PARTENARIAT OPÉRATIONNEL · CAMEROUN"
    r0.font.name = "Calibri"
    r0.font.size = Pt(9.5)
    r0.font.bold = True
    r0.font.color.rgb = C_BADGE_TXT

    p1 = tf.add_paragraph()
    p1.space_before = Pt(6)
    r1 = p1.add_run()
    r1.text = "ÉCO-RESPONSABLE\nPOUR THYCHLOF S.A.R.L."
    r1.font.name = "Calibri"
    r1.font.size = Pt(25)
    r1.font.bold = True
    r1.font.color.rgb = C_WHITE

    p2 = tf.add_paragraph()
    p2.space_before = Pt(8)
    r2 = p2.add_run()
    r2.text = "Transformer la collecte urbaine en un moteur rentable de recyclage, d'emplois formels et de « Villes Propres » — en réduisant les coûts d'entretien et la dépendance aux paiements publics."
    r2.font.name = "Calibri"
    r2.font.size = Pt(11.0)
    r2.font.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)

    p3 = tf.add_paragraph()
    p3.space_before = Pt(14)
    r3 = p3.add_run()
    r3.text = (
        "Porteur : Collectif Kernel Forge (Université de Yaoundé I) & notre collaborateur vietnamien Ngô Xuan Nam (Supply Chain)\n"
        "Version internationale en cours de soumission au Tech Challenge EcoSkills 2027 (Eiffage / Agorize — ID 68322)"
    )
    r3.font.name = "Calibri"
    r3.font.size = Pt(8.8)
    r3.font.italic = True
    r3.font.color.rgb = C_BADGE_TXT

    # =========================================================================
    # SLIDE 02 — CONSTAT CHIFFRÉ SOURCÉ (CAMEROUN & THYCHLOF S.A.R.L.)
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    add_chrome(s2, "CONSTAT CHIFFRÉ SOURCÉ — CAMEROUN & THYCHLOF S.A.R.L.", "Sources réelles : EcoMatin, Proparco, Banque Mondiale (What a Waste 2.0), ONU-Habitat, DataReportal 2025", 2)
    add_kpi(s2, 0.32, 1.04, 4.55, 1.38, "4 000 – 5 000 t/j", "Collecte nationale THYCHLOF S.A.R.L.", "Dont ~2 700 t/j produites à Douala (Proparco / Cameroun-Eco)", C_PRIMARY, C_MINT)
    add_kpi(s2, 5.13, 1.04, 4.55, 1.38, "15 Mds FCFA / an", "Budget annuel nécessaire (Yaoundé)", "Contrats pluriannuels ~45,7 Mds / 5 ans (DG THYCHLOF S.A.R.L. / EcoMatin)", C_TEAL, C_WHITE)
    add_kpi(s2, 0.32, 2.58, 4.55, 1.38, "7,7 – 13 Mds FCFA", "Arriérés publics récurrents", "Pèsent directement sur l'entretien du parc (EcoMatin)", C_RED, C_RED_BG)
    add_kpi(s2, 5.13, 2.58, 4.55, 1.38, "< 4 % – 5 %", "Recyclage formel actuel", "> 80 % en décharge · Nkolfoulou saturée (ONU-Habitat / Banque Mondiale)", C_SECOND, C_WHITE)
    add_card(s2, 0.32, 4.12, 9.36, 1.00, "L'OPPORTUNITÉ STRATÉGIQUE POUR THYCHLOF S.A.R.L.", [
        "Passer d'un modèle dépendant à 100 % des paiements publics à un modèle hybride circulaire générant à la fois des économies de flotte (-25 % km) et des recettes privées récurrentes via le recyclage.",
    ], header_color=C_PRIMARY, bg_color=C_MINT, font_size=9.2)

    # =========================================================================
    # SLIDE 03 — CE QUE LE SYSTÈME COMPLET FAIT POUR THYCHLOF S.A.R.L.
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    add_chrome(s3, "CE QUE LE SYSTÈME COMPLET FAIT POUR THYCHLOF S.A.R.L.", "5 modules intégrés renforçant vos opérations sans s'y substituer — souveraineté exclusive de vos données", 3)
    add_card(s3, 0.32, 1.04, 4.55, 1.92, "1. COLLECTE PARTICIPATIVE & USSD/SMS", [
        "App Citoyen légère (< 15 Mo, 3G/4G) : signalement photo + GPS, horaires de passage et éco-crédits.",
        "Connexion Internet requise pour les alertes temps réel (avec synchronisation résiliente en cas de micro-coupure).",
        "Passerelle USSD (*XXX#) & SMS pour les téléphones basiques sans Internet (87,5 % pénétration mobile).",
    ], header_color=C_PRIMARY, bg_color=C_WHITE, font_size=8.9)
    add_card(s3, 5.13, 1.04, 4.55, 1.92, "2. APP AGENT TRIEUR & BACK-OFFICE THYCHLOF S.A.R.L.", [
        "Agents trieurs aux points de collecte : tri, pesée digitale et saisie des lots AVANT le passage du camion.",
        "Back-office THYCHLOF S.A.R.L. : carte thermique des points noirs, optimisation tournées (-25 % km), suivi flotte.",
        "Tableau de bord « Villes Propres » + données de flotte 100 % propriété de THYCHLOF S.A.R.L. (Loi n° 2024/017).",
    ], header_color=C_TEAL, bg_color=C_WHITE, font_size=8.9)
    add_card(s3, 0.32, 3.12, 9.36, 2.00, "3. MARKETPLACE CIRCULAIRE & MODÈLE « OPÉRATEUR-GROSSISTE » (TYPE CAMTEL)", [
        "À l'image de Camtel (infrastructure + vente directe face à MTN/Orange), THYCHLOF S.A.R.L. vend des lots pré-triés propres aux recycleurs tiers ET peut exploiter sa propre unité de valorisation/revente sur le marché.",
        "Paiements locaux intégrés : MTN Mobile Money, Orange Money, virement bancaire et facturation B2B sécurisée (Escrow).",
        "Module secondaire Réemploi Matériaux BTP activable sur les grands chantiers de Yaoundé & Douala (synergie Eiffage).",
    ], header_color=C_SECOND, bg_color=C_MINT, font_size=9.1)

    # =========================================================================
    # SLIDE 04 — MODÈLE OPÉRATIONNEL TERRAIN (TRI AVANT CAMION)
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    add_chrome(s4, "MODÈLE OPÉRATIONNEL TERRAIN : TRI AVANT PASSAGE DU CAMION", "Créer l'habitude du recyclage dès le jour 1 et alléger la décharge de Nkolfoulou", 4)
    add_framed_image(s4, VIS_IA / "ia_hysacam_ville_propre_tri.jpg", 0.32, 1.04, 5.35, 3.01)
    add_card(s4, 5.85, 1.04, 3.83, 4.08, "CHAÎNE QUOTIDIENNE EN 4 ÉTAPES", [
        "1. Citoyens & Commerces déposent aux points pilotes ou signalent via App (3G/4G) ou USSD/SMS.",
        "2. Agents Trieurs recrutés & équipés (EPI) trient et pèsent PET, PEHD, Alu, Ferraille et Carton AVANT le camion.",
        "3. Camions THYCHLOF S.A.R.L. optimisent leurs rotations (-25 % km) et réduisent le tonnage enfoui à Nkolfoulou.",
        "4. Double valorisation rentable : unité interne THYCHLOF S.A.R.L. (modèle Camtel) + Marketplace B2B.",
    ], header_color=C_PRIMARY, bg_color=C_WHITE, font_size=9.0)
    add_kpi(s4, 0.32, 4.20, 2.60, 0.92, "-25 %", "Km & Carburant flotte", "Tournées guidées par la donnée", C_PRIMARY, C_MINT)
    add_kpi(s4, 3.07, 4.20, 2.60, 0.92, "-30 %", "Dépôts sauvages actifs", "Cible pilote 12 mois (MRV)", C_TEAL, C_WHITE)

    # =========================================================================
    # SLIDE 05 — BENCHMARK SOLUTIONS EXISTANTES
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    add_chrome(s5, "BENCHMARK : SOLUTIONS EXISTANTES vs. ÉCO-RESPONSABLE", "Pourquoi notre solution complète et surpasse les initiatives isolées au Cameroun et en Afrique", 5)
    add_table(
        s5, 0.32, 1.04, 9.36, 4.04,
        ["Solution existante", "Ce qu'elle fait", "Ce qui lui manque", "Ce qu'ÉCO-RESPONSABLE apporte de mieux"],
        [
            ["NAMé Recycling (CM)", "Recyclage plastique ciblé", "Pas d'app citoyenne ni de gestion tournées THYCHLOF S.A.R.L.", "Devient un client acheteur alimenté par nos points de tri"],
            ["Wecyclers / Coliba", "Collecte ménages tricycles", "Déconnecté de l'opérateur historique & des mairies", "S'intègre directement au parc et aux tournées THYCHLOF S.A.R.L."],
            ["Mr. Green Africa (KE)", "Achat plastique informel", "Mono-matière plastique ; pas de back-office municipal", "Couvre tous les flux (plastique, métal, carton, verre, BTP)"],
            ["Apps Civic-Tech (UE)", "Signalement propreté", "0 FCFA de revenu recyclage ; 4G + smartphone requis", "Monétise les matières + USSD/SMS inclusif sans data"],
            ["Marketplaces BTP (UE)", "Réemploi matériaux BTP", "Ignore les déchets ménagers quotidiens", "2-en-1 : cœur ménager quotidien + module BTP Douala/Eiffage"],
        ],
        col_widths=[1.85, 1.95, 2.45, 3.11], font_size=8.2,
    )

    # =========================================================================
    # SLIDE 06 — PAGE DÉDIÉE : DÉPENSE ANNUELLE vs. BESOIN SYSTÈME vs. BÉNÉFICE RAPPORTÉ (1 AN)
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    add_chrome(
        s6,
        "COMPARAISON SUR 1 AN : DÉPENSE ANNUELLE vs. BESOIN SYSTÈME vs. BÉNÉFICE",
        "Un prototype An 1 à 4,8 M FCFA (0,032 % des dépenses annuelles) amorti en 3 à 6 mois par les économies & le recyclage",
        6,
    )
    # 3 big executive comparison pillars
    add_card(s6, 0.32, 1.04, 2.98, 2.55, "1. DÉPENSE ANNUELLE THYCHLOF S.A.R.L.", [
        "~15 000 000 000 FCFA / an pour la seule ville de Yaoundé (DG THYCHLOF S.A.R.L. / EcoMatin).",
        "Carburant diesel, entretien lourd des bennes, salaires collecte & enfouissement.",
        "0 FCFA de recette directe de recyclage aujourd'hui (centre de coût pur).",
    ], header_color=C_RED, bg_color=C_RED_BG, font_size=8.9)

    add_card(s6, 3.51, 1.04, 2.98, 2.55, "2. BESOIN PROTOTYPE AN 1", [
        "4 800 000 FCFA clé en main à Yaoundé (soit seulement 0,032 % de la dépense annuelle !).",
        "Calibré pour un démarrage léger (1 arrondissement, 5 points pilotes, faible charge).",
        "Coût récurrent SaaS/Cloud dès An 2 : 2 à 4 M FCFA/an (~0,02 % — détail dans le Cahier des Charges).",
    ], header_color=C_TEAL, bg_color=C_WHITE, font_size=8.9)

    add_card(s6, 6.70, 1.04, 2.98, 2.55, "3. BÉNÉFICE RAPPORTÉ À THYCHLOF S.A.R.L.", [
        "An 1 (1 seul arrond.) : 25 à 43 M FCFA (15–25 M économies km + 10–18 M recyclage) → AMORTI EN 3–6 MOIS !",
        "An 2 (échelle Yaoundé) : > 570 M FCFA / an (450–750 M économies + 120–200 M recyclage).",
        "An 3 (Yaoundé + Douala) : 500–800 M FCFA/an de recettes recyclage seules.",
    ], header_color=C_PRIMARY, bg_color=C_MINT, font_size=8.9)

    # Bottom visual impact bar
    add_framed_image(s6, VIS_IA / "ia_transformation_lineaire_vs_circulaire.jpg", 0.32, 3.74, 3.15, 1.38)
    add_card(s6, 3.65, 3.74, 6.03, 1.38, "CE QU'IL FAUT RETENIR POUR LA DIRECTION GÉNÉRALE", [
        "Pour 4,8 M FCFA (0,032 % de la dépense annuelle de Yaoundé), THYCHLOF S.A.R.L. teste sans risque une solution qui génère une trésorerie privée récurrente, absorbe les arriérés publics (7,7–13 Mds FCFA) et autofinance ses agents trieurs.",
        "Le détail complet de chaque dépense (forfait équipe en bloc unique, matériel, cloud) figure dans le Cahier des Charges joint.",
    ], header_color=C_SECOND, bg_color=C_WHITE, font_size=8.8)

    # =========================================================================
    # SLIDE 07 — COMMENT CHAQUE ACTEUR GAGNE DE L'ARGENT (ÉCOSYSTÈME VIABLE)
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    add_chrome(s7, "COMMENT CHAQUE ACTEUR GAGNE DE L'ARGENT DANS LA BOUCLE", "Un modèle gagnant-gagnant qui garantit l'adhésion durable des citoyens, trieurs, recycleurs et mairies", 7)
    add_table(
        s7, 0.32, 1.04, 9.36, 3.20,
        ["Acteur de la chaîne", "Comment il gagne de l'argent (ou économise)", "Bénéfice stratégique pour THYCHLOF S.A.R.L."],
        [
            ["THYCHLOF S.A.R.L. (Opérateur)", "Économies carburant/entretien (-25 % km) + vente lots triés & matières recyclées (modèle Camtel)", "Nouveau centre de profit privé + image modernisée"],
            ["Agents Trieurs & Valoris.", "Salaire fixe formel + prime variable au kilogramme trié et pesé", "Équipes motivées, fidélisées et productives"],
            ["Citoyens & Commerces", "Éco-crédits locaux + vente directe B2C payée par MTN MoMo / Orange Money", "Moins de dépôts sauvages & meilleur civisme"],
            ["Recycleurs & Industriels", "Matières déjà triées et propres moins chères que le vierge importé", "Débouché garanti et rapide pour les lots THYCHLOF S.A.R.L."],
            ["Entreprises BTP", "Revente des surplus de chantier + achat de matériaux réemployables", "Nouvelle clientèle B2B à forte marge (Yaoundé/Douala)"],
            ["Municipalités (CUY/CUD)", "Moins de curage d'urgence, vie Nkolfoulou prolongée, accès fonds verts MRV", "Soutien institutionnel fort & co-financements bailleurs"],
        ],
        col_widths=[1.95, 4.45, 2.96], font_size=8.0,
    )
    add_card(s7, 0.32, 4.36, 9.36, 0.78, "MONTAGE FINANCIER SOUPLE DU PILOTE", [
        "Le financement du pilote peut être co-porté entre THYCHLOF S.A.R.L. (apport terrain/matériel), les communes (CUY / FEICOM) et les bailleurs verts / concours (EcoSkills Challenge 2027, AFD, GIZ, PNUD).",
    ], header_color=C_TEAL, bg_color=C_MINT, font_size=8.9)

    # =========================================================================
    # SLIDE 08 — ENTREPRISES MOBILISABLES AVEC L'APPUI DE THYCHLOF S.A.R.L.
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    add_chrome(s8, "ENTREPRISES MOBILISABLES AVEC L'APPUI DE THYCHLOF S.A.R.L.", "La caution du leader national (4 000–5 000 t/j) fédère acheteurs industriels, marques RSE et bailleurs", 8)
    add_table(
        s8, 0.32, 1.04, 9.36, 3.55,
        ["Secteur", "Entreprises cibles pouvant adhérer avec l'appui de THYCHLOF S.A.R.L.", "Intérêt & Rôle dans l'écosystème"],
        [
            ["Boissons & Agro (PET/Alu)", "SABC (Brasseries du Cameroun), Source du Pays, UCB, Guinness, Nestlé Cameroun", "Co-financement RSE/REP & récupération traçable PET/canettes"],
            ["Recyclage & Plasturgie", "NAMé Recycling, Plasticam, unités locales de granulation", "Achat garanti de lots propres triés sur la marketplace"],
            ["Métallurgie & Sidérurgie", "ALUCAM / SOCATRAL, PROMETAL, METAFRIQUE", "Approvisionnement local en aluminium & ferraille recyclée"],
            ["Grande Distribution", "Carrefour Cameroun, Super U, Santa Lucia, Mahima, Dovv", "Points de dépôt partenaires & récompenses éco-crédits"],
            ["Télécoms & Mobile Money", "MTN Cameroon, Orange Cameroun, Camtel", "Passerelles USSD/SMS, paiements MoMo / OM & visibilité RSE"],
            ["BTP, Ciment & Bailleurs", "Eiffage (EcoSkills 2027), Razel, Sogea-Satom, Cimencam, Dangote · CUY, CUD, FEICOM, AFD, GIZ", "Reverse Logistics BTP, co-processing & co-financements verts MRV"],
        ],
        col_widths=[1.85, 4.10, 3.41], font_size=8.0,
    )
    tb8 = s8.shapes.add_textbox(Inches(0.32), Inches(4.68), Inches(9.36), Inches(0.42))
    tb8.text_frame.word_wrap = True
    r8 = tb8.text_frame.paragraphs[0].add_run()
    r8.text = "* Transparence : ces organisations sont identifiées comme acheteurs, partenaires industriels et bailleurs cibles présents au Cameroun (aucun contrat signé revendiqué à ce stade)."
    r8.font.name = "Calibri"
    r8.font.size = Pt(8.2)
    r8.font.italic = True
    r8.font.color.rgb = C_MUTED

    # =========================================================================
    # SLIDE 09 — APPORT MAJEUR SUR L'EMPLOI & « VILLES PROPRES »
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    add_chrome(s9, "APPORT MAJEUR SUR L'EMPLOI & INITIATIVES « VILLES PROPRES »", "Création d'emplois formels (trieurs, valorisation, collecte) et formalisation de la filière circulaire", 9)
    add_framed_image(s9, VIS_IA / "ia_valorisation_emplois_verts.jpg", 0.32, 1.04, 4.70, 2.64)
    add_table(
        s9, 5.20, 1.04, 4.48, 2.64,
        ["Palier (Cameroun)", "Trieurs & Valoris.", "Total Emplois"],
        [
            ["An 1 · Pilote Yaoundé", "30 – 50 directs", "180 – 250"],
            ["An 2 · Yaoundé (7 arr.)", "200 – 310 directs", "1 000 – 1 500+"],
            ["An 3 · Ydé + Douala", "500 – 750 directs", "2 500 – 3 750+"],
        ],
        col_widths=[1.76, 1.46, 1.26], font_size=8.3,
    )
    add_card(s9, 0.32, 3.84, 4.70, 1.30, "EMPLOIS FORMELS & REVENUS", [
        "Salaire fixe formel + prime au kg trié pour les agents trieurs (EPI fournis, sortie du secteur informel) et métiers verts en unité de recyclage.",
    ], header_color=C_PRIMARY, bg_color=C_MINT, font_size=8.8)
    add_card(s9, 5.20, 3.84, 4.48, 1.30, "APPUI AUX MAIRIES « VILLES PROPRES »", [
        "Preuves photo avant/après, réduction des inondations (caniveaux dégagés) et rapports MRV pour bailleurs AFD / GIZ / FEICOM.",
    ], header_color=C_TEAL, bg_color=C_WHITE, font_size=8.8)

    # =========================================================================
    # SLIDE 10 — LIMITES ASSUMÉES & MAÎTRISE DES RISQUES
    # =========================================================================
    s10 = prs.slides.add_slide(blank)
    add_chrome(s10, "LIMITES ASSUMÉES, RISQUES & MESURES D'ATTÉNUATION", "Une approche lucide, transparente et maîtrisée pour sécuriser l'engagement de THYCHLOF S.A.R.L.", 10)
    add_table(
        s10, 0.32, 1.04, 9.36, 4.04,
        ["Limite / Risque identifié", "Impact potentiel", "Réponse opérationnelle intégrée"],
        [
            ["Tri domestique non ancré", "Déchets déposés en vrac au départ", "Tri assisté par les agents trieurs aux points de collecte avant le camion + éco-crédits"],
            ["Connectivité 41,9 % & téléphones basiques", "Risque d'exclusion numérique", "App < 15 Mo optimisée 3G (sync résiliente, data requise pour alertes) + USSD/SMS sans data"],
            ["Pureté variable des lots triés", "Décote à la revente industrielle", "Formation trieurs, pesée + photos obligatoires, paiement Escrow libéré à validation physique"],
            ["Trésorerie initiale M1–M4", "Avance salaires & matériel", "Pilote limité à 1 arrondissement co-financé (bailleurs/concours) avant montée en charge"],
            ["Souveraineté des données flotte", "Sensibilité opérationnelle", "Données d'exploitation 100 % propriété de THYCHLOF S.A.R.L. · Conformité Loi n° 2024/017"],
            ["Stade actuel (prototype/pilote)", "Chiffres cibles à valider", "Protocole MRV auditable dès M0 (pesées, GPS) : 0 résultat non vérifié revendiqué"],
        ],
        col_widths=[2.35, 2.25, 4.76], font_size=8.2,
    )

    # =========================================================================
    # SLIDE 11 — VISION SUR 3 ANS & SYNERGIE ECOSKILLS 2027
    # =========================================================================
    s11 = prs.slides.add_slide(blank)
    add_chrome(s11, "VISION SUR 3 ANS (2027 – 2030) & SYNERGIE ECOSKILLS 2027", "Du pilote Yaoundé jusqu'au leadership national THYCHLOF S.A.R.L., puis duplication Afrique & International", 11)
    add_framed_image(s11, VIS_IA / "ia_ecosysteme_cameroun_afrique_monde.jpg", 0.32, 1.04, 5.00, 2.81)
    add_card(s11, 5.50, 1.04, 4.18, 1.28, "AN 1 (2027–2028) · PILOTE YAOUNDÉ", [
        "EcoSkills 2027 (Eiffage) → Pilote 1 arrondissement (10 points), 50 t valorisées, -30 % dépôts, -25 % km.",
    ], header_color=C_TEAL, bg_color=C_WHITE, font_size=8.8)
    add_card(s11, 5.50, 2.44, 4.18, 1.28, "AN 2 (2028–2029) · YAOUNDÉ + DOUALA", [
        "7 arrondissements Yaoundé (allègement Nkolfoulou) + Douala (BTP & grands comptes), 600–1 000 t, IA prédictive.",
    ], header_color=C_SECOND, bg_color=C_MINT, font_size=8.8)
    add_card(s11, 5.50, 3.84, 4.18, 1.28, "AN 3 (2029–2030) · AFRIQUE & MONDE", [
        "2 500+ t, 4 villes sec., crédits carbone MRV, duplication CEMAC/Afrique + ouverture Vietnam & Europe (Eiffage).",
    ], header_color=C_PRIMARY, bg_color=C_WHITE, font_size=8.8)
    add_kpi(s11, 0.32, 4.00, 2.42, 1.12, "IA + IoT", "Évolution technologique", "Tournées prédictives & capteurs", C_PRIMARY, C_MINT)
    add_kpi(s11, 2.90, 4.00, 2.42, 1.12, "Crédits CO2", "Revenus climatiques MRV", "Valorisation carbone certifiée", C_TEAL, C_WHITE)

    # =========================================================================
    # SLIDE 12 — BESOINS DU COLLECTIF KERNEL FORGE & PROCHAINE ÉTAPE
    # =========================================================================
    s12 = prs.slides.add_slide(blank)
    add_chrome(s12, "CE DONT NOTRE COLLECTIF A BESOIN & PROCHAINE ÉTAPE", "Une collaboration pragmatique pour lancer le pilote Yaoundé dès le second semestre 2027", 12)
    add_card(s12, 0.32, 1.04, 5.65, 4.08, "LES 6 APPUIS DONT KERNEL FORGE A BESOIN", [
        "1. Protocole d'Accord Pilote (MoU) & Lettre de Soutien THYCHLOF S.A.R.L. (crédibilité bailleurs & concours EcoSkills 2027).",
        "2. Désignation d'1 arrondissement pilote à Yaoundé (10 points) & 1 référent opérationnel THYCHLOF S.A.R.L..",
        "3. Co-financement du pilote (montage partagé THYCHLOF S.A.R.L. / CUY / FEICOM / bailleurs / concours — voir Cahier des Charges).",
        "4. Co-recrutement / mise à disposition des 20 à 30 agents trieurs pilotes sur les 10 points.",
        "5. Appui à l'ouverture des accès USSD/SMS (MTN/Orange/Camtel) & comptes marchands MoMo / OM.",
        "6. Mise en relation facilitée avec les industriels acheteurs (SABC, NAMé, ALUCAM, PROMETAL...).",
    ], header_color=C_PRIMARY, bg_color=C_WHITE, font_size=8.9)

    add_card(s12, 6.18, 1.04, 3.50, 2.20, "PROCHAINE ÉTAPE PROPOSÉE", [
        "Réunion de présentation de 45 min avec démonstration live du prototype Éco-Responsable.",
        "Choix conjoint de l'arrondissement pilote et signature du MoU.",
        "Lancement du pilote Yaoundé (Juil. 2027 – Juin 2028).",
    ], header_color=C_TEAL, bg_color=C_MINT, font_size=9.0)

    # Contact card with Kernel Forge logo
    cbox = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.18), Inches(3.38), Inches(3.50), Inches(1.74))
    cbox.fill.solid()
    cbox.fill.fore_color.rgb = C_WHITE
    cbox.line.color.rgb = C_BORDER
    if LOGO_KF.exists():
        s12.shapes.add_picture(str(LOGO_KF), Inches(6.30), Inches(3.54), height=Inches(1.38))
    ctb = s12.shapes.add_textbox(Inches(7.72), Inches(3.48), Inches(1.88), Inches(1.56))
    ctf = ctb.text_frame
    ctf.word_wrap = True
    ctf.margin_left = ctf.margin_top = 0
    rc1 = ctf.paragraphs[0].add_run()
    rc1.text = "COLLECTIF KERNEL FORGE"
    rc1.font.name = "Calibri"
    rc1.font.size = Pt(9.2)
    rc1.font.bold = True
    rc1.font.color.rgb = C_PRIMARY
    rc2 = ctf.add_paragraph().add_run()
    rc2.text = (
        "Tout le collectif technologique\nKernel Forge (Univ. Yaoundé I)\n"
        "Coordination & Lead Dev :\nNghomsi Feukouo Ravel\n\n"
        "Collaborateur international :\nNgô Xuan Nam (Vietnam —\nSupply Chain & Sustainability)"
    )
    rc2.font.name = "Calibri"
    rc2.font.size = Pt(7.9)
    rc2.font.color.rgb = C_DARK

    OUT_THYCHLOF.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT_THYCHLOF))
    print(f"OK  Built THYCHLOF S.A.R.L. Deck with Official THYCHLOF S.A.R.L. + Eco + Kernel Forge logos (12 slides): {OUT_THYCHLOF.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
