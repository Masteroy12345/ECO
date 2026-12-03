#!/usr/bin/env python3
"""
Générateur professionnel DOCX & PDF pour le projet Éco-Responsable.
Convertit chaque document Markdown des deux dossiers de travail en :
  - un document Word (.docx) structuré avec logo, en-tête/pied de page, tableaux stylisés et visuels ;
  - un document PDF (.pdf) haute qualité via ReportLab + polices DejaVuSans (100% Unicode FR).
"""

import os
import re
from pathlib import Path
from xml.sax.saxutils import escape

# DOCX
import docx
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

# PDF (ReportLab)
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm, mm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY, TA_RIGHT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    Image as RLImage, HRFlowable, KeepTogether
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from PIL import Image as PILImage

ROOT = Path("/home/Eco-Responsable")
LOGO_PATH = ROOT / "assets" / "logos" / "logo_eco_responsable_transparent.png"
LOGO_FALLBACK = ROOT / "assets" / "logos" / "logo_eco_responsable.png"
if not LOGO_PATH.exists():
    LOGO_PATH = LOGO_FALLBACK

# Register DejaVuSans fonts for full French/Unicode support in PDF
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
pdfmetrics.registerFont(TTFont("DejaVu", str(FONT_DIR / "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DejaVu-Bold", str(FONT_DIR / "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFont(TTFont("DejaVu-Oblique", str(FONT_DIR / "DejaVuSans-Oblique.ttf")))
pdfmetrics.registerFont(TTFont("DejaVu-BoldOblique", str(FONT_DIR / "DejaVuSans-BoldOblique.ttf")))
pdfmetrics.registerFontFamily(
    "DejaVu",
    normal="DejaVu",
    bold="DejaVu-Bold",
    italic="DejaVu-Oblique",
    boldItalic="DejaVu-BoldOblique",
)

# Brand Palette
HEX_PRIMARY = "1B5E20"      # Deep Eco Green
HEX_SECONDARY = "2E7D32"    # Fresh Eco Green
HEX_ACCENT = "0F766E"       # Teal Accent
HEX_LIGHT_BG = "E8F5E9"     # Mint Soft Tint
HEX_ZEBRA = "F4F9F4"        # Very soft zebra row
HEX_DARK = "1E293B"         # Slate Dark
HEX_MUTED = "475569"        # Muted Gray
HEX_BORDER = "CBD5E1"       # Subtle Border

RL_PRIMARY = colors.HexColor(f"#{HEX_PRIMARY}")
RL_SECONDARY = colors.HexColor(f"#{HEX_SECONDARY}")
RL_LIGHT_BG = colors.HexColor(f"#{HEX_LIGHT_BG}")
RL_ZEBRA = colors.HexColor(f"#{HEX_ZEBRA}")
RL_DARK = colors.HexColor(f"#{HEX_DARK}")
RL_MUTED = colors.HexColor(f"#{HEX_MUTED}")
RL_BORDER = colors.HexColor(f"#{HEX_BORDER}")

DOCS_SPEC = [
    # Folder 1: Concours EcoSkills 2027
    {
        "src": ROOT / "01-concours-ecoskills-2027" / "01-cahier-des-charges-concours.md",
        "folder": ROOT / "01-concours-ecoskills-2027",
        "badge": "DOSSIER CONCOURS · ECO SKILLS CHALLENGE 2027 (EIFFAGE / AGORIZE)",
        "visual": ROOT / "assets" / "visuels" / "visuel_plateforme_mondiale.jpg",
        "visual_caption": "Architecture modulaire Éco-Responsable — Global-First, Local-Ready",
    },
    {
        "src": ROOT / "01-concours-ecoskills-2027" / "02-roadmap-concours-et-deploiement-global.md",
        "folder": ROOT / "01-concours-ecoskills-2027",
        "badge": "DOSSIER CONCOURS · ECO SKILLS CHALLENGE 2027 (EIFFAGE / AGORIZE)",
        "visual": ROOT / "assets" / "visuels" / "visuel_roadmap_deploiement_mondial.jpg",
        "visual_caption": "Trajectoire de déploiement : Concours & Pilote Cameroun → Afrique → Monde",
    },
    {
        "src": ROOT / "01-concours-ecoskills-2027" / "03-supply-chain-reverse-logistics-et-impact.md",
        "folder": ROOT / "01-concours-ecoskills-2027",
        "badge": "DOSSIER CONCOURS · SUPPLY CHAIN, REVENUS PAR ACTEUR & IMPACT MRV",
        "visual": ROOT / "assets" / "visuels" / "visuel_modele_economique_budget.jpg",
        "visual_caption": "Modèle économique circulaire, flux matières et création de valeur par acteur",
    },
    {
        "src": ROOT / "01-concours-ecoskills-2027" / "04-repartition-taches-equipe-et-echeances.md",
        "folder": ROOT / "01-concours-ecoskills-2027",
        "badge": "DOSSIER CONCOURS · PLANNING ÉQUIPE, DÉMO MVP & SOUMISSION AGORIZE",
        "visual": None,
        "visual_caption": None,
    },
    {
        "src": ROOT / "01-concours-ecoskills-2027" / "05-plan-affinement-presentation-et-demo-mvp.md",
        "folder": ROOT / "01-concours-ecoskills-2027",
        "badge": "DOSSIER CONCOURS · PLAN DECK EIFFAGE, DÉMO MVP & VIDÉO TEASING",
        "visual": ROOT / "assets" / "visuels" / "visuel_innovation_3_piliers.jpg",
        "visual_caption": "Les 3 piliers démontrés dans le prototype MVP et la vidéo teasing",
    },
    # Folder 2: Implémentation Cameroun & Roadmap Globale
    {
        "src": ROOT / "02-implementation-cameroun-roadmap" / "01-roadmap-generale-cameroun-afrique-monde.md",
        "folder": ROOT / "02-implementation-cameroun-roadmap",
        "badge": "ROADMAP GÉNÉRALE · PHASE 1 CAMEROUN → PHASE 2 AFRIQUE → PHASE 3 MONDE",
        "visual": ROOT / "assets" / "visuels" / "visuel_impact_duplicabilite_mondiale.jpg",
        "visual_caption": "Du pilote camerounais (Yaoundé/Douala) vers l'Afrique et l'international",
    },
    {
        "src": ROOT / "02-implementation-cameroun-roadmap" / "02-cahier-des-charges-implementation-cameroun.md",
        "folder": ROOT / "02-implementation-cameroun-roadmap",
        "badge": "IMPLÉMENTATION CAMEROUN (PHASE 1) · CAHIER DES CHARGES TECHNIQUE & TERRAIN",
        "visual": ROOT / "assets" / "visuels" / "visuel_boucle_circulaire.jpg",
        "visual_caption": "Boucle circulaire locale adaptée au contexte camerounais (App légère 3G/4G & USSD/SMS)",
    },
    {
        "src": ROOT / "02-implementation-cameroun-roadmap" / "03-contributions-economie-emploi-villes-propres.md",
        "folder": ROOT / "02-implementation-cameroun-roadmap",
        "badge": "IMPLÉMENTATION CAMEROUN (PHASE 1) · ÉCONOMIE, EMPLOI & VILLES PROPRES",
        "visual": ROOT / "assets" / "visuels" / "visuel_comparatif_lineaire_vs_circulaire.jpg",
        "visual_caption": "Passage du modèle linéaire coûteux au modèle circulaire créateur d'emplois et de revenus",
    },
    {
        "src": ROOT / "02-implementation-cameroun-roadmap" / "04-flux-operationnels-et-gouvernance-locale.md",
        "folder": ROOT / "02-implementation-cameroun-roadmap",
        "badge": "IMPLÉMENTATION CAMEROUN (PHASE 1) · FLUX MATIÈRES, COÛTS & GOUVERNANCE",
        "visual": ROOT / "assets" / "visuels" / "visuel_boucle_circulaire_mondiale.jpg",
        "visual_caption": "Chaîne opérationnelle locale : Citoyens, Trieurs, HYSACAM, Communes & Recycleurs",
    },
    {
        "src": ROOT / "02-implementation-cameroun-roadmap" / "05-plan-execution-equipe-cameroun.md",
        "folder": ROOT / "02-implementation-cameroun-roadmap",
        "badge": "IMPLÉMENTATION CAMEROUN (PHASE 1) · PLAN D'EXÉCUTION KERNEL FORGE & ÉQUIPE",
        "visual": None,
        "visual_caption": None,
    },
    {
        "src": ROOT / "02-implementation-cameroun-roadmap" / "06-cahier-des-charges-partenariat-hysacam.md",
        "folder": ROOT / "02-implementation-cameroun-roadmap",
        "badge": "DOSSIER PARTENARIAT HYSACAM · CAHIER DES CHARGES, BUDGET SOURCÉ & VISION 3 ANS",
        "visual": ROOT / "assets" / "visuels-ia" / "ia_hysacam_ville_propre_tri.jpg",
        "visual_caption": "Vision terrain HYSACAM × Éco-Responsable : tri assisté aux points de collecte, emplois formels et Villes Propres",
    },
]


def parse_markdown_blocks(md_text: str):
    """Parse Markdown into structured blocks: h1, h2, h3, para, bullet, numbered, quote, table, mermaid, hr."""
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
        # Code / Mermaid fence
        if stripped.startswith("```"):
            lang = stripped[3:].strip().lower()
            code_lines = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1
            if lang == "mermaid":
                # Convert mermaid nodes cleanly into readable flow lines
                flow_steps = []
                for cl in code_lines:
                    matches = re.findall(r'"([^"]+)"', cl)
                    for m in matches:
                        clean_m = m.replace("<br/>", " — ").replace("<br>", " — ")
                        if clean_m not in flow_steps:
                            flow_steps.append(clean_m)
                blocks.append(("flow", flow_steps))
            else:
                blocks.append(("code", "\n".join(code_lines)))
            continue
        # Headings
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
        # Blockquote
        if stripped.startswith(">"):
            q_lines = []
            while i < n and lines[i].strip().startswith(">"):
                q_lines.append(lines[i].strip().lstrip(">").strip())
                i += 1
            blocks.append(("quote", " ".join(q_lines)))
            continue
        # Table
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
        # Bullet list
        if re.match(r"^(\s*)[-\*]\s+", line):
            items = []
            while i < n and re.match(r"^(\s*)[-\*]\s+", lines[i]):
                indent = len(re.match(r"^(\s*)", lines[i]).group(1))
                text = re.sub(r"^\s*[-\*]\s+", "", lines[i]).strip()
                items.append((indent // 2, text))
                i += 1
            blocks.append(("bullets", items))
            continue
        # Numbered list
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
        # Regular paragraph
        p_lines = [stripped]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if (
                not nxt
                or nxt == "---"
                or nxt.startswith("#")
                or nxt.startswith(">")
                or nxt.startswith("|")
                or nxt.startswith("```")
                or re.match(r"^[-\*]\s+", nxt)
                or re.match(r"^\d+\.\s+", nxt)
            ):
                break
            p_lines.append(nxt)
            i += 1
        blocks.append(("para", " ".join(p_lines)))
    return blocks


def clean_md_links(text: str) -> str:
    """Replace [label](url) with label."""
    return re.sub(r"\[([^\]]+)\]\([^\)]+\)", r"\1", text)


def md_to_rl_markup(text: str) -> str:
    """Convert basic Markdown inline formatting to ReportLab XML markup safely."""
    text = clean_md_links(text)
    text = text.replace("<br>", "\n").replace("<br/>", "\n")
    # Protect inline code first so asterisks inside code (e.g., *123#) don't break bold/italic
    code_tokens = []
    def _save_code(m):
        code_tokens.append(escape(m.group(1)))
        return f"@@CODE{len(code_tokens) - 1}@@"
    text = re.sub(r"`([^`]+)`", _save_code, text)
    text = escape(text)
    text = text.replace("\n", "<br/>")
    # Bold + Italic
    text = re.sub(r"\*\*\*([^\*]+)\*\*\*", r"<b><i>\1</i></b>", text)
    # Bold
    text = re.sub(r"\*\*([^\*]+)\*\*", r"<b>\1</b>", text)
    # Italic
    text = re.sub(r"\*([^\*]+)\*", r"<i>\1</i>", text)
    # Restore inline code
    for idx, cval in enumerate(code_tokens):
        text = text.replace(f"@@CODE{idx}@@", f'<font name="DejaVu" color="#0F766E"><b>{cval}</b></font>')
    return text


def add_formatted_runs(p, text: str, base_size=10, base_color=RGBColor(0x1E, 0x29, 0x3B)):
    """Add formatted runs (bold, italic, inline code) to a python-docx paragraph."""
    text = clean_md_links(text).replace("<br>", "\n").replace("<br/>", "\n")
    pattern = re.compile(r"(\*\*[^\*]+\*\*|\*[^\*]+\*|`[^`]+`)")
    parts = pattern.split(text)
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            run = p.add_run(part[2:-2])
            run.bold = True
            run.font.size = Pt(base_size)
            run.font.name = "Calibri"
            run.font.color.rgb = base_color
        elif part.startswith("*") and part.endswith("*"):
            run = p.add_run(part[1:-1])
            run.italic = True
            run.font.size = Pt(base_size)
            run.font.name = "Calibri"
            run.font.color.rgb = base_color
        elif part.startswith("`") and part.endswith("`"):
            run = p.add_run(part[1:-1])
            run.bold = True
            run.font.size = Pt(base_size - 0.5)
            run.font.name = "Consolas"
            run.font.color.rgb = RGBColor(0x0F, 0x76, 0x6E)
        else:
            run = p.add_run(part)
            run.font.size = Pt(base_size)
            run.font.name = "Calibri"
            run.font.color.rgb = base_color


def set_cell_shading(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)


def set_cell_margins(cell, top=80, bottom=80, left=110, right=110):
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
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="6" w:space="0" w:color="{HEX_PRIMARY}"/>'
        f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="{HEX_PRIMARY}"/>'
        f'<w:left w:val="none"/>'
        f'<w:right w:val="none"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
        f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
        f"</w:tblBorders>"
    )
    tblPr.append(borders)


def add_page_number_field(run):
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w"))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls("w"))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w"))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w"))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)


def build_docx(spec, blocks, out_path: Path):
    doc = docx.Document()

    # Page setup A4
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.0)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(1.9)
    section.right_margin = Cm(1.9)
    section.different_first_page_header_footer = True

    title_text = next((b[1] for b in blocks if b[0] == "h1"), out_path.stem)

    # Running Header (pages 2+)
    header = section.header
    hp = header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    if LOGO_PATH.exists():
        hrun = hp.add_run()
        hrun.add_picture(str(LOGO_PATH), width=Cm(1.0))
        hp.add_run("   ")
    r_ht = hp.add_run(f"ÉCO-RESPONSABLE  |  {title_text}")
    r_ht.font.name = "Calibri"
    r_ht.font.size = Pt(8.5)
    r_ht.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    # Running Footer (pages 2+)
    footer = section.footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_ft = fp.add_run("Éco-Responsable — « Être écoresponsable, c'est entrer dans la boucle »   |   Page ")
    r_ft.font.name = "Calibri"
    r_ft.font.size = Pt(8.5)
    r_ft.font.color.rgb = RGBColor(0x47, 0x55, 0x69)
    r_pg = fp.add_run()
    r_pg.font.name = "Calibri"
    r_pg.font.size = Pt(8.5)
    r_pg.font.bold = True
    r_pg.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)
    add_page_number_field(r_pg)

    # Cover Header Banner Table (Logo + Badge + Title)
    banner = doc.add_table(rows=1, cols=2)
    banner.alignment = WD_TABLE_ALIGNMENT.CENTER
    banner.autofit = False
    c0, c1 = banner.rows[0].cells
    c0.width = Cm(3.2)
    c1.width = Cm(14.0)
    set_cell_shading(c0, HEX_PRIMARY)
    set_cell_shading(c1, HEX_PRIMARY)
    set_cell_margins(c0, 140, 140, 140, 100)
    set_cell_margins(c1, 140, 140, 100, 140)
    c0.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    c1.vertical_alignment = WD_ALIGN_VERTICAL.CENTER

    p_logo = c0.paragraphs[0]
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if LOGO_PATH.exists():
        p_logo.add_run().add_picture(str(LOGO_PATH), width=Cm(2.4))

    p_badge = c1.paragraphs[0]
    p_badge.paragraph_format.space_after = Pt(4)
    rb = p_badge.add_run(spec["badge"])
    rb.font.name = "Calibri"
    rb.font.size = Pt(8.5)
    rb.font.bold = True
    rb.font.color.rgb = RGBColor(0xBB, 0xF7, 0xD0)

    p_title = c1.add_paragraph()
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(4)
    rt = p_title.add_run(title_text)
    rt.font.name = "Calibri"
    rt.font.size = Pt(16.5)
    rt.font.bold = True
    rt.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    p_sub = c1.add_paragraph()
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(0)
    rs = p_sub.add_run("Équipe Internationale Éco-Responsable (Cameroun & Vietnam)  ·  Décembre 2026")
    rs.font.name = "Calibri"
    rs.font.size = Pt(9)
    rs.font.italic = True
    rs.font.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)

    doc.add_paragraph().paragraph_format.space_after = Pt(2)

    # Optional Hero Visual
    if spec["visual"] and spec["visual"].exists():
        pv = doc.add_paragraph()
        pv.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pv.paragraph_format.space_before = Pt(4)
        pv.paragraph_format.space_after = Pt(2)
        pv.add_run().add_picture(str(spec["visual"]), width=Cm(15.2))
        if spec["visual_caption"]:
            pc = doc.add_paragraph()
            pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pc.paragraph_format.space_after = Pt(8)
            rc = pc.add_run(spec["visual_caption"])
            rc.font.name = "Calibri"
            rc.font.size = Pt(8.5)
            rc.font.italic = True
            rc.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    first_h1_skipped = False
    for btype, content in blocks:
        if btype == "h1":
            if not first_h1_skipped:
                first_h1_skipped = True
                continue
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(4)
            r = p.add_run(content)
            r.font.name = "Calibri"
            r.font.size = Pt(14)
            r.font.bold = True
            r.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)
        elif btype == "h2":
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            pPr = p._p.get_or_add_pPr()
            pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="8" w:space="2" w:color="{HEX_SECONDARY}"/></w:pBdr>')
            pPr.append(pBdr)
            r = p.add_run(content)
            r.font.name = "Calibri"
            r.font.size = Pt(12.5)
            r.font.bold = True
            r.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)
        elif btype == "h3":
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(content)
            r.font.name = "Calibri"
            r.font.size = Pt(11)
            r.font.bold = True
            r.font.color.rgb = RGBColor(0x0F, 0x76, 0x6E)
        elif btype == "hr":
            continue
        elif btype == "para":
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(5)
            p.paragraph_format.line_spacing = 1.15
            add_formatted_runs(p, content, base_size=10)
        elif btype == "quote":
            tbl = doc.add_table(rows=1, cols=1)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            cell = tbl.rows[0].cells[0]
            cell.width = Cm(17.2)
            set_cell_shading(cell, HEX_LIGHT_BG)
            set_cell_margins(cell, 100, 100, 160, 140)
            tcPr = cell._tc.get_or_add_tcPr()
            tcBorders = parse_xml(
                f'<w:tcBorders {nsdecls("w")}>'
                f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{HEX_PRIMARY}"/>'
                f'<w:top w:val="none"/><w:right w:val="none"/><w:bottom w:val="none"/>'
                f"</w:tcBorders>"
            )
            tcPr.append(tcBorders)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            add_formatted_runs(p, content, base_size=9.5, base_color=RGBColor(0x1B, 0x5E, 0x20))
            doc.add_paragraph().paragraph_format.space_after = Pt(2)
        elif btype == "flow":
            tbl = doc.add_table(rows=1, cols=1)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            cell = tbl.rows[0].cells[0]
            cell.width = Cm(17.2)
            set_cell_shading(cell, HEX_ZEBRA)
            set_cell_margins(cell, 100, 100, 140, 140)
            tcPr = cell._tc.get_or_add_tcPr()
            tcBorders = parse_xml(
                f'<w:tcBorders {nsdecls("w")}>'
                f'<w:top w:val="single" w:sz="6" w:space="0" w:color="{HEX_SECONDARY}"/>'
                f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="{HEX_SECONDARY}"/>'
                f'<w:left w:val="single" w:sz="18" w:space="0" w:color="{HEX_SECONDARY}"/>'
                f'<w:right w:val="single" w:sz="6" w:space="0" w:color="{HEX_SECONDARY}"/>'
                f"</w:tcBorders>"
            )
            tcPr.append(tcBorders)
            p0 = cell.paragraphs[0]
            r0 = p0.add_run("SCHÉMA DE FLUX OPÉRATIONNEL :")
            r0.bold = True
            r0.font.name = "Calibri"
            r0.font.size = Pt(9)
            r0.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)
            for idx, step in enumerate(content):
                ps = cell.add_paragraph()
                ps.paragraph_format.space_before = Pt(2)
                ps.paragraph_format.space_after = Pt(2)
                prefix = "→  " if idx > 0 else "●  "
                rs = ps.add_run(prefix + step)
                rs.font.name = "Calibri"
                rs.font.size = Pt(9.2)
                rs.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
            doc.add_paragraph().paragraph_format.space_after = Pt(3)
        elif btype == "bullets":
            for indent, text in content:
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Cm(0.6 + indent * 0.5)
                p.paragraph_format.first_line_indent = Cm(-0.35)
                p.paragraph_format.space_before = Pt(1.5)
                p.paragraph_format.space_after = Pt(3)
                rb = p.add_run("▪  " if indent == 0 else "◦  ")
                rb.font.name = "Calibri"
                rb.font.size = Pt(9.5)
                rb.font.color.rgb = RGBColor(0x2E, 0x7D, 0x32)
                add_formatted_runs(p, text, base_size=9.8)
        elif btype == "numbered":
            for indent, num_lbl, text in content:
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Cm(0.7 + indent * 0.5)
                p.paragraph_format.first_line_indent = Cm(-0.45)
                p.paragraph_format.space_before = Pt(1.5)
                p.paragraph_format.space_after = Pt(3)
                rn = p.add_run(f"{num_lbl} ")
                rn.bold = True
                rn.font.name = "Calibri"
                rn.font.size = Pt(9.8)
                rn.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)
                add_formatted_runs(p, text, base_size=9.8)
        elif btype == "table":
            headers, rows = content
            ncols = len(headers)
            tbl = doc.add_table(rows=1 + len(rows), cols=ncols)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            set_table_borders(tbl)
            # Header row
            hdr_cells = tbl.rows[0].cells
            trPr = tbl.rows[0]._tr.get_or_add_trPr()
            trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
            for j, htext in enumerate(headers):
                set_cell_shading(hdr_cells[j], HEX_PRIMARY)
                set_cell_margins(hdr_cells[j], 90, 90, 90, 90)
                hdr_cells[j].vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                p = hdr_cells[j].paragraphs[0]
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                add_formatted_runs(p, htext, base_size=9.0, base_color=RGBColor(0xFF, 0xFF, 0xFF))
                for run in p.runs:
                    run.bold = True
            # Data rows
            for r_idx, row in enumerate(rows):
                rcells = tbl.rows[r_idx + 1].cells
                bg = HEX_ZEBRA if r_idx % 2 == 1 else "FFFFFF"
                for j, val in enumerate(row):
                    set_cell_shading(rcells[j], bg)
                    set_cell_margins(rcells[j], 75, 75, 90, 90)
                    rcells[j].vertical_alignment = WD_ALIGN_VERTICAL.TOP
                    p = rcells[j].paragraphs[0]
                    p.paragraph_format.space_before = Pt(0)
                    p.paragraph_format.space_after = Pt(0)
                    p.paragraph_format.line_spacing = 1.1
                    add_formatted_runs(p, val, base_size=8.8)
            doc.add_paragraph().paragraph_format.space_after = Pt(3)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_path))


def build_pdf(spec, blocks, out_path: Path):
    out_path.parent.mkdir(parents=True, exist_ok=True)
    title_text = next((b[1] for b in blocks if b[0] == "h1"), out_path.stem)

    doc = SimpleDocTemplate(
        str(out_path),
        pagesize=A4,
        leftMargin=1.7 * cm,
        rightMargin=1.7 * cm,
        topMargin=2.2 * cm,
        bottomMargin=2.0 * cm,
        title=title_text,
        author="Équipe Éco-Responsable",
    )

    page_w = A4[0] - 3.4 * cm

    styles = getSampleStyleSheet()
    st_badge = ParagraphStyle("EcoBadge", fontName="DejaVu-Bold", fontSize=7.8, leading=10, textColor=colors.HexColor("#BBF7D0"))
    st_title = ParagraphStyle("EcoTitle", fontName="DejaVu-Bold", fontSize=14.5, leading=18.5, textColor=colors.white)
    st_sub = ParagraphStyle("EcoSub", fontName="DejaVu-Oblique", fontSize=8.3, leading=11, textColor=colors.HexColor("#E2E8F0"))
    st_h2 = ParagraphStyle("EcoH2", fontName="DejaVu-Bold", fontSize=11.5, leading=15, textColor=RL_PRIMARY, spaceBefore=12, spaceAfter=4, keepWithNext=True)
    st_h3 = ParagraphStyle("EcoH3", fontName="DejaVu-Bold", fontSize=10.2, leading=13.5, textColor=colors.HexColor("#0F766E"), spaceBefore=8, spaceAfter=3, keepWithNext=True)
    st_body = ParagraphStyle("EcoBody", fontName="DejaVu", fontSize=9.2, leading=13.2, textColor=RL_DARK, spaceAfter=5, alignment=TA_LEFT)
    st_bullet = ParagraphStyle("EcoBullet", fontName="DejaVu", fontSize=9.0, leading=12.8, textColor=RL_DARK, leftIndent=14, firstLineIndent=-10, spaceAfter=3)
    st_bullet_sub = ParagraphStyle("EcoBulletSub", fontName="DejaVu", fontSize=8.8, leading=12.2, textColor=RL_DARK, leftIndent=26, firstLineIndent=-10, spaceAfter=2.5)
    st_quote = ParagraphStyle("EcoQuote", fontName="DejaVu", fontSize=8.8, leading=12.5, textColor=RL_PRIMARY)
    st_th = ParagraphStyle("EcoTH", fontName="DejaVu-Bold", fontSize=8.2, leading=10.8, textColor=colors.white)
    st_td = ParagraphStyle("EcoTD", fontName="DejaVu", fontSize=8.0, leading=10.8, textColor=RL_DARK)
    st_cap = ParagraphStyle("EcoCap", fontName="DejaVu-Oblique", fontSize=8.0, leading=10.5, textColor=RL_MUTED, alignment=TA_CENTER, spaceAfter=8)
    st_flow = ParagraphStyle("EcoFlow", fontName="DejaVu", fontSize=8.6, leading=12, textColor=RL_DARK)

    story = []

    # Cover Header Banner
    logo_cell = ""
    if LOGO_PATH.exists():
        logo_cell = RLImage(str(LOGO_PATH), width=2.2 * cm, height=2.2 * cm, kind="proportional")
    text_stack = [
        Paragraph(escape(spec["badge"]), st_badge),
        Spacer(1, 3),
        Paragraph(escape(title_text), st_title),
        Spacer(1, 3),
        Paragraph("Équipe Internationale Éco-Responsable (Cameroun &amp; Vietnam)  ·  Décembre 2026", st_sub),
    ]
    banner_tbl = Table([[logo_cell, text_stack]], colWidths=[2.9 * cm, page_w - 2.9 * cm])
    banner_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), RL_PRIMARY),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN", (0, 0), (0, 0), "CENTER"),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
    ]))
    story.append(banner_tbl)
    story.append(Spacer(1, 8))

    # Optional Hero Visual
    if spec["visual"] and spec["visual"].exists():
        with PILImage.open(spec["visual"]) as im:
            iw, ih = im.size
        target_w = min(page_w, 15.6 * cm)
        target_h = target_w * (ih / iw)
        if target_h > 7.8 * cm:
            target_h = 7.8 * cm
            target_w = target_h * (iw / ih)
        story.append(RLImage(str(spec["visual"]), width=target_w, height=target_h))
        if spec["visual_caption"]:
            story.append(Spacer(1, 3))
            story.append(Paragraph(escape(spec["visual_caption"]), st_cap))

    first_h1_skipped = False
    for btype, content in blocks:
        if btype == "h1":
            if not first_h1_skipped:
                first_h1_skipped = True
                continue
            story.append(Paragraph(md_to_rl_markup(content), st_h2))
        elif btype == "h2":
            story.append(Paragraph(md_to_rl_markup(content), st_h2))
            story.append(HRFlowable(width="100%", thickness=1.0, color=RL_SECONDARY, spaceBefore=0, spaceAfter=5))
        elif btype == "h3":
            story.append(Paragraph(md_to_rl_markup(content), st_h3))
        elif btype == "hr":
            continue
        elif btype == "para":
            story.append(Paragraph(md_to_rl_markup(content), st_body))
        elif btype == "quote":
            q_tbl = Table([[Paragraph(md_to_rl_markup(content), st_quote)]], colWidths=[page_w])
            q_tbl.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), RL_LIGHT_BG),
                ("LINEBEFORE", (0, 0), (0, -1), 3.5, RL_PRIMARY),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]))
            story.append(Spacer(1, 3))
            story.append(q_tbl)
            story.append(Spacer(1, 6))
        elif btype == "flow":
            flow_lines = [Paragraph("<b>SCHÉMA DE FLUX OPÉRATIONNEL</b>", st_quote)]
            for idx, step in enumerate(content):
                prefix = "→  " if idx > 0 else "●  "
                flow_lines.append(Paragraph(escape(prefix + step), st_flow))
            f_tbl = Table([[flow_lines]], colWidths=[page_w])
            f_tbl.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), RL_ZEBRA),
                ("BOX", (0, 0), (-1, -1), 0.7, RL_SECONDARY),
                ("LINEBEFORE", (0, 0), (0, -1), 3.0, RL_SECONDARY),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]))
            story.append(Spacer(1, 3))
            story.append(f_tbl)
            story.append(Spacer(1, 6))
        elif btype == "bullets":
            for indent, text in content:
                st = st_bullet if indent == 0 else st_bullet_sub
                bullet_char = '<font color="#2E7D32"><b>▪</b></font> ' if indent == 0 else '<font color="#2E7D32">◦</font> '
                story.append(Paragraph(bullet_char + md_to_rl_markup(text), st))
            story.append(Spacer(1, 2))
        elif btype == "numbered":
            for indent, num_lbl, text in content:
                st = st_bullet if indent == 0 else st_bullet_sub
                prefix = f'<font color="#1B5E20"><b>{escape(num_lbl)}</b></font> '
                story.append(Paragraph(prefix + md_to_rl_markup(text), st))
            story.append(Spacer(1, 2))
        elif btype == "table":
            headers, rows = content
            ncols = len(headers)
            # Compute proportional column widths based on average content length
            col_scores = []
            for j in range(ncols):
                lens = [len(clean_md_links(headers[j]))] + [len(clean_md_links(r[j])) for r in rows]
                avg_len = sum(lens) / max(len(lens), 1)
                col_scores.append(max(min(avg_len, 65), 8))
            total_score = sum(col_scores)
            col_widths = [page_w * (s / total_score) for s in col_scores]
            # Enforce min width of 1.3 cm
            min_w = 1.3 * cm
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
                ("LINEABOVE", (0, 0), (-1, 0), 1.0, RL_PRIMARY),
                ("LINEBELOW", (0, -1), (-1, -1), 1.0, RL_PRIMARY),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]
            for r_idx in range(1, len(table_data)):
                if r_idx % 2 == 0:
                    t_style.append(("BACKGROUND", (0, r_idx), (-1, r_idx), RL_ZEBRA))
            rl_tbl.setStyle(TableStyle(t_style))
            story.append(Spacer(1, 3))
            story.append(rl_tbl)
            story.append(Spacer(1, 6))

    def draw_header_footer(canvas, doc_obj):
        canvas.saveState()
        w, h = A4
        page_num = canvas.getPageNumber()
        # Running header on pages 2+
        if page_num > 1:
            if LOGO_PATH.exists():
                canvas.drawImage(str(LOGO_PATH), 1.7 * cm, h - 1.55 * cm, width=0.8 * cm, height=0.8 * cm, mask="auto", preserveAspectRatio=True)
            canvas.setFont("DejaVu-Bold", 8)
            canvas.setFillColor(RL_PRIMARY)
            canvas.drawString(2.7 * cm, h - 1.25 * cm, "ÉCO-RESPONSABLE")
            canvas.setFont("DejaVu", 7.8)
            canvas.setFillColor(RL_MUTED)
            short_title = title_text if len(title_text) < 75 else title_text[:72] + "..."
            canvas.drawRightString(w - 1.7 * cm, h - 1.25 * cm, short_title)
            canvas.setStrokeColor(RL_SECONDARY)
            canvas.setLineWidth(0.7)
            canvas.line(1.7 * cm, h - 1.7 * cm, w - 1.7 * cm, h - 1.7 * cm)
        # Footer on all pages
        canvas.setStrokeColor(RL_BORDER)
        canvas.setLineWidth(0.5)
        canvas.line(1.7 * cm, 1.55 * cm, w - 1.7 * cm, 1.55 * cm)
        canvas.setFont("DejaVu", 7.8)
        canvas.setFillColor(RL_MUTED)
        canvas.drawString(1.7 * cm, 1.1 * cm, "Éco-Responsable — « Être écoresponsable, c'est entrer dans la boucle »")
        canvas.setFont("DejaVu-Bold", 8)
        canvas.setFillColor(RL_PRIMARY)
        canvas.drawRightString(w - 1.7 * cm, 1.1 * cm, f"Page {page_num}")
        canvas.restoreState()

    doc.build(story, onFirstPage=draw_header_footer, onLaterPages=draw_header_footer)


def main():
    for spec in DOCS_SPEC:
        src = spec["src"]
        md_text = src.read_text(encoding="utf-8")
        blocks = parse_markdown_blocks(md_text)
        stem = src.stem
        docx_out = spec["folder"] / "exports-docx" / f"{stem}.docx"
        pdf_out = spec["folder"] / "exports-pdf" / f"{stem}.pdf"
        build_docx(spec, blocks, docx_out)
        build_pdf(spec, blocks, pdf_out)
        print(f"OK  {docx_out.relative_to(ROOT)}  &  {pdf_out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
