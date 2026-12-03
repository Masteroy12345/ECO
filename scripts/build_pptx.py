#!/usr/bin/env python3
"""
Améliore le PowerPoint officiel de présentation du concours EcoSkills Challenge 2027
(Presentation_Eco_Responsable_EcoSkills2027.pptx) en conservant les 10 slides visuelles existantes
et en y intégrant 4 slides stratégiques issues de l'alignement d'équipe :
  1. Proposition de Valeur Unique (UVP) & Architecture Modulaire (Cœur Ménager + Modules BTP Eiffage)
  2. Flux de Matières, Tri aux Points de Collecte & Modèle Opérateur-Grossiste (type Camtel)
  3. Comment Chaque Acteur Gagne de l'Argent, Création d'Emplois & « Villes Propres »
  4. Pilote Cameroun Crédible, Méthodologie MRV & Expansion Cameroun → Afrique → Monde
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
OUT_PPTX = ROOT / "01-concours-ecoskills-2027" / "Presentation_Eco_Responsable_EcoSkills2027_v2_Amelioree.pptx"

C_PRIMARY = RGBColor(0x1B, 0x5E, 0x20)   # Deep Eco Green
C_SECOND = RGBColor(0x2E, 0x7D, 0x32)    # Eco Green
C_TEAL = RGBColor(0x0F, 0x76, 0x6E)      # Teal
C_MINT = RGBColor(0xE8, 0xF5, 0xE9)      # Soft Mint
C_ZEBRA = RGBColor(0xF4, 0xF9, 0xF4)     # Subtle Zebra
C_DARK = RGBColor(0x1E, 0x29, 0x3B)      # Slate Dark
C_MUTED = RGBColor(0x47, 0x55, 0x69)     # Muted Gray
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
C_BG = RGBColor(0xF8, 0xFA, 0xFC)


def add_header_footer(slide, title_text: str, subtitle_text: str, page_str: str):
    # Background rectangle
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(10), Inches(5.625))
    bg.fill.solid()
    bg.fill.fore_color.rgb = C_BG
    bg.line.fill.background()

    # Top bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(10), Inches(0.88))
    bar.fill.solid()
    bar.fill.fore_color.rgb = C_PRIMARY
    bar.line.fill.background()

    if LOGO_PATH.exists():
        slide.shapes.add_picture(str(LOGO_PATH), Inches(0.22), Inches(0.11), height=Inches(0.66))

    tb = slide.shapes.add_textbox(Inches(1.02), Inches(0.10), Inches(8.7), Inches(0.70))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p1 = tf.paragraphs[0]
    r1 = p1.add_run()
    r1.text = title_text
    r1.font.name = "Calibri"
    r1.font.size = Pt(18)
    r1.font.bold = True
    r1.font.color.rgb = C_WHITE

    p2 = tf.add_paragraph()
    r2 = p2.add_run()
    r2.text = subtitle_text
    r2.font.name = "Calibri"
    r2.font.size = Pt(10)
    r2.font.color.rgb = RGBColor(0xBB, 0xF7, 0xD0)

    # Bottom bar
    fline = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.35), Inches(5.26), Inches(9.3), Inches(0.015))
    fline.fill.solid()
    fline.fill.fore_color.rgb = RGBColor(0xCB, 0xD5, 0xE1)
    fline.line.fill.background()

    ftb = slide.shapes.add_textbox(Inches(0.35), Inches(5.30), Inches(7.5), Inches(0.25))
    ftf = ftb.text_frame
    ftf.margin_left = ftf.margin_top = 0
    fp = ftf.paragraphs[0]
    fr = fp.add_run()
    fr.text = "ÉCO-RESPONSABLE (ID 68322)  ·  ECO SKILLS CHALLENGE 2027 (Eiffage)  ·  Économie circulaire"
    fr.font.name = "Calibri"
    fr.font.size = Pt(8)
    fr.font.color.rgb = C_MUTED

    ptb = slide.shapes.add_textbox(Inches(8.5), Inches(5.30), Inches(1.15), Inches(0.25))
    ptf = ptb.text_frame
    ptf.margin_right = ptf.margin_top = 0
    pp = ptf.paragraphs[0]
    pp.alignment = PP_ALIGN.RIGHT
    pr = pp.add_run()
    pr.text = page_str
    pr.font.name = "Calibri"
    pr.font.size = Pt(8.5)
    pr.font.bold = True
    pr.font.color.rgb = C_PRIMARY


def add_card(slide, left, top, width, height, title, bullets, header_color=C_SECOND, bg_color=C_WHITE):
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    box.fill.solid()
    box.fill.fore_color.rgb = bg_color
    box.line.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)
    box.line.width = Pt(0.75)

    hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(0.36))
    hdr.fill.solid()
    hdr.fill.fore_color.rgb = header_color
    hdr.line.fill.background()

    htb = slide.shapes.add_textbox(Inches(left + 0.12), Inches(top + 0.05), Inches(width - 0.24), Inches(0.28))
    htf = htb.text_frame
    htf.word_wrap = True
    htf.margin_left = htf.margin_top = 0
    hp = htf.paragraphs[0]
    hr = hp.add_run()
    hr.text = title
    hr.font.name = "Calibri"
    hr.font.size = Pt(11)
    hr.font.bold = True
    hr.font.color.rgb = C_WHITE

    btb = slide.shapes.add_textbox(Inches(left + 0.12), Inches(top + 0.42), Inches(width - 0.24), Inches(height - 0.48))
    btf = btb.text_frame
    btf.word_wrap = True
    btf.margin_left = btf.margin_top = btf.margin_right = 0
    for idx, b in enumerate(bullets):
        p = btf.paragraphs[0] if idx == 0 else btf.add_paragraph()
        p.space_after = Pt(4)
        r = p.add_run()
        r.text = f"▪  {b}"
        r.font.name = "Calibri"
        r.font.size = Pt(9.5)
        r.font.color.rgb = C_DARK


def add_styled_table(slide, left, top, width, height, headers, rows, col_widths=None, font_size=8.3):
    tbl_shape = slide.shapes.add_table(1 + len(rows), len(headers), Inches(left), Inches(top), Inches(width), Inches(height))
    tbl = tbl_shape.table
    if col_widths:
        for i, cw in enumerate(col_widths):
            tbl.columns[i].width = Inches(cw)
    # Header
    for j, h in enumerate(headers):
        cell = tbl.cell(0, j)
        cell.fill.solid()
        cell.fill.fore_color.rgb = C_PRIMARY
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        r = p.add_run()
        r.text = h
        r.font.name = "Calibri"
        r.font.size = Pt(font_size + 0.4)
        r.font.bold = True
        r.font.color.rgb = C_WHITE
    # Rows
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            cell = tbl.cell(i + 1, j)
            cell.fill.solid()
            cell.fill.fore_color.rgb = C_ZEBRA if i % 2 == 1 else C_WHITE
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            r = p.add_run()
            r.text = val
            r.font.name = "Calibri"
            r.font.size = Pt(font_size)
            r.font.bold = (j == 0)
            r.font.color.rgb = C_PRIMARY if j == 0 else C_DARK


def move_slide(prs, old_index, new_index):
    xml_slides = prs.slides._sldIdLst
    slides = list(xml_slides)
    el = slides[old_index]
    xml_slides.remove(el)
    xml_slides.insert(new_index, el)


def main():
    with zipfile.ZipFile(ARCHIVE, "r") as z:
        pptx_bytes = z.read("Presentation_Eco_Responsable_EcoSkills2027.pptx")

    prs = Presentation(io.BytesIO(pptx_bytes))
    blank_layout = prs.slide_layouts[-1]

    # --- NEW SLIDE 1: UVP & Architecture Modulaire (Cœur Ménager + Modules Eiffage BTP) ---
    s_uvp = prs.slides.add_slide(blank_layout)
    add_header_footer(
        s_uvp,
        "PROPOSITION DE VALEUR UNIQUE (UVP) & ARCHITECTURE MODULAIRE",
        "Un cœur vital (déchets ménagers & tri inclusif) amplifié par des modules stratégiques B2B & BTP (Eiffage)",
        "06 / 14",
    )
    add_card(
        s_uvp, 0.35, 1.05, 4.5, 1.65,
        "NIVEAU 1 — CŒUR PRIMAIRE : DÉCHETS MÉNAGERS",
        [
            "Conçu pour les pays où le tri domestique n'est pas encore acquis.",
            "Signalement citoyen inclusif : App mobile légère (3G/4G) + USSD/SMS.",
            "Tri assisté aux points de collecte avant passage des camions.",
        ],
        header_color=C_PRIMARY, bg_color=C_MINT,
    )
    add_card(
        s_uvp, 5.15, 1.05, 4.5, 1.65,
        "NIVEAU 2 — MODULES COMPLÉMENTAIRES (EIFFAGE)",
        [
            "Marketplace circulaire B2B/B2C multi-paiements (Mobile Money / CB / SEPA).",
            "Module Réemploi Chantiers & Logistique Inverse (Reverse Logistics BTP).",
            "Certificats de valorisation & Reporting ESG/REP automatisé.",
        ],
        header_color=C_TEAL, bg_color=C_WHITE,
    )
    add_styled_table(
        s_uvp, 0.35, 2.86, 9.3, 2.25,
        ["Critère différenciant", "Apps Civic-Tech classiques", "Marketplaces B2B classiques", "ÉCO-RESPONSABLE"],
        [
            ["Chaîne couverte", "Signalement seul", "Revente B2B seule", "Chaîne unifiée : Signalement → Tri → Collecte → Revente"],
            ["Accessibilité", "Smartphone + 4G requis", "Web desktop B2B", "App < 15 Mo sobre en data + Web + USSD/SMS sans internet"],
            ["Création du tri", "Suppose tri déjà acquis", "Flux industriels déjà triés", "Crée le tri sur le terrain via agents trieurs formels"],
            ["Modèle opérateur", "Coût pur pour la ville", "Commission B2B seule", "SaaS + Revente matières (opérateur-recycleur) + Marketplace"],
        ],
        col_widths=[1.7, 2.1, 2.1, 3.4], font_size=8.2,
    )

    # --- NEW SLIDE 2: Flux de Matières, Tri Terrain & Modèle Opérateur-Grossiste (Camtel) ---
    s_flux = prs.slides.add_slide(blank_layout)
    add_header_footer(
        s_flux,
        "FLUX DE MATIÈRES, TRI TERRAIN & MODÈLE OPÉRATEUR-RECYCLEUR",
        "Une chaîne opérationnelle réaliste reliant ménages, points de collecte, opérateurs et chantiers BTP",
        "07 / 14",
    )
    steps = [
        ("1. Ménages & BTP", "Signalement App / USSD\n& dépôts aux points\nde collecte"),
        ("2. Tri Assisté", "Agents trieurs recrutés\ntrient & pèsent AVANT\nle passage du camion"),
        ("3. Collecte Optimisée", "Tournées guidées GPS\n(-25 % km/carburant)\npar l'opérateur"),
        ("4. Double Valorisation", "Unité interne opérateur\n(Modèle Camtel) +\nRecycleurs tiers"),
        ("5. Marché & ESG", "Revente matières locales\n& Réemploi BTP\n+ Certificats CO2"),
    ]
    for idx, (st_t, st_d) in enumerate(steps):
        x = 0.35 + idx * 1.90
        add_card(
            s_flux, x, 1.12, 1.76, 1.68,
            st_t, [st_d],
            header_color=C_PRIMARY if idx % 2 == 0 else C_TEAL,
            bg_color=C_WHITE,
        )

    add_card(
        s_flux, 0.35, 3.00, 4.5, 2.08,
        "MODÈLE « OPÉRATEUR-GROSSISTE » (ANALOGIE CAMTEL)",
        [
            "Comme Camtel (infrastructure + vente directe face à MTN/Orange), la société de collecte (ex. HYSACAM) alimente les recycleurs tiers ET peut traiter/revendre elle-même certaines matières rentables.",
            "Elle recrute des équipes dédiées au tri et au traitement, transformant un coût de collecte en activité rentable.",
        ],
        header_color=C_PRIMARY, bg_color=C_MINT,
    )
    add_card(
        s_flux, 5.15, 3.00, 4.5, 2.08,
        "REVERSE LOGISTICS BTP — PERTINENCE EIFFAGE",
        [
            "Inventaire numérique des surplus chantiers (bois, palettes, aciers, équipements) avant mise en benne.",
            "Mutualisation des retours à vide des camions chantiers pour acheminer les matériaux vers d'autres chantiers ou matériauthèques.",
            "Traçabilité carbone & conformité REP clés en main pour les constructeurs.",
        ],
        header_color=C_TEAL, bg_color=C_WHITE,
    )

    # --- NEW SLIDE 3: Comment Chaque Acteur Gagne de l'Argent & Création d'Emplois ---
    s_money = prs.slides.add_slide(blank_layout)
    add_header_footer(
        s_money,
        "COMMENT CHAQUE ACTEUR GAGNE DE L'ARGENT & CRÉATION D'EMPLOIS",
        "Un modèle gagnant-gagnant qui finance durablement de nouveaux emplois verts et des « Villes Propres »",
        "10 / 14",
    )
    add_styled_table(
        s_money, 0.35, 1.05, 9.3, 3.15,
        ["Acteur de l'écosystème", "Comment il gagne de l'argent (ou économise)", "Impact Emploi & Villes Propres"],
        [
            ["Citoyens & Ménages", "Éco-crédits convertibles + vente directe B2C de lots triés (Mobile Money / CB)", "Adoption durable du tri & quartiers plus propres"],
            ["Agents Trieurs (Points de collecte)", "Salaire formel versé par l'opérateur + prime variable au kg trié et pesé", "20–30 emplois directs dès le pilote (sortie de l'informel)"],
            ["Agents de Valorisation / Recyclage", "Salaires formels en unité de traitement (opérateur ou PME recyclage)", "10–20 emplois industriels verts (lavage, broyage, compactage)"],
            ["Opérateur de Collecte (ex. HYSACAM)", "Économies carburant (-25 % km) + vente lots triés & matières recyclées (modèle Camtel)", "Autofinance les nouveaux recrutements & facilite le travail terrain"],
            ["Recycleurs & Entreprises BTP", "Matières propres moins chères que le vierge importé + revente surplus chantiers", "Hausse des marges locales & réduction des coûts de décharge"],
            ["Municipalités (CUY / Communes)", "Moins de curage d'urgence, vie prolongée des décharges, accès fonds verts (AFD/GIZ)", "Pilotage chiffré des initiatives « Villes Propres »"],
            ["Plateforme Éco-Responsable", "Abonnement SaaS B2G/B2B + Commission 3–5 % Marketplace + Reporting ESG", "Croissance autonome & réplicable"],
        ],
        col_widths=[2.25, 4.15, 2.90], font_size=7.9,
    )
    # Highlight strip
    strip = s_money.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.35), Inches(4.35), Inches(9.3), Inches(0.75))
    strip.fill.solid()
    strip.fill.fore_color.rgb = C_MINT
    strip.line.color.rgb = C_PRIMARY
    strip.line.width = Pt(1.0)
    stb = s_money.shapes.add_textbox(Inches(0.50), Inches(4.42), Inches(9.0), Inches(0.60))
    stf = stb.text_frame
    stf.word_wrap = True
    sp = stf.paragraphs[0]
    sr = sp.add_run()
    sr.text = (
        "IMPACT EMPLOI PROJETÉ (CAMEROUN — PHASE 1) :  "
        "Pilote 1 arrondissement Yaoundé = 30 à 60 emplois directs + 150 à 200 acteurs indirects  |  "
        "Extension Yaoundé + Douala = 2 500 à 3 750 emplois formels & formalisés dans la filière circulaire."
    )
    sr.font.name = "Calibri"
    sr.font.size = Pt(9.5)
    sr.font.bold = True
    sr.font.color.rgb = C_PRIMARY

    # --- NEW SLIDE 4: Pilote Cameroun Crédible, Méthodologie MRV & Expansion Globale ---
    s_mrv = prs.slides.add_slide(blank_layout)
    add_header_footer(
        s_mrv,
        "PILOTE CAMEROUN CRÉDIBLE, MÉTHODOLOGIE MRV & EXPANSION GLOBALE",
        "Des cibles justifiées par des baselines vérifiables et une trajectoire réaliste : Cameroun → Afrique → Monde",
        "12 / 14",
    )
    add_styled_table(
        s_mrv, 0.35, 1.05, 9.3, 2.35,
        ["Objectif Pilote (12 mois)", "Hypothèse de base (Baseline M0)", "Méthode de Mesure & Vérification (MRV)"],
        [
            ["-30 % dépôts sauvages", "Cartographie GPS + photos des points noirs à M0 (1 arrondissement Yaoundé)", "Suivi mensuel back-office : dépôts non résolus > 48h & délai moyen d'intervention"],
            ["-25 % km de collecte", "Relevé kilométrique moyen des tournées fixes actuelles sur 30 jours à M0", "Tracking GPS des bennes : ratio km parcourus / tonne collectée avant vs. après"],
            ["50 tonnes valorisées (An 1)", "~140 kg/jour sur 5–10 points pilotes (~15–28 kg/point/jour — hypothèse prudente)", "Pesée systématique à chaque point de tri + bordereaux signés marketplace"],
            ["CO2 évité (auditable)", "Facteurs reconnus ADEME / GIEC + diesel économisé (2,68 kg CO2e / litre)", "CO2 = Σ(Poids_matière × Facteur) + (Litres_diesel_économisés × 2,68)"],
        ],
        col_widths=[1.95, 3.35, 4.00], font_size=8.0,
    )
    add_card(
        s_mrv, 0.35, 3.56, 2.95, 1.55,
        "PHASE 1 : CAMEROUN (2027–2028)",
        [
            "Pilote 1 arrondissement Yaoundé (HYSACAM + CUY) : validation KPIs & rentabilité.",
            "Extension Yaoundé (allègement Nkolfoulou), Douala (2 500–3 000 t/j) & villes secondaires.",
        ],
        header_color=C_PRIMARY, bg_color=C_MINT,
    )
    add_card(
        s_mrv, 3.52, 3.56, 2.95, 1.55,
        "PHASE 2 : AFRIQUE (2029–2030)",
        [
            "Duplication CEMAC (Libreville, Brazzaville) puis Afrique Ouest/Est (Abidjan, Dakar, Kigali).",
            "Mêmes réalités terrain : USSD/SMS, Mobile Money, tri aux points de collecte.",
        ],
        header_color=C_SECOND, bg_color=C_WHITE,
    )
    add_card(
        s_mrv, 6.70, 3.56, 2.95, 1.55,
        "PHASE 3 : MONDE (2030+)",
        [
            "Asie du Sud-Est (Vietnam via réseau HCMUT).",
            "Europe / France en SaaS marque blanche : module Reverse Logistics BTP & ESG (Eiffage).",
        ],
        header_color=C_TEAL, bg_color=C_WHITE,
    )

    # Reorder slides logically (total 14 slides):
    # Existing indices before move: 0..9 (original 10 slides), 10=s_uvp, 11=s_flux, 12=s_money, 13=s_mrv
    # Target order:
    # 0: Cover (orig 0)
    # 1: Défi mondial (orig 1)
    # 2: Linéaire -> Circulaire (orig 2)
    # 3: Boucle 4 étapes (orig 3)
    # 4: Innovation 3 piliers (orig 4)
    # 5: UVP & Architecture Modulaire (NEW s_uvp)
    # 6: Flux Matières, Tri & Modèle Camtel (NEW s_flux)
    # 7: Aperçu Plateforme hybride (orig 5)
    # 8: Impact & Duplicabilité (orig 6)
    # 9: Comment chaque acteur gagne de l'argent & Emploi (NEW s_money)
    # 10: Budget Pilote & Modèle Éco (orig 7)
    # 11: Pilote Cameroun, MRV & Expansion (NEW s_mrv)
    # 12: Feuille de route mondiale (orig 8)
    # 13: Équipe internationale (orig 9)
    move_slide(prs, 10, 5)   # s_uvp -> idx 5
    move_slide(prs, 11, 6)   # s_flux -> idx 6
    move_slide(prs, 12, 9)   # s_money -> idx 9
    move_slide(prs, 13, 11)  # s_mrv -> idx 11

    # Update slide numbers & update Team slide (last slide, idx 13)
    total = len(prs.slides)
    for idx, slide in enumerate(prs.slides, 1):
        for shape in slide.shapes:
            if shape.has_text_frame:
                for p in shape.text_frame.paragraphs:
                    for r in p.runs:
                        # Renumber footer "XX / 10" or "XX / 14"
                        if re.fullmatch(r"\d{2}\s*/\s*\d{2}", r.text.strip()):
                            r.text = f"{idx:02d} / {total:02d}"
                        # Update Oumou/Nadia role if on team slide
                        if idx == total and "Oumou" in r.text and "Nadia" not in r.text:
                            r.text = r.text.replace("Oumou", "Oumou (Nadia~)")

    OUT_PPTX.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT_PPTX))
    print(f"OK  Saved improved PPTX ({total} slides): {OUT_PPTX.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
