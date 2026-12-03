#!/usr/bin/env python3
"""
Génère DEUX nouveaux PowerPoints professionnels avec logos et VÉRITABLES visuels IA :
  1. 01-concours-ecoskills-2027/Presentation_Generale_Concours_EcoSkills2027_v3.pptx (16 slides)
  2. 02-implementation-cameroun-roadmap/Presentation_Officielle_Partenariat_HYSACAM.pptx (12 slides)
"""

import io
import re
import zipfile
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

ROOT = Path("/home/Eco-Responsable")
ARCHIVE = ROOT / "Archive.zip"
LOGO_PATH = ROOT / "assets" / "logos" / "logo_eco_responsable_transparent.png"
VIS_IA = ROOT / "assets" / "visuels-ia"

OUT_CONCOURS_V3 = ROOT / "01-concours-ecoskills-2027" / "Presentation_Generale_Concours_EcoSkills2027_v3.pptx"
OUT_HYSACAM = ROOT / "02-implementation-cameroun-roadmap" / "Presentation_Officielle_Partenariat_HYSACAM.pptx"

C_PRIMARY = RGBColor(0x1B, 0x5E, 0x20)
C_SECOND = RGBColor(0x2E, 0x7D, 0x32)
C_TEAL = RGBColor(0x0F, 0x76, 0x6E)
C_MINT = RGBColor(0xE8, 0xF5, 0xE9)
C_ZEBRA = RGBColor(0xF4, 0xF9, 0xF4)
C_DARK = RGBColor(0x1E, 0x29, 0x3B)
C_MUTED = RGBColor(0x47, 0x55, 0x69)
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
C_BG = RGBColor(0xF8, 0xFA, 0xFC)
C_LIGHT_GREEN = RGBColor(0xBB, 0xF7, 0xD0)
C_BORDER = RGBColor(0xCB, 0xD5, 0xE1)
C_RED = RGBColor(0xB9, 0x1C, 0x1C)
C_RED_BG = RGBColor(0xFE, 0xF2, 0xF2)


def add_chrome(slide, title_text, subtitle_text, footer_text, page_str):
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(10), Inches(5.625))
    bg.fill.solid()
    bg.fill.fore_color.rgb = C_BG
    bg.line.fill.background()

    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(10), Inches(0.84))
    bar.fill.solid()
    bar.fill.fore_color.rgb = C_PRIMARY
    bar.line.fill.background()

    if LOGO_PATH.exists():
        slide.shapes.add_picture(str(LOGO_PATH), Inches(0.20), Inches(0.10), height=Inches(0.64))

    tb = slide.shapes.add_textbox(Inches(0.98), Inches(0.08), Inches(8.8), Inches(0.68))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    r1 = tf.paragraphs[0].add_run()
    r1.text = title_text
    r1.font.name = "Calibri"
    r1.font.size = Pt(16.5)
    r1.font.bold = True
    r1.font.color.rgb = C_WHITE

    r2 = tf.add_paragraph().add_run()
    r2.text = subtitle_text
    r2.font.name = "Calibri"
    r2.font.size = Pt(9.6)
    r2.font.color.rgb = C_LIGHT_GREEN

    fline = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.32), Inches(5.27), Inches(9.36), Inches(0.015))
    fline.fill.solid()
    fline.fill.fore_color.rgb = C_BORDER
    fline.line.fill.background()

    ftb = slide.shapes.add_textbox(Inches(0.32), Inches(5.31), Inches(7.8), Inches(0.25))
    ftb.text_frame.margin_left = ftb.text_frame.margin_top = 0
    fr = ftb.text_frame.paragraphs[0].add_run()
    fr.text = footer_text
    fr.font.name = "Calibri"
    fr.font.size = Pt(8)
    fr.font.color.rgb = C_MUTED

    ptb = slide.shapes.add_textbox(Inches(8.5), Inches(5.31), Inches(1.18), Inches(0.25))
    ptb.text_frame.margin_right = ptb.text_frame.margin_top = 0
    pp = ptb.text_frame.paragraphs[0]
    pp.alignment = PP_ALIGN.RIGHT
    pr = pp.add_run()
    pr.text = page_str
    pr.font.name = "Calibri"
    pr.font.size = Pt(8.5)
    pr.font.bold = True
    pr.font.color.rgb = C_PRIMARY


def add_card(slide, left, top, width, height, title, bullets, header_color=C_SECOND, bg_color=C_WHITE, font_size=9.0):
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    box.fill.solid()
    box.fill.fore_color.rgb = bg_color
    box.line.color.rgb = C_BORDER
    box.line.width = Pt(0.75)

    hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(0.33))
    hdr.fill.solid()
    hdr.fill.fore_color.rgb = header_color
    hdr.line.fill.background()

    htb = slide.shapes.add_textbox(Inches(left + 0.10), Inches(top + 0.05), Inches(width - 0.20), Inches(0.24))
    htb.text_frame.word_wrap = True
    htb.text_frame.margin_left = htb.text_frame.margin_top = 0
    hr = htb.text_frame.paragraphs[0].add_run()
    hr.text = title
    hr.font.name = "Calibri"
    hr.font.size = Pt(10.2)
    hr.font.bold = True
    hr.font.color.rgb = C_WHITE

    btb = slide.shapes.add_textbox(Inches(left + 0.10), Inches(top + 0.39), Inches(width - 0.20), Inches(height - 0.43))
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


def add_kpi_tile(slide, left, top, width, height, big_num, label, sub, accent=C_PRIMARY, bg=C_WHITE):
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
    r1.font.size = Pt(17)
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
    r3.font.size = Pt(8.0)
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


def move_slide(prs, old_idx, new_idx):
    sld_ids = prs.slides._sldIdLst
    lst = list(sld_ids)
    el = lst[old_idx]
    sld_ids.remove(el)
    sld_ids.insert(new_idx, el)


def build_concours_v3():
    """Deck 1: PowerPoint Général Concours v3 (16 slides) avec véritables visuels IA."""
    with zipfile.ZipFile(ARCHIVE, "r") as z:
        prs = Presentation(io.BytesIO(z.read("Presentation_Eco_Responsable_EcoSkills2027.pptx")))
    blank = prs.slide_layouts[-1]
    ftr = "ÉCO-RESPONSABLE (ID 68322)  ·  ECO SKILLS CHALLENGE 2027 (Eiffage)  ·  Économie circulaire"

    # Slide A: Benchmark & UVP
    s1 = prs.slides.add_slide(blank)
    add_chrome(s1, "UVP & BENCHMARK : CE QUE NOTRE SOLUTION APPORTE DE MIEUX", "Cœur primaire (déchets ménagers & tri inclusif) + Modules stratégiques B2B & Reverse Logistics BTP (Eiffage)", ftr, "00 / 16")
    add_table(
        s1, 0.32, 0.98, 9.36, 3.30,
        ["Solution existante", "Positionnement actuel", "Limite principale", "Avantage décisif d'ÉCO-RESPONSABLE"],
        [
            ["NAMé Recycling (CM)", "Recyclage plastique PET/PEHD", "Ne digitalise pas la collecte municipale globale", "Partenaire complémentaire : nous l'alimentons en lots propres triés"],
            ["Wecyclers / Coliba (AF)", "Collecte incitative ménages", "Hors opérateur historique ; pas de flotte lourde ni BTP", "S'intègre à l'opérateur leader (HYSACAM) + tri aux points de collecte"],
            ["Mr. Green Africa (KE)", "Rachat plastique informel", "Mono-matière (plastique) ; réseau séparé", "Multi-flux (plastique, métal, carton, verre, BTP) sur une app unifiée"],
            ["FixMyStreet / DansMaRue", "Signalement propreté (UE)", "Coût pur pour la ville ; smartphone + 4G requis", "Transforme le signalement en revenus + canal USSD/SMS sans data"],
            ["Backacia / Excess Mat.", "Marketplace réemploi BTP (UE)", "Uniquement chantiers matures ; 0 déchet ménager", "Architecture modulaire 2-en-1 : ménager quotidien + Reverse Logistics BTP"],
        ],
        col_widths=[1.85, 2.05, 2.35, 3.11], font_size=8.0,
    )
    add_card(
        s1, 0.32, 4.38, 9.36, 0.80,
        "PROPOSITION DE VALEUR UNIQUE (UVP)",
        ["App légère (< 15 Mo, 3G/4G avec synchronisation résiliente & alertes temps réel) + USSD/SMS + Tri terrain créateur d'emplois + Modèle opérateur-recycleur (Camtel) + Extension BTP Eiffage."],
        header_color=C_TEAL, bg_color=C_MINT, font_size=8.8,
    )

    # Slide B: Reverse Logistics BTP (AI Visual + Eiffage Value)
    s2 = prs.slides.add_slide(blank)
    add_chrome(s2, "MODULE BTP & REVERSE LOGISTICS — SYNERGIE DIRECTE EIFFAGE", "Extension industrielle à forte marge : réemploi des surplus de chantiers & certificats carbone ESG", ftr, "00 / 16")
    s2.shapes.add_picture(str(VIS_IA / "ia_btp_reverse_logistics_eiffage.jpg"), Inches(0.32), Inches(1.00), width=Inches(5.40), height=Inches(3.04))
    add_card(s2, 5.90, 1.00, 3.78, 4.14, "POURQUOI EIFFAGE ?", [
        "Les déchets BTP représentent > 35 % des déchets en Europe (Commission européenne).",
        "Inventaire numérique des surplus (palettes bois, aciers, panneaux, équipements) avant benne tout-venant.",
        "Logistique inverse : mutualisation des retours à vide des camions chantiers.",
        "Certificats automatiques de réemploi & CO2 évité pour reporting ESG / REP.",
        "Déploiement SaaS marque blanche prêt pour l'Europe dès la Phase 3.",
    ], header_color=C_TEAL, bg_color=C_WHITE, font_size=8.9)
    add_kpi_tile(s2, 0.32, 4.18, 2.62, 0.96, "> 35 %", "Déchets BTP en Europe", "Source : Commission européenne", C_PRIMARY, C_MINT)
    add_kpi_tile(s2, 3.10, 4.18, 2.62, 0.96, "3 – 5 %", "Commission Marketplace", "Sur transactions B2B conclues", C_TEAL, C_WHITE)

    # Slide C: Rentabilité Entretien vs Recyclage (AI Split Visual + Real Sourced Numbers)
    s3 = prs.slides.add_slide(blank)
    add_chrome(s3, "RENTABILITÉ : ENTRETIEN CLASSIQUE vs. RECYCLAGE CIRCULAIRE", "Chiffres réels sourcés (EcoMatin, Proparco, Banque Mondiale) : transformer un coût pur en centre de profit", ftr, "00 / 16")
    s3.shapes.add_picture(str(VIS_IA / "ia_transformation_lineaire_vs_circulaire.jpg"), Inches(0.32), Inches(0.98), width=Inches(5.25), height=Inches(2.95))
    add_card(s3, 5.72, 0.98, 3.96, 4.16, "PREUVE FINANCIÈRE (PILOTE CAMEROUN)", [
        "Budget actuel Yaoundé : ~15 Mds FCFA/an · Arriérés publics : 7,7 à 13 Mds FCFA (EcoMatin).",
        "Investissement pilote Éco-Responsable : 24,2 M FCFA (36 890 €) = seulement 0,16 % du budget annuel.",
        "Double gain opérateur (Modèle Camtel) : -25 % km/carburant + vente directe matières recyclées.",
        "Revenus circulaires projetés : 10–18 M FCFA (An 1, 50 t) → 120–200 M (An 2) → 500–800 M (An 3).",
        "ROI estimé en 12 à 24 mois + autofinancement des emplois.",
    ], header_color=C_PRIMARY, bg_color=C_MINT, font_size=8.8)
    add_kpi_tile(s3, 0.32, 4.08, 2.55, 1.06, "0,16 %", "Du budget annuel Yaoundé", "24,2 M vs. 15 Mds FCFA", C_PRIMARY, C_WHITE)
    add_kpi_tile(s3, 3.02, 4.08, 2.55, 1.06, "12–24 mois", "ROI estimé opérateur", "Revenus privés récurrents", C_TEAL, C_WHITE)

    # Slide D: Comment chaque acteur gagne de l'argent & Emploi
    s4 = prs.slides.add_slide(blank)
    add_chrome(s4, "COMMENT CHAQUE ACTEUR GAGNE DE L'ARGENT & CRÉATION D'EMPLOIS", "Un modèle gagnant-gagnant appuyé par un écosystème réel d'entreprises et d'emplois verts formels", ftr, "00 / 16")
    add_table(
        s4, 0.32, 0.98, 9.36, 3.22,
        ["Acteur", "Comment il gagne de l'argent (ou économise)", "Impact Emploi & Villes Propres"],
        [
            ["Citoyens & Ménages", "Éco-crédits convertibles + vente directe B2C (Mobile Money / CB)", "Adoption durable du tri & quartiers propres"],
            ["Agents Trieurs", "Salaire fixe formel (opérateur) + prime au kg trié et pesé", "20–30 emplois directs dès le pilote (sortie informel)"],
            ["Agents Valorisation", "Salaires formels en unité de traitement (opérateur ou PME)", "10–20 emplois industriels verts dès An 1"],
            ["Opérateur (ex. HYSACAM)", "-25 % km/carburant + vente lots triés & matières recyclées (modèle Camtel)", "Réduit la dépendance aux paiements publics"],
            ["Recycleurs & BTP", "Matières propres locales moins chères + revente surplus chantiers", "Marges industrielles & baisse coûts décharge"],
            ["Municipalités", "Moins de curage d'urgence, vie Nkolfoulou prolongée, accès fonds verts MRV", "Pilotage chiffré « Villes Propres »"],
            ["Plateforme Éco-Resp.", "SaaS B2G/B2B + Commission 3–5 % Marketplace + Reporting ESG", "Croissance autonome & réplicable"],
        ],
        col_widths=[1.85, 4.45, 3.06], font_size=7.9,
    )
    add_card(
        s4, 0.32, 4.30, 9.36, 0.86,
        "ACTEURS INDUSTRIELS & INSTITUTIONNELS POUVANT VALIDER LA FILIÈRE",
        ["HYSACAM · NAMé Recycling · SABC · Source du Pays · UCB · ALUCAM/SOCATRAL · PROMETAL · METAFRIQUE · Eiffage · Razel · Cimencam · CUY/CUD · AFD · GIZ."],
        header_color=C_TEAL, bg_color=C_MINT, font_size=8.8,
    )

    # Slide E: Vision 3 ans & Expansion Globale (AI Isometric 3D Visual)
    s5 = prs.slides.add_slide(blank)
    add_chrome(s5, "VISION SUR 3 ANS (2027 – 2030) : CAMEROUN → AFRIQUE → MONDE", "Un pilote réaliste au Cameroun comme tremplin vers le leadership africain et l'ouverture internationale", ftr, "00 / 16")
    s5.shapes.add_picture(str(VIS_IA / "ia_ecosysteme_cameroun_afrique_monde.jpg"), Inches(0.32), Inches(1.00), width=Inches(5.05), height=Inches(2.84))
    add_card(s5, 5.55, 1.00, 4.13, 1.30, "AN 1 (2027–2028) · PILOTE YAOUNDÉ", [
        "1 arrondissement (10 points), 50 t valorisées, 180–250 emplois impactés, validation KPIs MRV & EcoSkills 2027.",
    ], header_color=C_TEAL, bg_color=C_WHITE, font_size=8.8)
    add_card(s5, 5.55, 2.42, 4.13, 1.30, "AN 2 (2028–2029) · YAOUNDÉ + DOUALA", [
        "7 arrondissements Yaoundé + Douala (module BTP), 600–1 000 t valorisées, 1 000–1 500+ emplois, IA prédictive.",
    ], header_color=C_SECOND, bg_color=C_MINT, font_size=8.8)
    add_card(s5, 5.55, 3.84, 4.13, 1.30, "AN 3 (2029–2030) · AFRIQUE & MONDE", [
        "2 500+ t, 2 500–3 750 emplois, crédits carbone MRV, CEMAC/Afrique + Vietnam (HCMUT) & Europe (Eiffage).",
    ], header_color=C_PRIMARY, bg_color=C_WHITE, font_size=8.8)
    add_kpi_tile(s5, 0.32, 3.98, 2.45, 1.16, "2 500+ t", "Valorisées à An 3", "Traçabilité MRV complète", C_PRIMARY, C_MINT)
    add_kpi_tile(s5, 2.92, 3.98, 2.45, 1.16, "3 750", "Emplois impactés An 3", "Trieurs, recycleurs, collecte", C_TEAL, C_WHITE)

    # Slide F: Méthodologie MRV & Planning Concours (Démo MVP + Vidéo)
    s6 = prs.slides.add_slide(blank)
    add_chrome(s6, "MÉTHODOLOGIE MRV AUDITABLE & PLANNING LIVRABLES CONCOURS", "Des hypothèses mesurables dès M0 et un calendrier précis jusqu'à la soumission Agorize (15 fév. 2027)", ftr, "00 / 16")
    add_table(
        s6, 0.32, 0.98, 9.36, 2.25,
        ["Objectif Pilote (12 mois)", "Baseline M0", "Méthode de Mesure & Vérification (MRV)"],
        [
            ["-30 % dépôts sauvages", "Cartographie GPS + photos des points noirs à M0", "Suivi mensuel back-office : dépôts > 48h & délai d'intervention"],
            ["-25 % km de collecte", "Relevé kilométrique des tournées fixes sur 30 jours", "Tracking GPS bennes : ratio km / tonne avant vs. après"],
            ["50 t valorisées (An 1)", "~140 kg/jour sur 10 points (~14 kg/point/jour)", "Pesée digitale systématique + bordereaux signés marketplace"],
            ["CO2 évité (calculé)", "Facteurs ADEME / GIEC + diesel (2,68 kg CO2e/L)", "CO2 = Σ(Poids × Facteur) + (Litres_diesel_économisés × 2,68)"],
        ],
        col_widths=[1.95, 3.25, 4.16], font_size=8.0,
    )
    add_card(s6, 0.32, 3.38, 4.52, 1.76, "PLANNING DÉMO MVP & VIDÉO (AGORIZE)", [
        "Déc. 2026 : Documentation complète + Deck v3 finalisé.",
        "21 déc. – 25 janv. 2027 : Réalisation Démo MVP live.",
        "26 janv. – 05 fév. 2027 : Vidéo Démo 1080p sous-titrée FR.",
        "09 – 12 fév. 2027 : Soumission complète sur Agorize (≤ 15 fév.).",
    ], header_color=C_PRIMARY, bg_color=C_MINT, font_size=8.8)
    add_card(s6, 5.16, 3.38, 4.52, 1.76, "GOUVERNANCE ÉQUIPE (5 MEMBRES — CM & VN)", [
        "Ravel (Chef d'équipe & Lead Dev) : Architecture & Full-Stack.",
        "Ngô Xuan Nam (Vietnam) : Supply Chain, Reverse Logistics & MRV.",
        "Meli William : Backend, BDD & Modèle Opérateur (Camtel).",
        "Oumou (Nadia~) : Frontend, UI/UX & Design · Judith : QA & Terrain.",
    ], header_color=C_TEAL, bg_color=C_WHITE, font_size=8.8)

    # Reorder logically (16 slides)
    move_slide(prs, 10, 5)   # UVP & Benchmark
    move_slide(prs, 11, 6)   # Module BTP Eiffage
    move_slide(prs, 13, 9)   # Revenus par acteur & Emploi
    move_slide(prs, 12, 10)  # Rentabilité Entretien vs Recyclage
    move_slide(prs, 15, 12)  # MRV & Planning Concours
    move_slide(prs, 15, 13)  # Vision 3 ans & Expansion

    total = len(prs.slides)
    for idx, slide in enumerate(prs.slides, 1):
        for sh in slide.shapes:
            if sh.has_text_frame:
                for p in sh.text_frame.paragraphs:
                    for r in p.runs:
                        if re.fullmatch(r"\d{2}\s*/\s*\d{2}", r.text.strip()):
                            r.text = f"{idx:02d} / {total:02d}"
                        if idx == total:
                            if "Oumou" in r.text and "Nadia" not in r.text:
                                r.text = r.text.replace("Oumou", "Oumou (Nadia~)")
                            if "Architecture produit" in r.text:
                                r.text = r.text.replace("Architecture produit", "Lead Dev & Architecture")

    OUT_CONCOURS_V3.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT_CONCOURS_V3))
    print(f"OK  Saved Deck 1 (Concours v3 with AI visuals, {total} slides): {OUT_CONCOURS_V3.relative_to(ROOT)}")


def build_hysacam_deck():
    """Deck 2: PowerPoint Spécial HYSACAM (12 slides) avec véritables visuels IA et logo."""
    prs = Presentation()
    prs.slide_width = Inches(10.0)
    prs.slide_height = Inches(5.625)
    blank = prs.slide_layouts[6]
    ftr = "ÉCO-RESPONSABLE × HYSACAM  ·  Proposition de Partenariat Pilote Cameroun (Kernel Forge / UY1)"

    # Slide 01: Cover Institutionnelle HYSACAM avec Visuel IA Hero
    s1 = prs.slides.add_slide(blank)
    bg = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(10), Inches(5.625))
    bg.fill.solid()
    bg.fill.fore_color.rgb = C_PRIMARY
    bg.line.fill.background()
    s1.shapes.add_picture(str(VIS_IA / "ia_hysacam_ville_propre_tri.jpg"), Inches(5.15), Inches(0.55), width=Inches(4.55), height=Inches(2.56))
    s1.shapes.add_picture(str(VIS_IA / "ia_valorisation_emplois_verts.jpg"), Inches(5.15), Inches(3.26), width=Inches(4.55), height=Inches(1.90))
    if LOGO_PATH.exists():
        s1.shapes.add_picture(str(LOGO_PATH), Inches(0.42), Inches(0.40), height=Inches(1.00))
    tb = s1.shapes.add_textbox(Inches(0.42), Inches(1.55), Inches(4.55), Inches(3.65))
    tf = tb.text_frame
    tf.word_wrap = True
    r0 = tf.paragraphs[0].add_run()
    r0.text = "PROPOSITION DE PARTENARIAT OPÉRATIONNEL · CAMEROUN"
    r0.font.name = "Calibri"
    r0.font.size = Pt(9.8)
    r0.font.bold = True
    r0.font.color.rgb = C_LIGHT_GREEN

    p1 = tf.add_paragraph()
    p1.space_before = Pt(8)
    r1 = p1.add_run()
    r1.text = "ÉCO-RESPONSABLE × HYSACAM"
    r1.font.name = "Calibri"
    r1.font.size = Pt(23)
    r1.font.bold = True
    r1.font.color.rgb = C_WHITE

    p2 = tf.add_paragraph()
    p2.space_before = Pt(8)
    r2 = p2.add_run()
    r2.text = "Transformer la collecte des déchets urbains au Cameroun en un moteur rentable de recyclage, d'emplois formels et de « Villes Propres »."
    r2.font.name = "Calibri"
    r2.font.size = Pt(11.5)
    r2.font.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)

    p3 = tf.add_paragraph()
    p3.space_before = Pt(14)
    r3 = p3.add_run()
    r3.text = (
        "Collectif Kernel Forge (UY1) · Lead Dev : Nghomsi Feukouo Ravel\n"
        "Mention Internationale : Version complète en cours de soumission au Tech Challenge EcoSkills 2027 (Eiffage / Agorize — ID 68322)"
    )
    r3.font.name = "Calibri"
    r3.font.size = Pt(9.0)
    r3.font.italic = True
    r3.font.color.rgb = C_LIGHT_GREEN

    # Slide 02: Constat Chiffré Sourcé Cameroun & HYSACAM
    s2 = prs.slides.add_slide(blank)
    add_chrome(s2, "CONSTAT CHIFFRÉ SOURCÉ — CAMEROUN & HYSACAM", "Sources réelles : EcoMatin, Proparco, Banque Mondiale (What a Waste 2.0), ONU-Habitat, DataReportal 2025", ftr, "02 / 12")
    add_kpi_tile(s2, 0.32, 1.00, 4.55, 1.42, "4 000 – 5 000 t/j", "Collecte nationale HYSACAM", "Dont ~2 700 t/j produites à Douala (Proparco / Cameroun-Eco)", C_PRIMARY, C_MINT)
    add_kpi_tile(s2, 5.13, 1.00, 4.55, 1.42, "15 Mds FCFA / an", "Budget annuel nécessaire (Yaoundé)", "Contrats pluriannuels ~45,7 Mds / 5 ans (DG HYSACAM / EcoMatin)", C_TEAL, C_WHITE)
    add_kpi_tile(s2, 0.32, 2.58, 4.55, 1.42, "7,7 – 13 Mds FCFA", "Arriérés publics récurrents", "Pèsent directement sur l'entretien du parc (EcoMatin)", C_RED, C_RED_BG)
    add_kpi_tile(s2, 5.13, 2.58, 4.55, 1.42, "< 4 % – 5 %", "Recyclage formel actuel", "> 80 % en décharge · Nkolfoulou saturée (ONU-Habitat / Banque Mondiale)", C_SECOND, C_WHITE)
    add_card(s2, 0.32, 4.16, 9.36, 0.98, "LEVIER STRATÉGIQUE IMMÉDIAT POUR HYSACAM", [
        "Pilote complet = 24,2 M FCFA (seulement 0,16 % du budget annuel de Yaoundé) : crée des recettes privées récurrentes via le recyclage pour sécuriser l'entretien flotte et réduire la dépendance aux paiements publics.",
    ], header_color=C_PRIMARY, bg_color=C_MINT, font_size=9.2)

    # Slide 03: Ce que le système complet fait
    s3 = prs.slides.add_slide(blank)
    add_chrome(s3, "CE QUE LE SYSTÈME COMPLET FAIT POUR HYSACAM", "5 modules intégrés renforçant vos opérations sans s'y substituer — souveraineté exclusive de vos données", ftr, "03 / 12")
    add_card(s3, 0.32, 1.00, 4.55, 1.95, "1. COLLECTE PARTICIPATIVE & USSD/SMS", [
        "App Citoyen légère (< 15 Mo, 3G/4G) : signalement photo + GPS, horaires de passage et éco-crédits.",
        "Connexion Internet requise pour les alertes temps réel (avec synchronisation résiliente en cas de micro-coupure).",
        "Passerelle USSD (*XXX#) & SMS pour téléphones basiques sans Internet (87,5 % pénétration mobile).",
    ], header_color=C_PRIMARY, bg_color=C_WHITE, font_size=8.9)
    add_card(s3, 5.13, 1.00, 4.55, 1.95, "2. APP AGENT TRIEUR & BACK-OFFICE HYSACAM", [
        "Agents trieurs aux points de collecte : tri, pesée digitale et saisie des lots AVANT le passage du camion.",
        "Back-office HYSACAM : carte thermique des points noirs, optimisation tournées (-25 % km), suivi flotte.",
        "Tableau de bord « Villes Propres » + données de flotte 100 % propriété de HYSACAM (Loi n° 2024/017).",
    ], header_color=C_TEAL, bg_color=C_WHITE, font_size=8.9)
    add_card(s3, 0.32, 3.12, 9.36, 2.00, "3. MARKETPLACE CIRCULAIRE & MODÈLE « OPÉRATEUR-GROSSISTE » (TYPE CAMTEL)", [
        "À l'image de Camtel (infrastructure + vente directe face à MTN/Orange), HYSACAM vend des lots pré-triés propres aux recycleurs tiers ET peut exploiter sa propre unité de valorisation/revente sur le marché.",
        "Paiements locaux intégrés : MTN Mobile Money, Orange Money, virement bancaire et facturation B2B avec Escrow.",
        "Module secondaire Réemploi Matériaux BTP activable sur les grands chantiers de Yaoundé & Douala (synergie Eiffage).",
    ], header_color=C_SECOND, bg_color=C_MINT, font_size=9.2)

    # Slide 04: Opérations Terrain (AI Visual HYSACAM Tri)
    s4 = prs.slides.add_slide(blank)
    add_chrome(s4, "MODÈLE OPÉRATIONNEL TERRAIN : TRI AVANT PASSAGE DU CAMION", "Créer l'habitude du recyclage sur le terrain dès le jour 1 et alléger la décharge de Nkolfoulou", ftr, "04 / 12")
    s4.shapes.add_picture(str(VIS_IA / "ia_hysacam_ville_propre_tri.jpg"), Inches(0.32), Inches(1.02), width=Inches(5.45), height=Inches(3.07))
    add_card(s4, 5.92, 1.02, 3.76, 4.10, "CHAÎNE QUOTIDIENNE EN 4 ÉTAPES", [
        "1. Citoyens & Commerces déposent aux points pilotes ou signalent via App (3G/4G) ou USSD/SMS.",
        "2. Agents Trieurs recrutés & équipés (EPI) trient et pèsent PET, PEHD, Alu, Ferraille et Carton AVANT le camion.",
        "3. Camions HYSACAM réduisent leurs km à vide (-25 %) et le tonnage enfoui à Nkolfoulou.",
        "4. Double valorisation rentable : unité interne HYSACAM (modèle Camtel) + Marketplace B2B.",
    ], header_color=C_PRIMARY, bg_color=C_WHITE, font_size=9.0)
    add_kpi_tile(s4, 0.32, 4.22, 2.65, 0.90, "-25 %", "Km & Carburant flotte", "Tournées guidées par la donnée", C_PRIMARY, C_MINT)
    add_kpi_tile(s4, 3.12, 4.22, 2.65, 0.90, "-30 %", "Dépôts sauvages actifs", "Cible pilote 12 mois (MRV)", C_TEAL, C_WHITE)

    # Slide 05: Benchmark Solutions Existantes
    s5 = prs.slides.add_slide(blank)
    add_chrome(s5, "BENCHMARK : SOLUTIONS EXISTANTES vs. ÉCO-RESPONSABLE", "Pourquoi notre positionnement complète et surpasse les initiatives isolées au Cameroun et en Afrique", ftr, "05 / 12")
    add_table(
        s5, 0.32, 1.02, 9.36, 4.05,
        ["Solution existante", "Ce qu'elle fait", "Ce qui lui manque", "Ce qu'ÉCO-RESPONSABLE apporte de mieux"],
        [
            ["NAMé Recycling (CM)", "Recyclage plastique ciblé", "Pas d'app citoyenne ni de gestion tournées HYSACAM", "Devient un client acheteur alimenté par nos points de tri"],
            ["Wecyclers / Coliba", "Collecte ménages tricycles", "Déconnecté de l'opérateur historique & des mairies", "S'intègre directement au parc et aux tournées HYSACAM"],
            ["Mr. Green Africa (KE)", "Achat plastique informel", "Mono-matière plastique ; pas de back-office municipal", "Couvre tous les flux (plastique, métal, carton, verre, BTP)"],
            ["Apps Civic-Tech (UE)", "Signalement propreté", "0 FCFA de revenu recyclage ; 4G + smartphone requis", "Monétise les matières + USSD/SMS inclusif sans data"],
            ["Marketplaces BTP (UE)", "Réemploi matériaux BTP", "Ignore les déchets ménagers quotidiens", "2-en-1 : cœur ménager quotidien + module BTP Douala/Eiffage"],
        ],
        col_widths=[1.85, 1.95, 2.45, 3.11], font_size=8.2,
    )

    # Slide 06: Bénéfice HYSACAM sur 1 An (Prise en charge App vs. Dépense Générale vs. Revenus)
    s6 = prs.slides.add_slide(blank)
    add_chrome(s6, "BÉNÉFICE HYSACAM SUR 1 AN : COÛT APP vs. DÉPENSE GÉNÉRALE & REVENUS", "La prise en charge de l'app (0,16 % des dépenses annuelles) est amortie dès l'An 1 par les économies & le recyclage", ftr, "06 / 12")
    s6.shapes.add_picture(str(VIS_IA / "ia_transformation_lineaire_vs_circulaire.jpg"), Inches(0.32), Inches(1.00), width=Inches(4.65), height=Inches(2.62))
    add_table(
        s6, 5.12, 1.00, 4.56, 2.95,
        ["Comparatif sur 1 An (Yaoundé)", "Montant (FCFA)", "% Dépense"],
        [
            ["Dépense générale / an (EcoMatin)", "~15 000 M", "100 %"],
            ["Prise en charge App + Pilote An 1", "24,2 M (ou 17 M)", "0,16 %"],
            ["Coût récurrent App dès An 2", "3,5 – 5 M / an", "0,03 %"],
            ["Bénéfice An 1 (1 arr. : km + 50t)", "25 – 43 M / an", "App amortie An 1"],
            ["Bénéfice An 2 (Yaoundé : km + 600t)", "> 570 M / an", "+3,8 % / an"],
        ],
        col_widths=[2.12, 1.32, 1.12], font_size=7.9,
    )
    add_card(s6, 0.32, 4.08, 9.36, 1.06, "CE QUE HYSACAM GAGNE CONCRÈTEMENT (ÉCONOMIES + RECYCLAGE)", [
        "1) Économies carburant/entretien (-25 % km) : 15–25 M FCFA dès An 1 (1 arr.) → 450–750 M FCFA/an à l'échelle Yaoundé.  2) Nouvelles recettes recyclage (PET 150–450 · Alu 400–800 FCFA/kg) : 10–18 M (An 1) → 120–200 M (An 2) → 500–800 M FCFA/an (An 3).",
    ], header_color=C_PRIMARY, bg_color=C_MINT, font_size=8.8)

    # Slide 07: Budget Pilote Détaillé (24,2 M FCFA)
    s7 = prs.slides.add_slide(blank)
    add_chrome(s7, "BUDGET DÉTAILLÉ DU PILOTE (12 MOIS · 1 ARRONDISSEMENT YAOUNDÉ)", "Transparence totale : création du système, travail de l'équipe, matériel terrain, cloud, USSD et formation", ftr, "07 / 12")
    add_table(
        s7, 0.32, 1.00, 9.36, 3.05,
        ["Poste budgétaire", "Détail complet inclus", "FCFA (XAF)", "EUR (€)", "Part"],
        [
            ["A. Système & Travail équipe", "Lead Dev (2,5M), Backend/API (2,5M), Frontend/UI (2,0M), Mobile (2,2M), USSD/MoMo (1,5M), QA/Loi 2024/017 (0,8M)", "11 500 000", "17 530 €", "47,5 %"],
            ["B. Matériel & Terrain", "15 smartphones durcis (1,5M), 10 balances (0,5M), 30 bacs pré-tri FR/EN (1,8M), 30 kits EPI (0,75M), 5 GPS (0,45M)", "5 000 000", "7 620 €", "20,7 %"],
            ["C. Cloud, USSD & Support An 1", "Cloud/SSL (1,0M), crédits USSD/data (1,2M), formation HYSACAM/trieurs (0,8M), campagne (1,2M), SLA (1,3M)", "5 500 000", "8 385 €", "22,7 %"],
            ["D. Provision imprévus (10 %)", "Marge de sécurité technique et déploiement terrain", "2 200 000", "3 355 €", "9,1 %"],
            ["TOTAL CLÉ EN MAIN (12 MOIS)", "Option « Pilote Logiciel Léger » (hors bacs/EPI déjà détenus par HYSACAM) : ~17 000 000 FCFA (~26 000 €)", "24 200 000", "36 890 €", "100 %"],
        ],
        col_widths=[2.05, 4.15, 1.25, 1.10, 0.81], font_size=7.9,
    )
    add_card(s7, 0.32, 4.20, 9.36, 0.94, "CO-FINANCEMENT SOUPLE PROPOSÉ À HYSACAM", [
        "Montage partageable entre HYSACAM (apport terrain/matériel), CUY / FEICOM et financements verts / prix concours (EcoSkills Challenge 2027, AFD, GIZ, PNUD).",
    ], header_color=C_TEAL, bg_color=C_MINT, font_size=9.0)

    # Slide 08: Entreprises Mobilisables avec l'Appui de HYSACAM
    s8 = prs.slides.add_slide(blank)
    add_chrome(s8, "ENTREPRISES MOBILISABLES AVEC L'APPUI DE HYSACAM", "La caution du leader national (4 000–5 000 t/j) fédère acheteurs industriels, grandes marques RSE et bailleurs", ftr, "08 / 12")
    add_table(
        s8, 0.32, 1.00, 9.36, 3.55,
        ["Secteur", "Entreprises cibles pouvant adhérer avec l'appui de HYSACAM", "Intérêt & Rôle dans l'écosystème"],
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
    tb8 = s8.shapes.add_textbox(Inches(0.32), Inches(4.65), Inches(9.36), Inches(0.45))
    tb8.text_frame.word_wrap = True
    r8 = tb8.text_frame.paragraphs[0].add_run()
    r8.text = "* Transparence : ces organisations sont identifiées comme acheteurs, partenaires industriels et bailleurs cibles présents au Cameroun (aucun contrat signé revendiqué à ce stade)."
    r8.font.name = "Calibri"
    r8.font.size = Pt(8.3)
    r8.font.italic = True
    r8.font.color.rgb = C_MUTED

    # Slide 09: Apport Emploi & Valorisation (AI Visual Facility)
    s9 = prs.slides.add_slide(blank)
    add_chrome(s9, "APPORT MAJEUR SUR L'EMPLOI & INITIATIVES « VILLES PROPRES »", "Création d'emplois formels (trieurs, valorisation, collecte) et formalisation de la filière circulaire", ftr, "09 / 12")
    s9.shapes.add_picture(str(VIS_IA / "ia_valorisation_emplois_verts.jpg"), Inches(0.32), Inches(1.00), width=Inches(4.75), height=Inches(2.67))
    add_table(
        s9, 5.22, 1.00, 4.46, 2.67,
        ["Palier (Cameroun)", "Trieurs & Valoris.", "Total Emplois"],
        [
            ["An 1 · Pilote Yaoundé", "30 – 50 directs", "180 – 250"],
            ["An 2 · Yaoundé (7 arr.)", "200 – 310 directs", "1 000 – 1 500+"],
            ["An 3 · Ydé + Douala", "500 – 750 directs", "2 500 – 3 750+"],
        ],
        col_widths=[1.75, 1.45, 1.26], font_size=8.3,
    )
    add_card(s9, 0.32, 3.82, 4.75, 1.32, "EMPLOIS FORMELS & REVENUS", [
        "Salaire fixe formel + prime au kg trié pour les agents trieurs (EPI fournis, sortie du secteur informel) et métiers verts en unité de recyclage.",
    ], header_color=C_PRIMARY, bg_color=C_MINT, font_size=8.8)
    add_card(s9, 5.22, 3.82, 4.46, 1.32, "APPUI AUX MAIRIES « VILLES PROPRES »", [
        "Preuves photo avant/après, réduction des inondations (caniveaux dégagés) et rapports MRV pour bailleurs AFD / GIZ / FEICOM.",
    ], header_color=C_TEAL, bg_color=C_WHITE, font_size=8.8)

    # Slide 10: Limites Assumées & Maîtrise des Risques
    s10 = prs.slides.add_slide(blank)
    add_chrome(s10, "LIMITES ASSUMÉES, RISQUES & MESURES D'ATTÉNUATION", "Une approche lucide, honnête et maîtrisée pour sécuriser l'engagement de HYSACAM", ftr, "10 / 12")
    add_table(
        s10, 0.32, 1.02, 9.36, 4.05,
        ["Limite / Risque identifié", "Impact potentiel", "Réponse opérationnelle intégrée"],
        [
            ["Tri domestique non ancré", "Déchets déposés en vrac au départ", "Tri assisté par les agents trieurs aux points de collecte avant le camion + éco-crédits"],
            ["Connectivité 41,9 % & téléphones basiques", "Risque d'exclusion numérique", "App < 15 Mo optimisée 3G (sync résiliente, data requise pour alertes) + USSD/SMS sans data"],
            ["Pureté variable des lots triés", "Décote à la revente industrielle", "Formation trieurs, pesée + photos obligatoires, paiement Escrow libéré à validation physique"],
            ["Trésorerie initiale M1–M4", "Avance salaires & matériel", "Pilote limité à 1 arrondissement co-financé (bailleurs/concours) avant montée en charge"],
            ["Souveraineté des données flotte", "Sensibilité opérationnelle", "Données d'exploitation 100 % propriété de HYSACAM · Conformité Loi n° 2024/017"],
            ["Stade actuel (prototype/pilote)", "Chiffres cibles à valider", "Protocole MRV auditable dès M0 (pesées, GPS) : 0 résultat non vérifié revendiqué"],
        ],
        col_widths=[2.35, 2.25, 4.76], font_size=8.2,
    )

    # Slide 11: Vision sur 3 Ans & Expansion (AI Isometric 3D Visual)
    s11 = prs.slides.add_slide(blank)
    add_chrome(s11, "VISION SUR 3 ANS (2027 – 2030) & SYNERGIE ECOSKILLS 2027", "Du pilote Yaoundé jusqu'au leadership national HYSACAM, puis duplication Afrique & International", ftr, "11 / 12")
    s11.shapes.add_picture(str(VIS_IA / "ia_ecosysteme_cameroun_afrique_monde.jpg"), Inches(0.32), Inches(1.00), width=Inches(5.05), height=Inches(2.84))
    add_card(s11, 5.55, 1.00, 4.13, 1.30, "AN 1 (2027–2028) · PILOTE YAOUNDÉ", [
        "EcoSkills 2027 (Eiffage) → Pilote 1 arrondissement (10 points), 50 t valorisées, -30 % dépôts, -25 % km.",
    ], header_color=C_TEAL, bg_color=C_WHITE, font_size=8.8)
    add_card(s11, 5.55, 2.42, 4.13, 1.30, "AN 2 (2028–2029) · YAOUNDÉ + DOUALA", [
        "7 arrondissements Yaoundé (allègement Nkolfoulou) + Douala (BTP & grands comptes), 600–1 000 t, IA prédictive.",
    ], header_color=C_SECOND, bg_color=C_MINT, font_size=8.8)
    add_card(s11, 5.55, 3.84, 4.13, 1.30, "AN 3 (2029–2030) · AFRIQUE & MONDE", [
        "2 500+ t, 4 villes sec., crédits carbone MRV, duplication CEMAC/Afrique + ouverture Vietnam & Europe (Eiffage).",
    ], header_color=C_PRIMARY, bg_color=C_WHITE, font_size=8.8)
    add_kpi_tile(s11, 0.32, 3.98, 2.45, 1.16, "IA + IoT", "Évolution technologique", "Tournées prédictives & capteurs", C_PRIMARY, C_MINT)
    add_kpi_tile(s11, 2.92, 3.98, 2.45, 1.16, "Crédits CO2", "Revenus climatiques MRV", "Valorisation carbone certifiée", C_TEAL, C_WHITE)

    # Slide 12: Besoins du Collectif & Prochaine Étape
    s12 = prs.slides.add_slide(blank)
    add_chrome(s12, "CE DONT NOTRE COLLECTIF A BESOIN & PROCHAINE ÉTAPE", "Une collaboration pragmatique pour lancer le pilote Yaoundé dès le second semestre 2027", ftr, "12 / 12")
    add_card(s12, 0.32, 1.00, 5.65, 4.10, "LES 6 APPUIS DONT KERNEL FORGE A BESOIN", [
        "1. Protocole d'Accord Pilote (MoU) & Lettre de Soutien HYSACAM (crédibilité bailleurs & concours EcoSkills 2027).",
        "2. Désignation d'1 arrondissement pilote à Yaoundé (10 points) & 1 référent opérationnel HYSACAM.",
        "3. Co-financement du pilote (17 à 24,2 M FCFA partagés HYSACAM / CUY / FEICOM / bailleurs / concours).",
        "4. Co-recrutement / mise à disposition des 20 à 30 agents trieurs pilotes sur les 10 points.",
        "5. Appui à l'ouverture des accès USSD/SMS (MTN/Orange/Camtel) & comptes marchands MoMo / OM.",
        "6. Mise en relation facilitée avec les industriels acheteurs (SABC, NAMé, ALUCAM, PROMETAL...).",
    ], header_color=C_PRIMARY, bg_color=C_WHITE, font_size=9.0)
    add_card(s12, 6.20, 1.00, 3.48, 2.25, "PROCHAINE ÉTAPE PROPOSÉE", [
        "Réunion de présentation de 45 min avec démonstration live du prototype Éco-Responsable.",
        "Choix conjoint de l'arrondissement pilote et signature du MoU.",
        "Lancement du pilote Yaoundé (Juil. 2027 – Juin 2028).",
    ], header_color=C_TEAL, bg_color=C_MINT, font_size=9.0)
    add_card(s12, 6.20, 3.42, 3.48, 1.68, "CONTACT & ÉQUIPE PORTEUSE", [
        "Nghomsi Feukouo Ravel — Chef d'équipe & Lead Dev (Kernel Forge / UY1).",
        "Équipe CM/VN : Ravel · Meli William · Oumou (Nadia~) · Ngô Xuan Nam · Judith Oceanne.",
    ], header_color=C_SECOND, bg_color=C_WHITE, font_size=8.8)

    OUT_HYSACAM.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT_HYSACAM))
    print(f"OK  Saved Deck 2 (Spécial HYSACAM with AI visuals, {len(prs.slides)} slides): {OUT_HYSACAM.relative_to(ROOT)}")


if __name__ == "__main__":
    build_concours_v3()
    build_hysacam_deck()
