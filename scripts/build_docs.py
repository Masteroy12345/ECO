#!/usr/bin/env python3
"""
Moteur d'édition professionnelle DOCX & PDF (niveau cabinet de conseil / dossier institutionnel)
pour le projet Éco-Responsable :
  - Véritable page de couverture pleine page A4 (bandeau vert forêt, logos Éco-Responsable /
    HYSACAM / Kernel Forge, visuel IA encadré, cartouche métadonnées officiel) + saut de page
  - Page de Sommaire structuré automatique
  - Gestion intelligente des sauts de page, KeepTogether anti-titres orphelins, cantSplit tableaux
  - En-tête courant (logo + titre court) & pied de page avec pagination exacte "Page X / Y"
  - Typographie aérée, texte justifié, tableaux zébrés haute lisibilité, 100 % Unicode FR.
"""

import re
from pathlib import Path
from xml.sax.saxutils import escape

# DOCX
import docx
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

# PDF (ReportLab)
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    Image as RLImage, HRFlowable, PageBreak, KeepTogether
)
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from PIL import Image as PILImage

ROOT = Path("/home/Eco-Responsable")
LOGO_ECO = ROOT / "assets" / "logos" / "logo_eco_responsable_transparent.png"
LOGO_HYSACAM = ROOT / "assets" / "logos" / "logo_hysacam.png"
LOGO_KF = ROOT / "assets" / "logos" / "logo_kernel_forge.png"

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
pdfmetrics.registerFont(TTFont("DejaVu", str(FONT_DIR / "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DejaVu-Bold", str(FONT_DIR / "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFont(TTFont("DejaVu-Oblique", str(FONT_DIR / "DejaVuSans-Oblique.ttf")))
pdfmetrics.registerFont(TTFont("DejaVu-BoldOblique", str(FONT_DIR / "DejaVuSans-BoldOblique.ttf")))
pdfmetrics.registerFontFamily(
    "DejaVu", normal="DejaVu", bold="DejaVu-Bold",
    italic="DejaVu-Oblique", boldItalic="DejaVu-BoldOblique",
)

# Palette unifiée
HEX_PRIMARY = "1B5E20"
HEX_SECONDARY = "2E7D32"
HEX_TEAL = "0F766E"
HEX_LIGHT_BG = "E8F5E9"
HEX_ZEBRA = "F4F9F4"
HEX_DARK = "1E293B"
HEX_MUTED = "475569"
HEX_BORDER = "CBD5E1"

RL_PRIMARY = colors.HexColor(f"#{HEX_PRIMARY}")
RL_SECONDARY = colors.HexColor(f"#{HEX_SECONDARY}")
RL_TEAL = colors.HexColor(f"#{HEX_TEAL}")
RL_LIGHT_BG = colors.HexColor(f"#{HEX_LIGHT_BG}")
RL_ZEBRA = colors.HexColor(f"#{HEX_ZEBRA}")
RL_DARK = colors.HexColor(f"#{HEX_DARK}")
RL_MUTED = colors.HexColor(f"#{HEX_MUTED}")
RL_BORDER = colors.HexColor(f"#{HEX_BORDER}")

DOCS_SPEC = [
    # Dossier 01 : Concours EcoSkills 2027
    {
        "src": ROOT / "01-concours-ecoskills-2027" / "01-cahier-des-charges-concours.md",
        "folder": ROOT / "01-concours-ecoskills-2027",
        "doc_type": "CAHIER DES CHARGES & SPÉCIFICATIONS",
        "subtitle": "EcoSkills Challenge 2027 · Groupe Eiffage / Agorize · Catégorie Économie circulaire",
        "recipient": "Jury EcoSkills Challenge 2027 (Eiffage / Agorize — ID 68322)",
        "ref": "ECO-2027-CDC-CONCOURS · v2.0",
        "visual": ROOT / "assets" / "visuels-ia" / "ia_ecosysteme_cameroun_afrique_monde.jpg",
        "hysacam_logo": False,
        "page_break_h2": [3, 5],
    },
    {
        "src": ROOT / "01-concours-ecoskills-2027" / "02-roadmap-concours-et-deploiement-global.md",
        "folder": ROOT / "01-concours-ecoskills-2027",
        "doc_type": "FEUILLE DE ROUTE CONCOURS & GLOBALE",
        "subtitle": "Calendrier EcoSkills 2027 aligné sur la trajectoire Cameroun → Afrique → Monde",
        "recipient": "Équipe Éco-Responsable & Jury EcoSkills 2027",
        "ref": "ECO-2027-RM-CONCOURS · v2.0",
        "visual": ROOT / "assets" / "visuels" / "visuel_roadmap_deploiement_mondial.jpg",
        "hysacam_logo": False,
        "page_break_h2": [2],
    },
    {
        "src": ROOT / "01-concours-ecoskills-2027" / "03-supply-chain-reverse-logistics-et-impact.md",
        "folder": ROOT / "01-concours-ecoskills-2027",
        "doc_type": "SUPPLY CHAIN, REVENUS & IMPACT MRV",
        "subtitle": "Flux matières, logistique inverse BTP (Eiffage), économie/emploi & méthodologie MRV",
        "recipient": "Jury EcoSkills Challenge 2027 & Partenaires",
        "ref": "ECO-2027-SC-MRV · v2.0",
        "visual": ROOT / "assets" / "visuels-ia" / "ia_btp_reverse_logistics_eiffage.jpg",
        "hysacam_logo": False,
        "page_break_h2": [4, 5],
    },
    {
        "src": ROOT / "01-concours-ecoskills-2027" / "04-repartition-taches-equipe-et-echeances.md",
        "folder": ROOT / "01-concours-ecoskills-2027",
        "doc_type": "PLANNING DE TRAVAIL & GOUVERNANCE ÉQUIPE",
        "subtitle": "Répartition des 5 membres, réalisation Démo MVP, Vidéo & Soumission Agorize",
        "recipient": "Équipe Internationale Éco-Responsable (Cameroun & Vietnam)",
        "ref": "ECO-2027-PLAN-EQUIPE · v2.0",
        "visual": None,
        "hysacam_logo": False,
        "page_break_h2": [3],
    },
    {
        "src": ROOT / "01-concours-ecoskills-2027" / "05-plan-affinement-presentation-et-demo-mvp.md",
        "folder": ROOT / "01-concours-ecoskills-2027",
        "doc_type": "PLAN DECK EIFFAGE, DÉMO MVP & VIDÉO",
        "subtitle": "Stratégie d'affinement de la présentation, architecture démo & publication Agorize",
        "recipient": "Équipe Internationale Éco-Responsable",
        "ref": "ECO-2027-DEMO-VIDEO · v2.0",
        "visual": ROOT / "assets" / "visuels" / "visuel_innovation_3_piliers.jpg",
        "hysacam_logo": False,
        "page_break_h2": [2, 3],
    },
    # Dossier 02 : Implémentation Cameroun & Roadmap Globale
    {
        "src": ROOT / "02-implementation-cameroun-roadmap" / "01-roadmap-generale-cameroun-afrique-monde.md",
        "folder": ROOT / "02-implementation-cameroun-roadmap",
        "doc_type": "ROADMAP GÉNÉRALE DE DÉPLOIEMENT",
        "subtitle": "Phase 1 : Cameroun (Yaoundé → Douala) → Phase 2 : Afrique → Phase 3 : Monde",
        "recipient": "Partenaires Institutionnels, Opérateurs & Équipe",
        "ref": "ECO-CM-RM-GLOBALE · v2.0",
        "visual": ROOT / "assets" / "visuels-ia" / "ia_ecosysteme_cameroun_afrique_monde.jpg",
        "hysacam_logo": False,
        "page_break_h2": [],
    },
    {
        "src": ROOT / "02-implementation-cameroun-roadmap" / "02-cahier-des-charges-implementation-cameroun.md",
        "folder": ROOT / "02-implementation-cameroun-roadmap",
        "doc_type": "CAHIER DES CHARGES — CADRE CAMEROUN",
        "subtitle": "Spécifications techniques et opérationnelles adaptées au contexte camerounais",
        "recipient": "Collectif Kernel Forge, Opérateurs & Collectivités (Cameroun)",
        "ref": "ECO-CM-CDC-TECH · v2.0",
        "visual": ROOT / "assets" / "visuels-ia" / "ia_hysacam_ville_propre_tri.jpg",
        "hysacam_logo": False,
        "page_break_h2": [3],
    },
    {
        "src": ROOT / "02-implementation-cameroun-roadmap" / "03-contributions-economie-emploi-villes-propres.md",
        "folder": ROOT / "02-implementation-cameroun-roadmap",
        "doc_type": "ÉTUDE ÉCONOMIE, EMPLOI & VILLES PROPRES",
        "subtitle": "Création d'emplois formels, revenus par acteur et rentabilité de la filière circulaire",
        "recipient": "Opérateurs de Collecte, Municipalités & Bailleurs Verts",
        "ref": "ECO-CM-ECO-EMPLOI · v2.0",
        "visual": ROOT / "assets" / "visuels-ia" / "ia_valorisation_emplois_verts.jpg",
        "hysacam_logo": False,
        "page_break_h2": [2, 3],
    },
    {
        "src": ROOT / "02-implementation-cameroun-roadmap" / "04-flux-operationnels-et-gouvernance-locale.md",
        "folder": ROOT / "02-implementation-cameroun-roadmap",
        "doc_type": "FLUX OPÉRATIONNELS & GOUVERNANCE LOCALE",
        "subtitle": "Cycle quotidien des matières, coûts CAPEX/OPEX et matrice des responsabilités",
        "recipient": "HYSACAM, CUY / CUD, Communes & Recycleurs",
        "ref": "ECO-CM-FLUX-GOUV · v2.0",
        "visual": ROOT / "assets" / "visuels-ia" / "ia_transformation_lineaire_vs_circulaire.jpg",
        "hysacam_logo": False,
        "page_break_h2": [2, 3],
    },
    {
        "src": ROOT / "02-implementation-cameroun-roadmap" / "05-plan-execution-equipe-cameroun.md",
        "folder": ROOT / "02-implementation-cameroun-roadmap",
        "doc_type": "PLAN D'EXÉCUTION ÉQUIPE — CAMEROUN",
        "subtitle": "Sprints techniques, conventions partenaires et déploiement pilote à Yaoundé",
        "recipient": "Collectif Kernel Forge & Équipe Éco-Responsable",
        "ref": "ECO-CM-EXEC-PLAN · v2.0",
        "visual": None,
        "hysacam_logo": False,
        "page_break_h2": [],
    },
    {
        "src": ROOT / "02-implementation-cameroun-roadmap" / "06-cahier-des-charges-partenariat-hysacam.md",
        "folder": ROOT / "02-implementation-cameroun-roadmap",
        "doc_type": "CAHIER DES CHARGES & PARTENARIAT HYSACAM",
        "subtitle": "Proposition complète : Budget Prototype An 1 (4,8 M FCFA), ROI 1 an, Emploi & Vision 3 ans",
        "recipient": "Direction Générale & Direction des Opérations — HYSACAM",
        "ref": "ECO-HYSACAM-CDC-2027 · v2.0",
        "visual": ROOT / "assets" / "visuels-ia" / "ia_hysacam_ville_propre_tri.jpg",
        "hysacam_logo": True,
        "page_break_h2": [3, 4, 5, 6],
    },
]


def parse_markdown_blocks(md_text: str):
    lines = md_text.splitlines()
    blocks = []
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            i += 1
            continue
        if stripped == "---":
            blocks.append(("hr", ""))
            i += 1
            continue
        if stripped.startswith("```"):
            lang = stripped[3:].strip().lower()
            code_lines = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1
            if lang == "mermaid":
                flow_steps = []
                for cl in code_lines:
                    for m in re.findall(r'"([^"]+)"', cl):
                        cm_str = m.replace("<br/>", " — ").replace("<br>", " — ")
                        if cm_str not in flow_steps:
                            flow_steps.append(cm_str)
                blocks.append(("flow", flow_steps))
            else:
                blocks.append(("code", "\n".join(code_lines)))
            continue
        if stripped.startswith("# "):
            blocks.append(("h1", stripped[2:].strip()))
            i += 1
            continue
        if stripped.startswith("## "):
            blocks.append(("h2", stripped[3:].strip()))
            i += 1
            continue
        if stripped.startswith("### "):
            blocks.append(("h3", stripped[4:].strip()))
            i += 1
            continue
        if stripped.startswith("#### "):
            blocks.append(("h4", stripped[5:].strip()))
            i += 1
            continue
        if stripped.startswith(">"):
            q_lines = []
            while i < n and lines[i].strip().startswith(">"):
                q_lines.append(lines[i].strip().lstrip(">").strip())
                i += 1
            blocks.append(("quote", " ".join(q_lines)))
            continue
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\s*\|[\s:\-\|]+\|\s*$", lines[i + 1]):
            headers = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                row = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                while len(row) < len(headers):
                    row.append("")
                rows.append(row[: len(headers)])
                i += 1
            blocks.append(("table", (headers, rows)))
            continue
        if re.match(r"^(\s*)[-\*]\s+", line):
            items = []
            while i < n and re.match(r"^(\s*)[-\*]\s+", lines[i]):
                indent = len(re.match(r"^(\s*)", lines[i]).group(1))
                text = re.sub(r"^\s*[-\*]\s+", "", lines[i]).strip()
                items.append((indent // 2, text))
                i += 1
            blocks.append(("bullets", items))
            continue
        if re.match(r"^\s*\d+\.\s+", line):
            items = []
            while i < n and (re.match(r"^\s*\d+\.\s+", lines[i]) or re.match(r"^\s{2,}[-\*]\s+", lines[i])):
                if re.match(r"^\s*\d+\.\s+", lines[i]):
                    num = re.match(r"^\s*(\d+)\.\s+", lines[i]).group(1)
                    text = re.sub(r"^\s*\d+\.\s+", "", lines[i]).strip()
                    items.append((0, f"{num}.", text))
                else:
                    text = re.sub(r"^\s*[-\*]\s+", "", lines[i]).strip()
                    items.append((1, "•", text))
                i += 1
            blocks.append(("numbered", items))
            continue
        p_lines = [stripped]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if (
                not nxt or nxt == "---" or nxt.startswith("#") or nxt.startswith(">")
                or nxt.startswith("|") or nxt.startswith("```")
                or re.match(r"^[-\*]\s+", nxt) or re.match(r"^\d+\.\s+", nxt)
            ):
                break
            p_lines.append(nxt)
            i += 1
        blocks.append(("para", " ".join(p_lines)))
    return blocks


def clean_md_links(text: str) -> str:
    return re.sub(r"\[([^\]]+)\]\([^\)]+\)", r"\1", text)


def md_to_rl_markup(text: str) -> str:
    text = clean_md_links(text).replace("<br>", "\n").replace("<br/>", "\n")
    code_tokens = []
    def _save_code(m):
        code_tokens.append(escape(m.group(1)))
        return f"@@CODE{len(code_tokens) - 1}@@"
    text = re.sub(r"`([^`]+)`", _save_code, text)
    text = escape(text).replace("\n", "<br/>")
    text = re.sub(r"\*\*\*([^\*]+)\*\*\*", r"<b><i>\1</i></b>", text)
    text = re.sub(r"\*\*([^\*]+)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"\*([^\*]+)\*", r"<i>\1</i>", text)
    for idx, cval in enumerate(code_tokens):
        text = text.replace(f"@@CODE{idx}@@", f'<font name="DejaVu" color="#0F766E"><b>{cval}</b></font>')
    return text


def add_formatted_runs(p, text: str, base_size=10, base_color=RGBColor(0x1E, 0x29, 0x3B)):
    text = clean_md_links(text).replace("<br>", "\n").replace("<br/>", "\n")
    pattern = re.compile(r"(\*\*[^\*]+\*\*|\*[^\*]+\*|`[^`]+`)")
    for part in pattern.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            r = p.add_run(part[2:-2])
            r.bold = True
            r.font.size = Pt(base_size)
            r.font.name = "Calibri"
            r.font.color.rgb = base_color
        elif part.startswith("*") and part.endswith("*"):
            r = p.add_run(part[1:-1])
            r.italic = True
            r.font.size = Pt(base_size)
            r.font.name = "Calibri"
            r.font.color.rgb = base_color
        elif part.startswith("`") and part.endswith("`"):
            r = p.add_run(part[1:-1])
            r.bold = True
            r.font.size = Pt(base_size - 0.5)
            r.font.name = "Calibri"
            r.font.color.rgb = RGBColor(0x0F, 0x76, 0x6E)
        else:
            r = p.add_run(part)
            r.font.size = Pt(base_size)
            r.font.name = "Calibri"
            r.font.color.rgb = base_color


def set_cell_shading(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))


def set_cell_margins(cell, top=90, bottom=90, left=120, right=120):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_table_borders(table, border_color=HEX_BORDER):
    tblPr = table._tbl.tblPr
    tblPr.append(parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="8" w:space="0" w:color="{HEX_PRIMARY}"/>'
        f'<w:bottom w:val="single" w:sz="8" w:space="0" w:color="{HEX_PRIMARY}"/>'
        f'<w:left w:val="none"/><w:right w:val="none"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
        f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
        f"</w:tblBorders>"
    ))


def set_row_cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))


def add_field(run, field_name):
    run._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w")))
    run._r.append(parse_xml(r'<w:instrText %s xml:space="preserve"> %s </w:instrText>' % (nsdecls("w"), field_name)))
    run._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w")))
    run._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w")))


def build_docx(spec, blocks, out_path: Path):
    doc = docx.Document()
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.2)
    section.bottom_margin = Cm(2.2)
    section.left_margin = Cm(2.1)
    section.right_margin = Cm(2.1)
    section.different_first_page_header_footer = True

    title_text = next((b[1] for b in blocks if b[0] == "h1"), out_path.stem)
    h2_list = [b[1] for b in blocks if b[0] == "h2"]

    # Running Header (Pages 2+)
    hp = section.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    if LOGO_ECO.exists():
        hp.add_run().add_picture(str(LOGO_ECO), width=Cm(0.85))
        hp.add_run("   ")
    r_ht = hp.add_run(f"ÉCO-RESPONSABLE  |  {spec['doc_type']}")
    r_ht.font.name = "Calibri"
    r_ht.font.size = Pt(8.5)
    r_ht.font.bold = True
    r_ht.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)

    # Running Footer (Pages 2+) with Page X / Y
    fp = section.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_ft = fp.add_run(f"Éco-Responsable  ·  {spec['ref']}  ·  Page ")
    r_ft.font.name = "Calibri"
    r_ft.font.size = Pt(8.5)
    r_ft.font.color.rgb = RGBColor(0x47, 0x55, 0x69)
    r_pg = fp.add_run()
    r_pg.font.name = "Calibri"
    r_pg.font.size = Pt(8.5)
    r_pg.font.bold = True
    r_pg.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)
    add_field(r_pg, "PAGE")
    r_sl = fp.add_run(" / ")
    r_sl.font.name = "Calibri"
    r_sl.font.size = Pt(8.5)
    r_sl.font.color.rgb = RGBColor(0x47, 0x55, 0x69)
    r_num = fp.add_run()
    r_num.font.name = "Calibri"
    r_num.font.size = Pt(8.5)
    r_num.font.bold = True
    r_num.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)
    add_field(r_num, "NUMPAGES")

    # =========================================================================
    # PAGE 1 : VÉRITABLE PAGE DE COUVERTURE INSTITUTIONNELLE PLEINE PAGE
    # =========================================================================
    # Top logo bar (Eco-Responsable + HYSACAM if applicable)
    ltbl = doc.add_table(rows=1, cols=2)
    ltbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    lc0, lc1 = ltbl.rows[0].cells
    lc0.width = Cm(8.4)
    lc1.width = Cm(8.4)
    p_l0 = lc0.paragraphs[0]
    if LOGO_ECO.exists():
        p_l0.add_run().add_picture(str(LOGO_ECO), height=Cm(2.4))
    p_l1 = lc1.paragraphs[0]
    p_l1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    if spec.get("hysacam_logo") and LOGO_HYSACAM.exists():
        p_l1.add_run().add_picture(str(LOGO_HYSACAM), height=Cm(2.0))
    elif LOGO_KF.exists():
        p_l1.add_run().add_picture(str(LOGO_KF), height=Cm(2.2))

    doc.add_paragraph().paragraph_format.space_after = Pt(14)

    # Green executive title panel
    cover_box = doc.add_table(rows=1, cols=1)
    cover_box.alignment = WD_TABLE_ALIGNMENT.CENTER
    cc = cover_box.rows[0].cells[0]
    cc.width = Cm(16.8)
    set_cell_shading(cc, HEX_PRIMARY)
    set_cell_margins(cc, 260, 260, 240, 240)
    pc0 = cc.paragraphs[0]
    pc0.paragraph_format.space_after = Pt(6)
    rc0 = pc0.add_run(spec["doc_type"])
    rc0.font.name = "Calibri"
    rc0.font.size = Pt(10.5)
    rc0.font.bold = True
    rc0.font.color.rgb = RGBColor(0xBB, 0xF7, 0xD0)

    pc1 = cc.add_paragraph()
    pc1.paragraph_format.space_after = Pt(8)
    rc1 = pc1.add_run(title_text)
    rc1.font.name = "Calibri"
    rc1.font.size = Pt(21)
    rc1.font.bold = True
    rc1.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    pc2 = cc.add_paragraph()
    pc2.paragraph_format.space_after = Pt(0)
    rc2 = pc2.add_run(spec["subtitle"])
    rc2.font.name = "Calibri"
    rc2.font.size = Pt(11)
    rc2.font.italic = True
    rc2.font.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)

    doc.add_paragraph().paragraph_format.space_after = Pt(10)

    # Cover Hero Visual
    if spec["visual"] and spec["visual"].exists():
        pv = doc.add_paragraph()
        pv.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pv.paragraph_format.space_before = Pt(4)
        pv.paragraph_format.space_after = Pt(12)
        pv.add_run().add_picture(str(spec["visual"]), width=Cm(15.4))
    else:
        for _ in range(4):
            doc.add_paragraph()

    # Official Metadata Table at bottom of cover
    meta = doc.add_table(rows=5, cols=2)
    meta.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(meta)
    porteur_txt = (
        "Tout le collectif technologique Kernel Forge (UY1) & notre collaborateur vietnamien Ngô Xuan Nam (Supply Chain)"
        if spec.get("hysacam_logo")
        else "Collectif Kernel Forge (Université de Yaoundé I) & Équipe Internationale Éco-Responsable"
    )
    meta_rows = [
        ("Référence & Version", spec["ref"]),
        ("Destinataire", spec["recipient"]),
        ("Porteur du projet", porteur_txt),
        ("Direction Technique", "Nghomsi Feukouo Ravel — Chef d'équipe & Lead Dev"),
        ("Date & Statut", "Décembre 2026  ·  Document Officiel de Référence"),
    ]
    for idx, (k, v) in enumerate(meta_rows):
        set_row_cant_split(meta.rows[idx])
        c0, c1 = meta.rows[idx].cells
        c0.width = Cm(4.8)
        c1.width = Cm(12.0)
        set_cell_shading(c0, HEX_LIGHT_BG)
        set_cell_shading(c1, "FFFFFF" if idx % 2 == 0 else HEX_ZEBRA)
        set_cell_margins(c0, 80, 80, 120, 120)
        set_cell_margins(c1, 80, 80, 120, 120)
        rk = c0.paragraphs[0].add_run(k)
        rk.bold = True
        rk.font.name = "Calibri"
        rk.font.size = Pt(9.5)
        rk.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)
        rv = c1.paragraphs[0].add_run(v)
        rv.font.name = "Calibri"
        rv.font.size = Pt(9.5)
        rv.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    # SAUT DE PAGE APRÈS LA COUVERTURE
    doc.add_page_break()

    # =========================================================================
    # PAGE 2 : SOMMAIRE STRUCTURÉ
    # =========================================================================
    if h2_list:
        p_toc = doc.add_paragraph()
        p_toc.paragraph_format.space_before = Pt(4)
        p_toc.paragraph_format.space_after = Pt(10)
        pPr = p_toc._p.get_or_add_pPr()
        pPr.append(parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="12" w:space="4" w:color="{HEX_PRIMARY}"/></w:pBdr>'))
        rtoc = p_toc.add_run("SOMMAIRE")
        rtoc.font.name = "Calibri"
        rtoc.font.size = Pt(15)
        rtoc.font.bold = True
        rtoc.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)

        toc_tbl = doc.add_table(rows=len(h2_list), cols=2)
        toc_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        for idx, h2t in enumerate(h2_list):
            c0, c1 = toc_tbl.rows[idx].cells
            c0.width = Cm(1.4)
            c1.width = Cm(15.4)
            set_cell_shading(c0, HEX_LIGHT_BG if idx % 2 == 0 else "FFFFFF")
            set_cell_shading(c1, HEX_ZEBRA if idx % 2 == 0 else "FFFFFF")
            set_cell_margins(c0, 70, 70, 90, 90)
            set_cell_margins(c1, 70, 70, 100, 100)
            rn = c0.paragraphs[0].add_run(f"{idx + 1:02d}")
            rn.bold = True
            rn.font.name = "Calibri"
            rn.font.size = Pt(10)
            rn.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)
            rt = c1.paragraphs[0].add_run(h2t)
            rt.bold = True
            rt.font.name = "Calibri"
            rt.font.size = Pt(10)
            rt.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

        doc.add_page_break()

    # =========================================================================
    # CORPS DU DOCUMENT (AVEC SAUTS DE PAGE INTELLIGENTS)
    # =========================================================================
    first_h1_skipped = False
    h2_counter = 0
    pb_h2 = set(spec.get("page_break_h2", []))

    for btype, content in blocks:
        if btype == "h1":
            if not first_h1_skipped:
                first_h1_skipped = True
                continue
        elif btype == "h2":
            h2_counter += 1
            if h2_counter in pb_h2:
                doc.add_page_break()
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(14)
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.keep_with_next = True
            pPr = p._p.get_or_add_pPr()
            pPr.append(parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="10" w:space="3" w:color="{HEX_SECONDARY}"/></w:pBdr>'))
            r = p.add_run(content)
            r.font.name = "Calibri"
            r.font.size = Pt(13.5)
            r.font.bold = True
            r.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)
        elif btype == "h3":
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(content)
            r.font.name = "Calibri"
            r.font.size = Pt(11.2)
            r.font.bold = True
            r.font.color.rgb = RGBColor(0x0F, 0x76, 0x6E)
        elif btype == "h4":
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(content)
            r.font.name = "Calibri"
            r.font.size = Pt(10.2)
            r.font.bold = True
            r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
        elif btype == "hr":
            continue
        elif btype == "para":
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.line_spacing = 1.2
            add_formatted_runs(p, content, base_size=10)
        elif btype == "quote":
            tbl = doc.add_table(rows=1, cols=1)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            set_row_cant_split(tbl.rows[0])
            cell = tbl.rows[0].cells[0]
            cell.width = Cm(16.8)
            set_cell_shading(cell, HEX_LIGHT_BG)
            set_cell_margins(cell, 110, 110, 170, 150)
            cell._tc.get_or_add_tcPr().append(parse_xml(
                f'<w:tcBorders {nsdecls("w")}>'
                f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{HEX_PRIMARY}"/>'
                f'<w:top w:val="none"/><w:right w:val="none"/><w:bottom w:val="none"/>'
                f"</w:tcBorders>"
            ))
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.line_spacing = 1.18
            add_formatted_runs(p, content, base_size=9.6, base_color=RGBColor(0x1B, 0x5E, 0x20))
            doc.add_paragraph().paragraph_format.space_after = Pt(3)
        elif btype == "flow":
            tbl = doc.add_table(rows=1, cols=1)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            set_row_cant_split(tbl.rows[0])
            cell = tbl.rows[0].cells[0]
            cell.width = Cm(16.8)
            set_cell_shading(cell, HEX_ZEBRA)
            set_cell_margins(cell, 110, 110, 150, 150)
            cell._tc.get_or_add_tcPr().append(parse_xml(
                f'<w:tcBorders {nsdecls("w")}>'
                f'<w:top w:val="single" w:sz="6" w:space="0" w:color="{HEX_SECONDARY}"/>'
                f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="{HEX_SECONDARY}"/>'
                f'<w:left w:val="single" w:sz="20" w:space="0" w:color="{HEX_SECONDARY}"/>'
                f'<w:right w:val="single" w:sz="6" w:space="0" w:color="{HEX_SECONDARY}"/>'
                f"</w:tcBorders>"
            ))
            r0 = cell.paragraphs[0].add_run("SCHÉMA DE FLUX OPÉRATIONNEL")
            r0.bold = True
            r0.font.name = "Calibri"
            r0.font.size = Pt(9.2)
            r0.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)
            for idx, step in enumerate(content):
                ps = cell.add_paragraph()
                ps.paragraph_format.space_before = Pt(2)
                ps.paragraph_format.space_after = Pt(2)
                rs = ps.add_run(("→  " if idx > 0 else "●  ") + step)
                rs.font.name = "Calibri"
                rs.font.size = Pt(9.3)
                rs.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
            doc.add_paragraph().paragraph_format.space_after = Pt(4)
        elif btype == "bullets":
            for indent, text in content:
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.left_indent = Cm(0.65 + indent * 0.5)
                p.paragraph_format.first_line_indent = Cm(-0.35)
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(3.5)
                p.paragraph_format.line_spacing = 1.15
                rb = p.add_run("▪  " if indent == 0 else "◦  ")
                rb.font.name = "Calibri"
                rb.font.size = Pt(9.5)
                rb.font.color.rgb = RGBColor(0x2E, 0x7D, 0x32)
                add_formatted_runs(p, text, base_size=9.8)
        elif btype == "numbered":
            for indent, num_lbl, text in content:
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.left_indent = Cm(0.75 + indent * 0.5)
                p.paragraph_format.first_line_indent = Cm(-0.45)
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(3.5)
                p.paragraph_format.line_spacing = 1.15
                rn = p.add_run(f"{num_lbl} ")
                rn.bold = True
                rn.font.name = "Calibri"
                rn.font.size = Pt(9.8)
                rn.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)
                add_formatted_runs(p, text, base_size=9.8)
        elif btype == "table":
            headers, rows = content
            tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            set_table_borders(tbl)
            set_row_cant_split(tbl.rows[0])
            tbl.rows[0]._tr.get_or_add_trPr().append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
            for j, htext in enumerate(headers):
                c = tbl.rows[0].cells[j]
                set_cell_shading(c, HEX_PRIMARY)
                set_cell_margins(c, 95, 95, 95, 95)
                c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                p = c.paragraphs[0]
                add_formatted_runs(p, htext, base_size=8.9, base_color=RGBColor(0xFF, 0xFF, 0xFF))
                for run in p.runs:
                    run.bold = True
            for r_idx, row in enumerate(rows):
                set_row_cant_split(tbl.rows[r_idx + 1])
                bg = HEX_ZEBRA if r_idx % 2 == 1 else "FFFFFF"
                for j, val in enumerate(row):
                    c = tbl.rows[r_idx + 1].cells[j]
                    set_cell_shading(c, bg)
                    set_cell_margins(c, 80, 80, 95, 95)
                    c.vertical_alignment = WD_ALIGN_VERTICAL.TOP
                    p = c.paragraphs[0]
                    p.paragraph_format.line_spacing = 1.12
                    add_formatted_runs(p, val, base_size=8.8)
            doc.add_paragraph().paragraph_format.space_after = Pt(4)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_path))


class NumberedCanvas(rl_canvas.Canvas):
    """Canvas ReportLab avec pagination exacte 'Page X / Y' et en-tête/pied pro."""
    def __init__(self, *args, doc_meta=None, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []
        self._doc_meta = doc_meta or {}

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self._draw_chrome(num_pages)
            super().showPage()
        super().save()

    def _draw_chrome(self, total_pages):
        w, h = A4
        page_num = self._pageNumber
        # Cover page (Page 1) has its own full-page executive design — no running header
        if page_num == 1:
            self.saveState()
            self.setFont("DejaVu", 7.8)
            self.setFillColor(RL_MUTED)
            self.drawCentredString(w / 2.0, 1.1 * cm, "Éco-Responsable — « Être écoresponsable, c'est entrer dans la boucle »")
            self.restoreState()
            return

        self.saveState()
        # Running header
        if LOGO_ECO.exists():
            self.drawImage(str(LOGO_ECO), 2.0 * cm, h - 1.65 * cm, width=0.85 * cm, height=0.85 * cm, mask="auto", preserveAspectRatio=True)
        self.setFont("DejaVu-Bold", 8.2)
        self.setFillColor(RL_PRIMARY)
        self.drawString(3.05 * cm, h - 1.32 * cm, "ÉCO-RESPONSABLE")
        self.setFont("DejaVu", 7.8)
        self.setFillColor(RL_MUTED)
        self.drawRightString(w - 2.0 * cm, h - 1.32 * cm, self._doc_meta.get("doc_type", ""))
        self.setStrokeColor(RL_SECONDARY)
        self.setLineWidth(0.8)
        self.line(2.0 * cm, h - 1.82 * cm, w - 2.0 * cm, h - 1.82 * cm)

        # Running footer
        self.setStrokeColor(RL_BORDER)
        self.setLineWidth(0.5)
        self.line(2.0 * cm, 1.60 * cm, w - 2.0 * cm, 1.60 * cm)
        self.setFont("DejaVu", 7.8)
        self.setFillColor(RL_MUTED)
        self.drawString(2.0 * cm, 1.15 * cm, f"Éco-Responsable  ·  {self._doc_meta.get('ref', '')}")
        self.setFont("DejaVu-Bold", 8.0)
        self.setFillColor(RL_PRIMARY)
        self.drawRightString(w - 2.0 * cm, 1.15 * cm, f"Page {page_num} / {total_pages}")
        self.restoreState()


def build_pdf(spec, blocks, out_path: Path):
    out_path.parent.mkdir(parents=True, exist_ok=True)
    title_text = next((b[1] for b in blocks if b[0] == "h1"), out_path.stem)
    h2_list = [b[1] for b in blocks if b[0] == "h2"]

    doc = SimpleDocTemplate(
        str(out_path),
        pagesize=A4,
        leftMargin=2.0 * cm,
        rightMargin=2.0 * cm,
        topMargin=2.35 * cm,
        bottomMargin=2.15 * cm,
        title=title_text,
        author="Collectif Kernel Forge / Équipe Éco-Responsable",
    )
    page_w = A4[0] - 4.0 * cm

    st_cov_tag = ParagraphStyle("CovTag", fontName="DejaVu-Bold", fontSize=9.2, leading=12, textColor=colors.HexColor("#BBF7D0"))
    st_cov_title = ParagraphStyle("CovTitle", fontName="DejaVu-Bold", fontSize=19.0, leading=24, textColor=colors.white)
    st_cov_sub = ParagraphStyle("CovSub", fontName="DejaVu-Oblique", fontSize=10.2, leading=14, textColor=colors.HexColor("#E2E8F0"))
    st_toc_h = ParagraphStyle("TocH", fontName="DejaVu-Bold", fontSize=14, leading=18, textColor=RL_PRIMARY, spaceAfter=6)
    st_toc_n = ParagraphStyle("TocN", fontName="DejaVu-Bold", fontSize=9.5, leading=13, textColor=RL_PRIMARY, alignment=TA_CENTER)
    st_toc_t = ParagraphStyle("TocT", fontName="DejaVu-Bold", fontSize=9.5, leading=13, textColor=RL_DARK)
    st_h2 = ParagraphStyle("EcoH2", fontName="DejaVu-Bold", fontSize=12.2, leading=16, textColor=RL_PRIMARY, spaceBefore=14, spaceAfter=5, keepWithNext=True)
    st_h3 = ParagraphStyle("EcoH3", fontName="DejaVu-Bold", fontSize=10.5, leading=14, textColor=RL_TEAL, spaceBefore=10, spaceAfter=4, keepWithNext=True)
    st_h4 = ParagraphStyle("EcoH4", fontName="DejaVu-Bold", fontSize=9.6, leading=13, textColor=RL_DARK, spaceBefore=8, spaceAfter=3, keepWithNext=True)
    st_body = ParagraphStyle("EcoBody", fontName="DejaVu", fontSize=9.3, leading=14.0, textColor=RL_DARK, spaceAfter=6, alignment=TA_JUSTIFY)
    st_bullet = ParagraphStyle("EcoBullet", fontName="DejaVu", fontSize=9.1, leading=13.5, textColor=RL_DARK, leftIndent=14, firstLineIndent=-10, spaceAfter=3.5, alignment=TA_JUSTIFY)
    st_bullet_sub = ParagraphStyle("EcoBulletSub", fontName="DejaVu", fontSize=8.9, leading=13.0, textColor=RL_DARK, leftIndent=26, firstLineIndent=-10, spaceAfter=2.5, alignment=TA_JUSTIFY)
    st_quote = ParagraphStyle("EcoQuote", fontName="DejaVu", fontSize=8.9, leading=13.2, textColor=RL_PRIMARY, alignment=TA_JUSTIFY)
    st_th = ParagraphStyle("EcoTH", fontName="DejaVu-Bold", fontSize=8.2, leading=11.0, textColor=colors.white)
    st_td = ParagraphStyle("EcoTD", fontName="DejaVu", fontSize=8.1, leading=11.2, textColor=RL_DARK)
    st_meta_k = ParagraphStyle("MetaK", fontName="DejaVu-Bold", fontSize=8.6, leading=11.5, textColor=RL_PRIMARY)
    st_meta_v = ParagraphStyle("MetaV", fontName="DejaVu", fontSize=8.6, leading=11.5, textColor=RL_DARK)
    st_flow = ParagraphStyle("EcoFlow", fontName="DejaVu", fontSize=8.8, leading=12.5, textColor=RL_DARK)

    story = []

    # =========================================================================
    # PAGE 1 : COUVERTURE INSTITUTIONNELLE PLEINE PAGE
    # =========================================================================
    left_logo = RLImage(str(LOGO_ECO), width=2.5 * cm, height=2.5 * cm, kind="proportional") if LOGO_ECO.exists() else ""
    right_logo = ""
    if spec.get("hysacam_logo") and LOGO_HYSACAM.exists():
        right_logo = RLImage(str(LOGO_HYSACAM), width=5.2 * cm, height=2.0 * cm, kind="proportional")
    elif LOGO_KF.exists():
        right_logo = RLImage(str(LOGO_KF), width=2.4 * cm, height=2.4 * cm, kind="proportional")

    logo_tbl = Table([[left_logo, right_logo]], colWidths=[page_w / 2.0, page_w / 2.0])
    logo_tbl.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN", (0, 0), (0, 0), "LEFT"),
        ("ALIGN", (1, 0), (1, 0), "RIGHT"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
    ]))
    story.append(logo_tbl)
    story.append(Spacer(1, 0.8 * cm))

    # Executive Green Cover Box
    cov_content = [
        Paragraph(escape(spec["doc_type"]), st_cov_tag),
        Spacer(1, 6),
        Paragraph(escape(title_text), st_cov_title),
        Spacer(1, 6),
        Paragraph(escape(spec["subtitle"]), st_cov_sub),
    ]
    cov_tbl = Table([[cov_content]], colWidths=[page_w])
    cov_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), RL_PRIMARY),
        ("LINEBELOW", (0, 0), (-1, -1), 3.0, RL_TEAL),
        ("LEFTPADDING", (0, 0), (-1, -1), 18),
        ("RIGHTPADDING", (0, 0), (-1, -1), 18),
        ("TOPPADDING", (0, 0), (-1, -1), 18),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 18),
    ]))
    story.append(cov_tbl)
    story.append(Spacer(1, 0.7 * cm))

    # Framed Cover Visual
    if spec["visual"] and spec["visual"].exists():
        with PILImage.open(spec["visual"]) as im:
            iw, ih = im.size
        tw = min(page_w - 0.4 * cm, 15.6 * cm)
        th = tw * (ih / iw)
        if th > 8.6 * cm:
            th = 8.6 * cm
            tw = th * (iw / ih)
        v_tbl = Table([[RLImage(str(spec["visual"]), width=tw, height=th)]], colWidths=[page_w])
        v_tbl.setStyle(TableStyle([
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("BOX", (0, 0), (-1, -1), 0.8, RL_BORDER),
            ("BACKGROUND", (0, 0), (-1, -1), colors.white),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ]))
        story.append(v_tbl)
        story.append(Spacer(1, 0.7 * cm))
    else:
        story.append(Spacer(1, 4.5 * cm))

    # Official Metadata Block
    porteur_txt = (
        "Tout le collectif technologique Kernel Forge (UY1) & notre collaborateur vietnamien Ngô Xuan Nam (Supply Chain)"
        if spec.get("hysacam_logo")
        else "Collectif Kernel Forge (UY1) & Équipe Internationale Éco-Responsable"
    )
    meta_rows = [
        ("Référence & Version", spec["ref"]),
        ("Destinataire", spec["recipient"]),
        ("Porteur du projet", porteur_txt),
        ("Direction Technique", "Nghomsi Feukouo Ravel — Chef d'équipe & Lead Dev"),
        ("Date & Statut", "Décembre 2026  ·  Document Officiel de Référence"),
    ]
    m_data = [[Paragraph(escape(k), st_meta_k), Paragraph(escape(v), st_meta_v)] for k, v in meta_rows]
    m_tbl = Table(m_data, colWidths=[4.5 * cm, page_w - 4.5 * cm])
    m_style = [
        ("GRID", (0, 0), (-1, -1), 0.4, RL_BORDER),
        ("LINEABOVE", (0, 0), (-1, 0), 1.2, RL_PRIMARY),
        ("LINEBELOW", (0, -1), (-1, -1), 1.2, RL_PRIMARY),
        ("BACKGROUND", (0, 0), (0, -1), RL_LIGHT_BG),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]
    for idx in range(len(meta_rows)):
        if idx % 2 == 1:
            m_style.append(("BACKGROUND", (1, idx), (1, idx), RL_ZEBRA))
    m_tbl.setStyle(TableStyle(m_style))
    story.append(m_tbl)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 2 : SOMMAIRE STRUCTURÉ
    # =========================================================================
    if h2_list:
        story.append(Paragraph("SOMMAIRE", st_toc_h))
        story.append(HRFlowable(width="100%", thickness=1.4, color=RL_PRIMARY, spaceBefore=0, spaceAfter=12))
        toc_data = [[Paragraph(f"{i+1:02d}", st_toc_n), Paragraph(escape(t), st_toc_t)] for i, t in enumerate(h2_list)]
        toc_tbl = Table(toc_data, colWidths=[1.3 * cm, page_w - 1.3 * cm])
        ts = [
            ("GRID", (0, 0), (-1, -1), 0.35, RL_BORDER),
            ("BACKGROUND", (0, 0), (0, -1), RL_LIGHT_BG),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), 7),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ]
        for idx in range(len(h2_list)):
            if idx % 2 == 1:
                ts.append(("BACKGROUND", (1, idx), (1, idx), RL_ZEBRA))
        toc_tbl.setStyle(TableStyle(ts))
        story.append(toc_tbl)
        story.append(PageBreak())

    # =========================================================================
    # CORPS DU DOCUMENT (SAUTS DE PAGE PROPRES & ANTI-ORPHELINS)
    # =========================================================================
    first_h1_skipped = False
    h2_counter = 0
    pb_h2 = set(spec.get("page_break_h2", []))

    for btype, content in blocks:
        if btype == "h1":
            if not first_h1_skipped:
                first_h1_skipped = True
                continue
        elif btype == "h2":
            h2_counter += 1
            if h2_counter in pb_h2:
                story.append(PageBreak())
            story.append(KeepTogether([
                Paragraph(md_to_rl_markup(content), st_h2),
                HRFlowable(width="100%", thickness=1.0, color=RL_SECONDARY, spaceBefore=0, spaceAfter=6),
            ]))
        elif btype == "h3":
            story.append(Paragraph(md_to_rl_markup(content), st_h3))
        elif btype == "h4":
            story.append(Paragraph(md_to_rl_markup(content), st_h4))
        elif btype == "hr":
            continue
        elif btype == "para":
            story.append(Paragraph(md_to_rl_markup(content), st_body))
        elif btype == "quote":
            q_tbl = Table([[Paragraph(md_to_rl_markup(content), st_quote)]], colWidths=[page_w])
            q_tbl.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), RL_LIGHT_BG),
                ("LINEBEFORE", (0, 0), (0, -1), 3.5, RL_PRIMARY),
                ("LEFTPADDING", (0, 0), (-1, -1), 11),
                ("RIGHTPADDING", (0, 0), (-1, -1), 11),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]))
            story.append(Spacer(1, 4))
            story.append(KeepTogether([q_tbl]))
            story.append(Spacer(1, 7))
        elif btype == "flow":
            flow_lines = [Paragraph("<b>SCHÉMA DE FLUX OPÉRATIONNEL</b>", st_quote)]
            for idx, step in enumerate(content):
                flow_lines.append(Paragraph(escape(("→  " if idx > 0 else "●  ") + step), st_flow))
            f_tbl = Table([[flow_lines]], colWidths=[page_w])
            f_tbl.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), RL_ZEBRA),
                ("BOX", (0, 0), (-1, -1), 0.7, RL_SECONDARY),
                ("LINEBEFORE", (0, 0), (0, -1), 3.2, RL_SECONDARY),
                ("LEFTPADDING", (0, 0), (-1, -1), 11),
                ("RIGHTPADDING", (0, 0), (-1, -1), 11),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]))
            story.append(Spacer(1, 4))
            story.append(KeepTogether([f_tbl]))
            story.append(Spacer(1, 7))
        elif btype == "bullets":
            for indent, text in content:
                st = st_bullet if indent == 0 else st_bullet_sub
                bullet_char = '<font color="#2E7D32"><b>▪</b></font> ' if indent == 0 else '<font color="#2E7D32">◦</font> '
                story.append(Paragraph(bullet_char + md_to_rl_markup(text), st))
            story.append(Spacer(1, 3))
        elif btype == "numbered":
            for indent, num_lbl, text in content:
                st = st_bullet if indent == 0 else st_bullet_sub
                story.append(Paragraph(f'<font color="#1B5E20"><b>{escape(num_lbl)}</b></font> ' + md_to_rl_markup(text), st))
            story.append(Spacer(1, 3))
        elif btype == "table":
            headers, rows = content
            ncols = len(headers)
            col_scores = []
            for j in range(ncols):
                lens = [len(clean_md_links(headers[j]))] + [len(clean_md_links(r[j])) for r in rows]
                col_scores.append(max(min(sum(lens) / max(len(lens), 1), 65), 8))
            total_score = sum(col_scores)
            col_widths = [page_w * (s / total_score) for s in col_scores]
            min_w = 1.4 * cm
            if any(w < min_w for w in col_widths):
                col_widths = [max(w, min_w) for w in col_widths]
                scale = page_w / sum(col_widths)
                col_widths = [w * scale for w in col_widths]

            table_data = [[Paragraph(md_to_rl_markup(h), st_th) for h in headers]]
            for row in rows:
                table_data.append([Paragraph(md_to_rl_markup(c), st_td) for c in row])

            rl_tbl = Table(table_data, colWidths=col_widths, repeatRows=1)
            t_style = [
                ("BACKGROUND", (0, 0), (-1, 0), RL_PRIMARY),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("GRID", (0, 0), (-1, -1), 0.4, RL_BORDER),
                ("LINEABOVE", (0, 0), (-1, 0), 1.2, RL_PRIMARY),
                ("LINEBELOW", (0, -1), (-1, -1), 1.2, RL_PRIMARY),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 5.5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5.5),
            ]
            for r_idx in range(1, len(table_data)):
                if r_idx % 2 == 0:
                    t_style.append(("BACKGROUND", (0, r_idx), (-1, r_idx), RL_ZEBRA))
            rl_tbl.setStyle(TableStyle(t_style))
            story.append(Spacer(1, 4))
            story.append(rl_tbl)
            story.append(Spacer(1, 7))

    doc.build(
        story,
        canvasmaker=lambda *args, **kwargs: NumberedCanvas(
            *args, doc_meta={"doc_type": spec["doc_type"], "ref": spec["ref"]}, **kwargs
        ),
    )


def main():
    for spec in DOCS_SPEC:
        src = spec["src"]
        blocks = parse_markdown_blocks(src.read_text(encoding="utf-8"))
        stem = src.stem
        docx_out = spec["folder"] / "exports-docx" / f"{stem}.docx"
        pdf_out = spec["folder"] / "exports-pdf" / f"{stem}.pdf"
        build_docx(spec, blocks, docx_out)
        build_pdf(spec, blocks, pdf_out)
        print(f"OK  {docx_out.relative_to(ROOT)}  &  {pdf_out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
