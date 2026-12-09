#!/usr/bin/env python3
"""
Générateur du PDF officiel : Planning de Travail & Répartition d'Équipe — EcoSkills Challenge 2027
Charte Éco-Responsable (#114B36 / #E2B04A / #FAF9F5), Diagramme de Gantt & Relais 24h Cameroun-Vietnam.
"""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm, mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak,
    Image as RLImage, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Circle

BASE = "/home/Eco-Responsable"
OUT_PDF = os.path.join(BASE, "01-concours-ecoskills-2027", "Planning_Travail_Equipe_EcoSkills_2027.pdf")
OUT_PDF_EXPORTS = os.path.join(BASE, "01-concours-ecoskills-2027", "exports-pdf", "06-planning-travail-equipe-horaires.pdf")
LOGO_ECO = os.path.join(BASE, "assets", "logos", "logo_eco_responsable_transparent.png")
LOGO_KF = os.path.join(BASE, "assets", "logos", "logo_kernel_forge.png")

# Palette officielle Éco-Responsable
C_GREEN = colors.HexColor("#114B36")
C_GREEN_DARK = colors.HexColor("#0B3123")
C_GREEN_LIGHT = colors.HexColor("#E8F3EE")
C_GOLD = colors.HexColor("#E2B04A")
C_GOLD_LIGHT = colors.HexColor("#FDF6E3")
C_CREAM = colors.HexColor("#FAF9F5")
C_INK = colors.HexColor("#14241D")
C_MUTED = colors.HexColor("#52645C")
C_BORDER = colors.HexColor("#D5E0DA")
C_RED_SOFT = colors.HexColor("#FCE8E6")
C_RED_TXT = colors.HexColor("#A50E0E")
C_BLUE = colors.HexColor("#1D4ED8")
C_PURPLE = colors.HexColor("#6D28D9")
C_TEAL = colors.HexColor("#0F766E")

W, H = A4

styles = getSampleStyleSheet()
S_H1 = ParagraphStyle("EcoH1", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=16, leading=20, textColor=C_GREEN, spaceBefore=6, spaceAfter=8)
S_H2 = ParagraphStyle("EcoH2", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=11.5, leading=15, textColor=C_GREEN_DARK, spaceBefore=8, spaceAfter=4)
S_BODY = ParagraphStyle("EcoBody", parent=styles["Normal"], fontName="Helvetica", fontSize=8.8, leading=12.5, textColor=C_INK, alignment=TA_LEFT, spaceAfter=4)
S_SMALL = ParagraphStyle("EcoSmall", parent=styles["Normal"], fontName="Helvetica", fontSize=7.8, leading=10.5, textColor=C_MUTED)
S_CELL = ParagraphStyle("EcoCell", parent=styles["Normal"], fontName="Helvetica", fontSize=7.8, leading=10.4, textColor=C_INK)
S_CELL_B = ParagraphStyle("EcoCellB", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=7.8, leading=10.4, textColor=C_INK)
S_TH = ParagraphStyle("EcoTH", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=8.0, leading=10.5, textColor=colors.white)
S_BADGE = ParagraphStyle("EcoBadge", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=8.0, leading=10, textColor=C_GREEN_DARK, alignment=TA_CENTER)


def draw_cover_and_chrome(canvas, doc):
    page_num = canvas.getPageNumber()
    canvas.saveState()
    if page_num == 1:
        # Full-bleed dark forest green background
        canvas.setFillColor(C_GREEN_DARK)
        canvas.rect(0, 0, W, H, stroke=0, fill=1)
        # Decorative diagonal/geometric green accent band
        canvas.setFillColor(C_GREEN)
        canvas.rect(0, H * 0.36, W, H * 0.64, stroke=0, fill=1)
        # Gold top bar & accent stripe
        canvas.setFillColor(C_GOLD)
        canvas.rect(0, H - 10 * mm, W, 10 * mm, stroke=0, fill=1)
        canvas.rect(20 * mm, H * 0.36 - 2 * mm, W - 40 * mm, 2.2 * mm, stroke=0, fill=1)

        # Logos at top
        if os.path.exists(LOGO_ECO):
            canvas.drawImage(LOGO_ECO, 20 * mm, H - 42 * mm, width=28 * mm, height=28 * mm, preserveAspectRatio=True, mask="auto")
        if os.path.exists(LOGO_KF):
            canvas.drawImage(LOGO_KF, W - 46 * mm, H - 40 * mm, width=26 * mm, height=26 * mm, preserveAspectRatio=True, mask="auto")

        # Badge
        canvas.setFillColor(C_GOLD)
        canvas.roundRect(20 * mm, H - 64 * mm, 88 * mm, 8.5 * mm, 4, stroke=0, fill=1)
        canvas.setFillColor(C_GREEN_DARK)
        canvas.setFont("Helvetica-Bold", 8.5)
        canvas.drawString(24 * mm, H - 61 * mm, "ECOSKILLS CHALLENGE 2027  ·  AGORIZE ID 68322")

        # Main Title
        canvas.setFillColor(colors.white)
        canvas.setFont("Helvetica-Bold", 26)
        canvas.drawString(20 * mm, H - 82 * mm, "PLANNING DE TRAVAIL")
        canvas.drawString(20 * mm, H - 94 * mm, "& RÉPARTITION D'ÉQUIPE")

        canvas.setFillColor(C_GOLD)
        canvas.setFont("Helvetica-Bold", 13.5)
        canvas.drawString(20 * mm, H - 107 * mm, "Projet Éco-Responsable — Économie Circulaire & Reverse Logistics")

        # Subtitle
        canvas.setFillColor(colors.HexColor("#DCEAE3"))
        canvas.setFont("Helvetica", 10.2)
        canvas.drawString(20 * mm, H - 120 * mm, "Plan opérationnel calé sur les disponibilités réelles des 5 membres (Cameroun & Vietnam)")
        canvas.drawString(20 * mm, H - 126 * mm, "Objectif impératif : 100 % des livrables terminés et chargés sur Agorize 1 semaine avant la clôture.")

        # 3 Key Milestone Cards on cover
        cards = [
            ("DÉMARRAGE TRAVAIL", "9 Décembre 2026", "Lancement immédiat des 5 membres"),
            ("DÉPÔT AGORIZE (J-7)", "8 Février 2027", "Tout fini & chargé sur le portail"),
            ("CLÔTURE OFFICIELLE", "15 Février 2027", "Tampon sécurité 7 jours (23h59)"),
        ]
        cw = (W - 40 * mm - 12 * mm) / 3.0
        cy = H * 0.36 + 14 * mm
        for i, (lbl, dt, sub) in enumerate(cards):
            cx = 20 * mm + i * (cw + 6 * mm)
            canvas.setFillColor(colors.HexColor("#175C43") if i != 1 else C_GOLD)
            canvas.roundRect(cx, cy, cw, 28 * mm, 6, stroke=0, fill=1)
            canvas.setFillColor(C_GOLD if i != 1 else C_GREEN_DARK)
            canvas.setFont("Helvetica-Bold", 7.8)
            canvas.drawString(cx + 4 * mm, cy + 21 * mm, lbl)
            canvas.setFillColor(colors.white if i != 1 else C_GREEN_DARK)
            canvas.setFont("Helvetica-Bold", 13)
            canvas.drawString(cx + 4 * mm, cy + 12 * mm, dt)
            canvas.setFillColor(colors.HexColor("#D5E7DF") if i != 1 else C_GREEN_DARK)
            canvas.setFont("Helvetica", 7.4)
            canvas.drawString(cx + 4 * mm, cy + 4.5 * mm, sub)

        # Bottom summary block (Team & Roles)
        by = 28 * mm
        canvas.setFillColor(colors.white)
        canvas.setFont("Helvetica-Bold", 10.5)
        canvas.drawString(20 * mm, by + 62 * mm, "ÉQUIPE & ATTRIBUTION DES PÔLES (5 MEMBRES)")
        roles_lines = [
            ("Documentation, Chaîne & Technique :", "Meli William  &  Ngô Xuan Nam"),
            ("Développement / Code (par partition) :", "Nghomsi Feukouo Ravel, Oumou (Nadia~)  &  Meli William"),
            ("Design, Vidéo Pitch, Affiche & Visuels :", "Judith Oceanne  &  Oumou (Nadia~)"),
            ("Marketing, Parcours & Stratégie Jury :", "Ouvert à tous les 5 membres (Contribution collective)"),
        ]
        y_curr = by + 51 * mm
        for k, v in roles_lines:
            canvas.setFillColor(C_GOLD)
            canvas.setFont("Helvetica-Bold", 8.8)
            canvas.drawString(20 * mm, y_curr, "• " + k)
            canvas.setFillColor(colors.HexColor("#E8F2ED"))
            canvas.setFont("Helvetica", 8.8)
            canvas.drawString(86 * mm, y_curr, v)
            y_curr -= 7.2 * mm

        # Footer cover
        canvas.setStrokeColor(colors.HexColor("#265B46"))
        canvas.line(20 * mm, 19 * mm, W - 20 * mm, 19 * mm)
        canvas.setFillColor(colors.HexColor("#A8C5B8"))
        canvas.setFont("Helvetica", 8)
        canvas.drawString(20 * mm, 13 * mm, "Collectif Kernel Forge (Université de Yaoundé I) & Ngô Xuan Nam (Vietnam)  ·  Éco-Responsable")
        canvas.drawRightString(W - 20 * mm, 13 * mm, "Version Officielle — Décembre 2026")
    else:
        # Clean header & footer on inner pages
        canvas.setFillColor(C_GREEN)
        canvas.rect(0, H - 12 * mm, W, 12 * mm, stroke=0, fill=1)
        canvas.setFillColor(C_GOLD)
        canvas.rect(0, H - 13.2 * mm, W, 1.2 * mm, stroke=0, fill=1)
        canvas.setFillColor(colors.white)
        canvas.setFont("Helvetica-Bold", 8.5)
        canvas.drawString(16 * mm, H - 8 * mm, "ÉCO-RESPONSABLE  ·  PLANNING DE TRAVAIL ECOSKILLS CHALLENGE 2027")
        canvas.setFont("Helvetica", 8)
        canvas.drawRightString(W - 16 * mm, H - 8 * mm, "Dépôt cible : 8 Février 2027 (J-7)")

        canvas.setStrokeColor(C_BORDER)
        canvas.line(16 * mm, 14 * mm, W - 16 * mm, 14 * mm)
        canvas.setFillColor(C_MUTED)
        canvas.setFont("Helvetica", 7.8)
        canvas.drawString(16 * mm, 9 * mm, "Document opérationnel interne — Équipe Éco-Responsable (Cameroun UTC+1 & Vietnam UTC+7)")
        canvas.drawRightString(W - 16 * mm, 9 * mm, f"Page {page_num}")
    canvas.restoreState()


def build_24h_relay_diagram():
    """Diagramme horizontal 24h (00h -> 24h heure camerounaise WAT) montrant les créneaux de chaque membre."""
    dw, dh = W - 32 * mm, 150
    d = Drawing(dw, dh)
    d.add(Rect(0, 0, dw, dh, fillColor=C_CREAM, strokeColor=C_BORDER, strokeWidth=0.8, rx=6, ry=6))
    d.add(String(10, dh - 14, "CARTE DES DISPONIBILITÉS SUR 24H (HEURE CAMEROUNAISE WAT / UTC+1)", fontName="Helvetica-Bold", fontSize=8.5, fillColor=C_GREEN))

    left_lbl = 92
    chart_w = dw - left_lbl - 14
    top_y = dh - 32
    row_h = 20

    # Hour grid 0, 3, 6, 9, 12, 15, 18, 21, 24
    for h in range(0, 25, 3):
        x = left_lbl + (h / 24.0) * chart_w
        d.add(Line(x, 18, x, top_y + 4, strokeColor=colors.HexColor("#DCE4E0"), strokeWidth=0.6))
        d.add(String(x - 6, 8, f"{h:02d}h", fontName="Helvetica", fontSize=7, fillColor=C_MUTED))

    # Highlight collective evening sync zone 21h-24h
    sx = left_lbl + (21 / 24.0) * chart_w
    sw = (3 / 24.0) * chart_w
    d.add(Rect(sx, 18, sw, top_y - 14, fillColor=colors.HexColor("#FEF3C7"), strokeWidth=0))
    d.add(String(sx + 4, top_y + 5, "SYNCHRO SOIR", fontName="Helvetica-Bold", fontSize=6.2, fillColor=colors.HexColor("#92400E")))

    members = [
        ("Ravel (Lead Dev)", [(19, 24)], C_GREEN, "19h–00h+ (7j/7)"),
        ("Ngô Nam (VN)", [(16, 19)], C_TEAL, "16h–19h WAT (22h–01h VN)"),
        ("Meli William", [(3, 5), (21, 24)], C_BLUE, "03h–05h & 21h+ (7j/7)"),
        ("Judith Oceanne", [(3, 5), (21, 24)], C_PURPLE, "03h–05h & 21h+ (7j/7)"),
        ("Nadia (Lun/Mar/Jeu/Ven)", [(9, 12), (14, 16)], C_GOLD, "09h–12h (L/M/J) · 14h–16h (V)"),
    ]
    for idx, (name, slots, col, note) in enumerate(members):
        y = top_y - 16 - idx * row_h
        d.add(String(8, y + 4, name, fontName="Helvetica-Bold", fontSize=7.4, fillColor=C_INK))
        d.add(Rect(left_lbl, y + 1, chart_w, 13, fillColor=colors.white, strokeColor=C_BORDER, strokeWidth=0.4))
        for a, b in slots:
            bx = left_lbl + (a / 24.0) * chart_w
            bw = ((b - a) / 24.0) * chart_w
            d.add(Rect(bx, y + 1.5, bw, 12, fillColor=col, strokeWidth=0, rx=2, ry=2))
        # Label inside or beside
        d.add(String(left_lbl + 4, y + 4, note, fontName="Helvetica", fontSize=6.3, fillColor=C_MUTED))

    return d


def build_gantt_diagram():
    """Diagramme de Gantt visuel de S1 (9 déc. 2026) à S10 (15 fév. 2027)."""
    dw, dh = W - 32 * mm, 185
    d = Drawing(dw, dh)
    d.add(Rect(0, 0, dw, dh, fillColor=C_CREAM, strokeColor=C_BORDER, strokeWidth=0.8, rx=6, ry=6))
    d.add(String(10, dh - 14, "DIAGRAMME DE GANTT — 9 SEMAINES DE PRODUCTION + 1 SEMAINE DE SÉCURITÉ", fontName="Helvetica-Bold", fontSize=8.5, fillColor=C_GREEN))

    left_lbl = 148
    chart_w = dw - left_lbl - 12
    weeks = ["S1\n09/12", "S2\n14/12", "S3\n21/12", "S4\n28/12", "S5\n04/01", "S6\n11/01", "S7\n18/01", "S8\n25/01", "S9\n01/02", "S10\n09/02"]
    col_w = chart_w / 10.0
    top_y = dh - 36

    # Draw week columns
    for i, wk in enumerate(weeks):
        x = left_lbl + i * col_w
        if i == 9:
            d.add(Rect(x, 16, col_w, top_y - 12, fillColor=C_RED_SOFT, strokeWidth=0))
        d.add(Line(x, 16, x, top_y + 8, strokeColor=colors.HexColor("#DCE4E0"), strokeWidth=0.5))
        lines = wk.split("\n")
        d.add(String(x + 4, top_y + 1, lines[0], fontName="Helvetica-Bold", fontSize=6.8, fillColor=C_RED_TXT if i == 9 else C_GREEN_DARK))
        d.add(String(x + 2, top_y - 7, lines[1], fontName="Helvetica", fontSize=6.0, fillColor=C_MUTED))

    # Deadline vertical line at end of S9 (8 Feb 2027)
    x_j7 = left_lbl + 9 * col_w
    d.add(Line(x_j7, 14, x_j7, top_y + 10, strokeColor=C_RED_TXT, strokeWidth=1.5))
    d.add(String(x_j7 - 48, 5, "DÉPÔT AGORIZE 08/02", fontName="Helvetica-Bold", fontSize=6.5, fillColor=C_RED_TXT))

    tasks = [
        ("1. Doc, Supply Chain & MRV (William, Nam)", 0, 2.5, C_TEAL),
        ("2. Design Figma 300 écrans & Affiche (Nadia, Oc.)", 0.3, 3.0, C_PURPLE),
        ("3. Backend Appwrite & USSD *123# (William, Ravel)", 1.0, 4.5, C_BLUE),
        ("4. Frontend Web, Back-Office 3D & Apps (Ravel, Nadia)", 1.5, 6.2, C_GREEN),
        ("5. Tests QA, Données Démo & Parcours (Oc., Tous)", 5.0, 7.3, C_GOLD),
        ("6. Vidéo Pitch, Montage & Deck v3 (Oc., Nadia, Tous)", 6.0, 8.2, colors.HexColor("#D97706")),
        ("7. Audit Final & UPLOAD AGORIZE (Ravel + Tous)", 7.8, 9.0, C_RED_TXT),
        ("8. Tampon Sécurité / Retouches Ultime (Clôture 15/02)", 9.0, 10.0, colors.HexColor("#9CA3AF")),
    ]
    row_h = 16.5
    for idx, (label, s, e, col) in enumerate(tasks):
        y = top_y - 22 - idx * row_h
        d.add(String(8, y + 3, label, fontName="Helvetica", fontSize=6.9, fillColor=C_INK))
        bx = left_lbl + s * col_w
        bw = (e - s) * col_w
        d.add(Rect(bx, y + 1, bw, 11, fillColor=col, strokeWidth=0, rx=2.5, ry=2.5))

    return d


def styled_table(data, col_widths, header_bg=C_GREEN):
    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, C_CREAM]),
        ("GRID", (0, 0), (-1, -1), 0.45, C_BORDER),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return t


def member_card(name, subtitle, schedule, poles, tasks_list, handoff):
    rows = [
        [Paragraph(f"<b>{name}</b>  —  {subtitle}", ParagraphStyle("mcH", parent=S_TH, fontSize=9.2))],
        [Paragraph(f"<b>Créneaux :</b> {schedule}   |   <b>Pôles :</b> {poles}", ParagraphStyle("mcS", parent=S_CELL, textColor=C_GREEN_DARK))],
        [Paragraph("<br/>".join([f"• <b>{w} :</b> {desc}" for w, desc in tasks_list]), S_CELL)],
        [Paragraph(f"<b>Passation (Handoff) :</b> {handoff}", ParagraphStyle("mcF", parent=S_SMALL, textColor=C_INK))],
    ]
    t = Table(rows, colWidths=[W - 32 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), C_GREEN),
        ("BACKGROUND", (0, 1), (-1, 1), C_GREEN_LIGHT),
        ("BACKGROUND", (0, 2), (-1, 2), colors.white),
        ("BACKGROUND", (0, 3), (-1, 3), C_GOLD_LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.7, C_GREEN),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, C_BORDER),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return KeepTogether([t, Spacer(1, 7)])


def build_pdf():
    doc = SimpleDocTemplate(
        OUT_PDF,
        pagesize=A4,
        leftMargin=16 * mm,
        rightMargin=16 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm,
        title="Planning de Travail Équipe — EcoSkills Challenge 2027",
        author="Équipe Éco-Responsable (Kernel Forge & Ngô Xuan Nam)",
    )

    story = []
    # Page 1 is drawn by canvas callback (cover)
    story.append(Spacer(1, 1))
    story.append(PageBreak())

    # ================= PAGE 2 : GOUVERNANCE & DISPONIBILITES =================
    story.append(Paragraph("1. Gouvernance, Pôles de Responsabilité & Disponibilités", S_H1))
    story.append(Paragraph(
        "Pour garantir que <b>100 % des livrables soient finalisés et déjà déposés sur la plateforme Agorize (EcoSkills Challenge 2027) au plus tard le lundi 8 février 2027</b> — soit exactement <b>1 semaine avant la date limite officielle du 15 février 2027</b> — l'équipe fonctionne en <b>relais continu 24h (Cameroun UTC+1 ↔ Vietnam UTC+7)</b>.",
        S_BODY
    ))

    # Roles & Availability Table
    role_data = [
        [Paragraph(h, S_TH) for h in ["Membre", "Disponibilités exactes (Heure Cameroun WAT)", "Pôle(s) assigné(s)", "Livrables majeurs"]],
        [
            Paragraph("<b>Nghomsi Feukouo Ravel</b><br/><i>Chef d'équipe & Lead Dev</i>", S_CELL),
            Paragraph("<b>Tous les jours</b> à partir de <b>19h00</b>", S_CELL),
            Paragraph("<b>Code (Lead)</b> + Architecture + Coordination + Marketing/Parcours", S_CELL),
            Paragraph("Appwrite, Carte 3D OSM/CoMaps, Apps Mobile/Desktop, CI/CD Vercel, soumission officielle Agorize", S_CELL),
        ],
        [
            Paragraph("<b>Ngô Xuan Nam</b><br/><i>Vietnam (UTC+7 / +6h)</i>", S_CELL),
            Paragraph("<b>Tous les jours</b> de <b>16h00 à 19h00</b> WAT<br/><i>(22h00–01h00 heure Vietnam)</i>", S_CELL),
            Paragraph("<b>Documentation, Supply Chain & Technique</b> + Marketing/Parcours", S_CELL),
            Paragraph("Dossier Supply Chain & Reverse Logistics BTP (Eiffage), modèle CAPEX/OPEX, MRV Carbone, rush vidéo VN", S_CELL),
        ],
        [
            Paragraph("<b>Meli William</b><br/><i>ICT4D — Cameroun</i>", S_CELL),
            Paragraph("<b>Tous les jours</b> après <b>21h00</b><br/>ET de <b>03h00 à 05h00</b>", S_CELL),
            Paragraph("<b>Documentation & Technique</b> + <b>Code (partition Backend/USSD)</b> + Marketing", S_CELL),
            Paragraph("Dossier technique/architecture, schéma BDD Appwrite, Functions, Passerelle USSD *123#, modèle opérateur Camtel", S_CELL),
        ],
        [
            Paragraph("<b>Judith Oceanne</b><br/><i>Design, Produit & QA</i>", S_CELL),
            Paragraph("<b>Tous les jours</b> après <b>21h00</b><br/>ET de <b>03h00 à 05h00</b>", S_CELL),
            Paragraph("<b>Design, Vidéo, Affiche & Visuels</b> + QA + Marketing/Parcours", S_CELL),
            Paragraph("Scénario & montage vidéo pitch/démo 1080p, affiche officielle projet, QA des 5 plateformes, checklist Agorize", S_CELL),
        ],
        [
            Paragraph("<b>Oumou (Nadia~)</b><br/><i>Frontend & UI/UX</i>", S_CELL),
            Paragraph("<b>Lun, Mar, Jeu :</b> 09h00–12h00<br/><b>Vendredi :</b> 14h00–16h00", S_CELL),
            Paragraph("<b>Design, Vidéo & Affiche</b> + <b>Code (partition Frontend)</b> + Marketing", S_CELL),
            Paragraph("Figma 300 écrans, habillage visuel affiche/deck/vidéo, intégration UI Web Marketplace & composants Flutter", S_CELL),
        ],
    ]
    story.append(styled_table(role_data, [34 * mm, 41 * mm, 42 * mm, 61 * mm]))
    story.append(Spacer(1, 8))
    story.append(build_24h_relay_diagram())
    story.append(Spacer(1, 8))

    story.append(Paragraph("Règles de Synchronisation & Relais 24h (Zéro Temps Mort)", S_H2))
    sync_data = [
        [Paragraph(h, S_TH) for h in ["Créneau (WAT)", "Membres actifs", "Protocole de travail & Passation"]],
        [Paragraph("<b>03h00 – 05h00</b><br/>(Tous les jours)", S_CELL), Paragraph("<b>William + Oceanne</b>", S_CELL), Paragraph("Deep-work calme : rédaction technique/code Backend (William) + montage vidéo/design/QA (Oceanne). Push GitHub/Figma avant 05h00.", S_CELL)],
        [Paragraph("<b>09h00 – 12h00</b> (L/M/J)<br/><b>14h00 – 16h00</b> (Ven)", S_CELL), Paragraph("<b>Nadia</b>", S_CELL), Paragraph("Production maquettes Figma, affiche, assets vidéo & commits Frontend. Résumé vocal/écrit sur WhatsApp avant 12h00 (16h00 ven.) pour le relais du soir.", S_CELL)],
        [Paragraph("<b>16h00 – 19h00</b><br/>(Tous les jours)", S_CELL), Paragraph("<b>Ngô Xuan Nam</b>", S_CELL), Paragraph("Supply Chain, Reverse Logistics BTP, calculs MRV & revue dossier. <b>Point relais rapide à 19h00 pile avec Ravel</b> (15 min) pour passation Vietnam → Cameroun.", S_CELL)],
        [Paragraph("<b>19h00 – 21h00</b><br/>(Tous les jours)", S_CELL), Paragraph("<b>Ravel</b>", S_CELL), Paragraph("Intégration des commits de Nadia & documents de Nam, développement Lead (Appwrite, 3D OSM/CoMaps, Mobile), revue des PRs.", S_CELL)],
        [Paragraph("<b>21h00 – 23h30</b><br/>(Tous les jours)", S_CELL), Paragraph("<b>Ravel + William + Oceanne</b>", S_CELL), Paragraph("<b>Créneau d'or de synchronisation :</b> pair-programming Code/Backend, tests QA en direct, validation vidéo/affiche et déblocage immédiat.", S_CELL)],
    ]
    story.append(styled_table(sync_data, [36 * mm, 36 * mm, 106 * mm], header_bg=C_GREEN_DARK))
    story.append(PageBreak())

    # ================= PAGE 3 : GANTT & FEUILLE DE ROUTE 9 SEMAINES =================
    story.append(Paragraph("2. Calendrier Maître & Diagramme de Gantt (9 Déc. 2026 → 8 Fév. 2027)", S_H1))
    story.append(Paragraph(
        "Le calendrier est découpé en <b>9 semaines actives de production</b> aboutissant au <b>chargement complet sur Agorize le 8 février 2027</b>, suivi d'une <b>Semaine 10 tampon (9 – 15 février 2027)</b> dédiée uniquement à la relecture ultime et aux éventuels ajustements avant la clôture officielle.",
        S_BODY
    ))
    story.append(build_gantt_diagram())
    story.append(Spacer(1, 8))

    weeks_data = [
        [Paragraph(h, S_TH) for h in ["Semaine", "Dates", "Objectif prioritaire", "Livrables validés en fin de semaine", "Pilotes"]],
        [Paragraph("<b>S1</b>", S_CELL_B), Paragraph("09 – 13 déc.<br/>2026", S_CELL), Paragraph("Cadrage, BDD Appwrite & Charte Figma", S_CELL), Paragraph("Appwrite provisionné (8 collections + 3 buckets), plan final doc technique & Supply Chain, maquettes clés Figma", S_CELL), Paragraph("Ravel, William, Nam, Nadia", S_CELL)],
        [Paragraph("<b>S2</b>", S_CELL_B), Paragraph("14 – 20 déc.<br/>2026", S_CELL), Paragraph("Dossier Technique, Supply Chain & Affiche v1", S_CELL), Paragraph("Cahier technique + Reverse Logistics BTP + MRV finalisés (DOCX/PDF) ; maquette Affiche projet v1", S_CELL), Paragraph("William, Nam, Oceanne, Nadia", S_CELL)],
        [Paragraph("<b>S3</b>", S_CELL_B), Paragraph("21 – 27 déc.<br/>2026", S_CELL), Paragraph("Sprint Code 1 : Backend, USSD & Web", S_CELL), Paragraph("4 Functions Appwrite actives, Passerelle USSD *123# testée, Web Marketplace connectée Appwrite live", S_CELL), Paragraph("William, Ravel, Nadia", S_CELL)],
        [Paragraph("<b>S4</b>", S_CELL_B), Paragraph("28 déc. – 03 janv.<br/>2027", S_CELL), Paragraph("Sprint Code 2 : Back-Office 3D & Mobile", S_CELL), Paragraph("Back-Office Carte 3D ramifiée connecté Appwrite + écrans clés Mobile Citoyen & Agent (CoMaps)", S_CELL), Paragraph("Ravel, Nadia, William", S_CELL)],
        [Paragraph("<b>S5</b>", S_CELL_B), Paragraph("04 – 10 janv.<br/>2027", S_CELL), Paragraph("Sprint Code 3 : Parcours complets & APK", S_CELL), Paragraph("APK Android signés (kernelforge) générés et testés sur téléphone ; parcours B2B/B2C & USSD bout-en-bout", S_CELL), Paragraph("Ravel, William, Nadia, Oceanne", S_CELL)],
        [Paragraph("<b>S6</b>", S_CELL_B), Paragraph("11 – 17 janv.<br/>2027", S_CELL), Paragraph("Gel Code MVP, QA & Affiche Définitive", S_CELL), Paragraph("Jeu de données réalistes Yaoundé chargé, zéro bug critique, Affiche officielle HD + Deck PPTX v3 validé", S_CELL), Paragraph("Oceanne, Nadia, Ravel", S_CELL)],
        [Paragraph("<b>S7</b>", S_CELL_B), Paragraph("18 – 24 janv.<br/>2027", S_CELL), Paragraph("Tournage Rushs & Captures Démo Live", S_CELL), Paragraph("Script vidéo validé, rushs tournés (Cameroun + Vietnam Nam), captures écran HD 3D + Mobile + USSD", S_CELL), Paragraph("Oceanne, Nadia + Tous", S_CELL)],
        [Paragraph("<b>S8</b>", S_CELL_B), Paragraph("25 – 31 janv.<br/>2027", S_CELL), Paragraph("Montage Vidéo Pitch & Relecture Dossier", S_CELL), Paragraph("Vidéo finale MP4 1080p sous-titrée FR (1m45–2m00), audit chiffré MRV/Finances, marketing & storytelling", S_CELL), Paragraph("Oceanne, Nadia, Nam, Tous", S_CELL)],
        [Paragraph("<b>S9 (J-7)</b>", ParagraphStyle("s9", parent=S_CELL_B, textColor=C_RED_TXT)), Paragraph("<b>01 – 08 fév.<br/>2027</b>", S_CELL), Paragraph("<b>AUDIT FINAL & DÉPÔT COMPLET AGORIZE</b>", S_CELL), Paragraph("<b>100 % des fichiers (Deck PDF, Dossier, Affiche, Vidéo, Liens Démo, Questionnaire) chargés sur Agorize le 08/02</b>", S_CELL), Paragraph("<b>Ravel + Validation 5/5</b>", S_CELL)],
        [Paragraph("<b>S10</b>", S_CELL_B), Paragraph("09 – 15 fév.<br/>2027", S_CELL), Paragraph("Tampon Sécurité & Clôture Officielle", S_CELL), Paragraph("Marge de sécurité 7 jours : vérification liens live Vercel, répétition pitch jury, clôture 15/02 à 23h59", S_CELL), Paragraph("Tous (5/5)", S_CELL)],
    ]
    story.append(styled_table(weeks_data, [15 * mm, 23 * mm, 38 * mm, 72 * mm, 30 * mm]))
    story.append(PageBreak())

    # ================= PAGE 4 : FICHES INDIVIDUELLES (1/2) =================
    story.append(Paragraph("3. Fiches de Mission Détaillées par Membre (1/2)", S_H1))
    story.append(Paragraph(
        "Chaque membre sait exactement <b>quoi faire, quand le faire selon ses propres horaires, et comment passer le relais</b> sans attendre les autres.",
        S_BODY
    ))

    story.append(member_card(
        "1. NGHOMSI FEUKOUO RAVEL (« The codex »)",
        "Chef d'équipe & Lead Dev — Cameroun (UTC+1)",
        "Tous les jours à partir de 19h00 WAT",
        "Code (Lead Architecture) · Intégration · Déploiement · Marketing/Parcours · Soumission Agorize",
        [
            ("S1–S2 (09–20 déc.)", "Activer les scopes Appwrite & exécuter le provisionnement BDD/Storage ; valider l'architecture des 7 dépôts GitHub et piloter les points relais 19h (Nam) & 21h (William/Oceanne)."),
            ("S3–S5 (21 déc.–10 janv.)", "Développer le cœur applicatif : Carte 3D OSM/CoMaps, Back-Office HYSACAM, Apps Flutter Citoyen & Agent, workflows CI/CD APK signés (`kernelforge`) et déploiements Vercel."),
            ("S6–S8 (11–31 janv.)", "Geler la démo live (URLs Vercel + APK), enregistrer sa séquence vidéo pitch & démonstration technique, consolider le storytelling jury Eiffage avec l'équipe."),
            ("S9 (01–08 fév.)", "Audit final global et <b>chargement officiel de 100 % des livrables sur le portail Agorize (ID 68322) au plus tard le 8 février 2027</b>."),
        ],
        "À 19h00 : récupère les livrables de Nam (Vietnam) et les commits/maquettes journée de Nadia. À 21h00 : synchro live avec William & Oceanne."
    ))

    story.append(member_card(
        "2. NGÔ XUAN NAM",
        "Lead Documentation, Supply Chain, Reverse Logistics & MRV — Vietnam (UTC+7)",
        "Tous les jours 16h00 – 19h00 WAT (22h00 – 01h00 heure Vietnam)",
        "Documentation · Supply Chain / Reverse Logistics · Aspects Techniques & Chiffrés · Marketing/Parcours",
        [
            ("S1–S2 (09–20 déc.)", "Consolider la documentation Supply Chain, la cartographie des flux matières (ménagers + BTP Eiffage), le modèle CAPEX/OPEX (pilote Yaoundé 4,8 M FCFA) et la méthodologie MRV Carbone."),
            ("S3–S5 (21 déc.–10 janv.)", "Rédiger les annexes techniques & business analytics avec Meli William ; valider les formules de calcul CO₂ de la Function `mrv-calculator` et les KPIs du Back-Office."),
            ("S6–S7 (11–24 janv.)", "Vérifier la cohérence 100 % des chiffres dans le Deck PPTX v3, l'affiche et le questionnaire Agorize ; tourner son rush vidéo HD (20–30 s) depuis le Vietnam."),
            ("S8–S9 (25 janv.–08 fév.)", "Relecture analytique finale du dossier complet avant upload sur Agorize le 8 février ; contribution aux réponses marketing & impact."),
        ],
        "Pousse ses documents et révisions sur `eco-docs-references` avant 19h00 WAT → point relais 15 min avec Ravel à 19h00 → enrichissement nocturne par William dès 21h00."
    ))

    story.append(member_card(
        "3. MELI WILLIAM (ICT4D)",
        "Documentation Technique & Partition Code Backend / USSD — Cameroun (UTC+1)",
        "Tous les jours après 21h00 WAT ET de 03h00 à 05h00 WAT",
        "Documentation & Technique (avec Nam) · Code (partition Backend/BDD/USSD) · Marketing/Parcours",
        [
            ("S1–S2 (09–20 déc.)", "Co-rédiger le dossier d'architecture technique, le modèle opérateur (Hub Valorisation Camtel/HYSACAM), le schéma BDD Appwrite (8 collections) et la doc API."),
            ("S3–S5 (21 déc.–10 janv.)", "Développer & tester les 4 Appwrite Cloud Functions (`ussd-webhook`, `momo-payout`, `dispatch-osrm`, `mrv-calculator`), enrichir la passerelle USSD `*123#` (60 menus) et sécuriser les permissions BDD."),
            ("S6–S7 (11–24 janv.)", "Injecter le jeu de données réalistes Yaoundé/BTP sur Appwrite, garantir la stabilité des APIs pour les captures démo, tourner sa séquence vidéo technique."),
            ("S8–S9 (25 janv.–08 fév.)", "Finaliser les annexes techniques PDF, vérifier la conformité des dépôts GitHub & du dossier chargé sur Agorize au 8 février."),
        ],
        "21h00–23h30 : synchro directe avec Ravel & Oceanne. 03h00–05h00 : rédaction doc & code Backend en duo avec Oceanne ; push Git avant 05h00."
    ))
    story.append(PageBreak())

    # ================= PAGE 5 : FICHES INDIVIDUELLES (2/2) =================
    story.append(Paragraph("3. Fiches de Mission Détaillées par Membre (2/2)", S_H1))

    story.append(member_card(
        "4. JUDITH OCEANNE",
        "Design, Vidéo de Présentation, Affiche Projet & QA — Cameroun (UTC+1)",
        "Tous les jours après 21h00 WAT ET de 03h00 à 05h00 WAT",
        "Design · Vidéo Pitch/Démo · Affiche Officielle · QA Terrain · Marketing/Parcours",
        [
            ("S1–S2 (09–20 déc.)", "Co-concevoir la maquette de l'Affiche officielle du projet et la trame narrative (storyboard) de la vidéo de présentation avec Nadia ; préparer la grille de tests QA."),
            ("S3–S5 (21 déc.–10 janv.)", "Tester en continu les 5 plateformes (Web Marketplace, Back-Office 3D, USSD `*123#`, APK Citoyen & Agent), remonter les bugs UX/UI à Ravel/Nadia/William, préparer les scénarios de démo."),
            ("S6–S8 (11–31 janv.)", "Finaliser l'Affiche HD, diriger la collecte des rushs (Cameroun + Nam Vietnam), réaliser le montage vidéo 1080p sous-titré FR (1m45–2m00) avec l'habillage graphique de Nadia."),
            ("S9 (01–08 fév.)", "Exécuter la checklist QA finale de tous les livrables (orthographe, visuels, liens, vidéo) avant le dépôt définitif sur Agorize le 8 février."),
        ],
        "21h00–23h30 : revue live avec Ravel & William. 03h00–05h00 : production design/montage/QA avec William ; laisse les retours design à Nadia avant 09h00."
    ))

    story.append(member_card(
        "5. OUMOU TOURAB ALIYATOU RACHID (« Nadia~ »)",
        "Design UI/UX, Affiche/Vidéo & Partition Code Frontend — Cameroun (UTC+1)",
        "Lundi, Mardi, Jeudi : 09h00 – 12h00 WAT  |  Vendredi : 14h00 – 16h00 WAT",
        "Design, Affiche & Habillage Vidéo (avec Oceanne) · Code (partition Frontend) · Marketing/Parcours",
        [
            ("S1–S2 (09–20 déc.)", "Exécuter le plugin Figma (300 écrans) et polir les écrans phares ; créer la direction artistique de l'Affiche officielle du projet et les visuels clés du Deck PPTX v3."),
            ("S3–S5 (21 déc.–10 janv.)", "Intégrer l'UI/UX sur la partition Frontend : amélioration responsive de `eco-web-marketplace`, composants visuels du Back-Office et widgets Flutter (`#114B36` / `#E2B04A` / `#FAF9F5`)."),
            ("S6–S8 (11–31 janv.)", "Livrer l'Affiche projet HD (PDF/PNG), les titres animés / bandeaux / miniatures de la vidéo pitch pour Oceanne, et finaliser le polissage visuel du Deck PDF Eiffage."),
            ("S9 (01–08 fév.)", "Relecture graphique ultime de tous les PDF/visuels avant l'upload Agorize du 8 février."),
        ],
        "Travaille en créneau journée → pousse ses commits GitHub et exports Figma/Canva avant 12h00 (Lun/Mar/Jeu) et 16h00 (Ven) avec un résumé court sur WhatsApp pour Oceanne & Ravel le soir."
    ))

    story.append(Spacer(1, 6))
    story.append(Paragraph("4. Pôle Transversal : Marketing, Parcours Utilisateur & Stratégie Jury (Ouvert à Tous)", S_H2))
    mkt_data = [
        [Paragraph(h, S_TH) for h in ["Atelier collectif", "Échéance", "Contribution attendue des 5 membres"]],
        [Paragraph("<b>Storytelling & UVP Eiffage</b>", S_CELL), Paragraph("20 déc. 2026", S_CELL), Paragraph("Affiner l'accroche économique, la création d'emplois verts et le lien direct avec la Reverse Logistics BTP (Groupe Eiffage).", S_CELL)],
        [Paragraph("<b>Tests Parcours Utilisateurs</b>", S_CELL), Paragraph("17 janv. 2027", S_CELL), Paragraph("Chaque membre teste 1 parcours complet (Citoyen 4G, Citoyen USSD `*123#`, Agent HYSACAM + CoMaps, Acheteur BTP, Mairie 3D).", S_CELL)],
        [Paragraph("<b>Pitch & Réponses Agorize</b>", S_CELL), Paragraph("04 fév. 2027", S_CELL), Paragraph("Co-rédaction et vote sur les textes marketing du profil projet Agorize, slogan de l'affiche et voix-off de la vidéo.", S_CELL)],
    ]
    story.append(styled_table(mkt_data, [44 * mm, 26 * mm, 108 * mm], header_bg=C_GREEN_DARK))
    story.append(PageBreak())

    # ================= PAGE 6 : CHECKLIST DEPOT AGORIZE (8 FEVRIER 2027) =================
    story.append(Paragraph("5. Checklist de Dépôt Officiel sur Agorize (Au plus tard le 8 Février 2027)", S_H1))
    story.append(Paragraph(
        "Conformément à la règle d'équipe, <b>tous les documents ci-dessous doivent être finalisés, validés à 5/5 et chargés sur la plateforme du concours EcoSkills Challenge 2027 (ID 68322) au plus tard le lundi 8 février 2027 à 23h59</b>, laissant une semaine complète de marge jusqu'à la clôture du 15 février 2027.",
        S_BODY
    ))

    chk_data = [
        [Paragraph(h, S_TH) for h in ["#", "Livrable à charger sur Agorize", "Format / Spécification", "Responsables", "Date limite interne", "Statut"]],
        [Paragraph("<b>1</b>", S_CELL_B), Paragraph("<b>Présentation Officielle (Deck Eiffage v3)</b>", S_CELL), Paragraph("PDF haute qualité (14 slides, 0 texte coupé)", S_CELL), Paragraph("Nadia, Oceanne, Ravel, Nam", S_CELL), Paragraph("<b>05 fév. 2027</b>", S_CELL), Paragraph("☐ À charger", S_CELL)],
        [Paragraph("<b>2</b>", S_CELL_B), Paragraph("<b>Dossier Technique, Supply Chain & MRV</b>", S_CELL), Paragraph("PDF consolidé (Architecture Appwrite, Flux, CAPEX/OPEX)", S_CELL), Paragraph("Meli William & Ngô Xuan Nam", S_CELL), Paragraph("<b>05 fév. 2027</b>", S_CELL), Paragraph("☐ À charger", S_CELL)],
        [Paragraph("<b>3</b>", S_CELL_B), Paragraph("<b>Affiche Officielle du Projet</b>", S_CELL), Paragraph("PDF + PNG HD (A3/16:9, charte #114B36 / #E2B04A)", S_CELL), Paragraph("Judith Oceanne & Nadia", S_CELL), Paragraph("<b>05 fév. 2027</b>", S_CELL), Paragraph("☐ À charger", S_CELL)],
        [Paragraph("<b>4</b>", S_CELL_B), Paragraph("<b>Vidéo de Présentation & Démo Live</b>", S_CELL), Paragraph("MP4 1080p (1m45–2m00), sous-titres FR, rushs CM + VN", S_CELL), Paragraph("Judith Oceanne, Nadia + Tous", S_CELL), Paragraph("<b>06 fév. 2027</b>", S_CELL), Paragraph("☐ À charger", S_CELL)],
        [Paragraph("<b>5</b>", S_CELL_B), Paragraph("<b>Liens Démo Live (Vercel & APK Signés)</b>", S_CELL), Paragraph("Web Marketplace, Back-Office 3D, USSD *123#, APK", S_CELL), Paragraph("Ravel, William, Nadia", S_CELL), Paragraph("<b>06 fév. 2027</b>", S_CELL), Paragraph("☐ À vérifier", S_CELL)],
        [Paragraph("<b>6</b>", S_CELL_B), Paragraph("<b>Formulaire & Pitch Marketing Agorize</b>", S_CELL), Paragraph("Textes FR/EN relus, équipe complète, soumission validée", S_CELL), Paragraph("Ravel (Soumission) + Tous 5/5", S_CELL), Paragraph("<b>08 fév. 2027</b>", S_CELL), Paragraph("☐ J-7 IMPÉRATIF", ParagraphStyle("imp", parent=S_CELL_B, textColor=C_RED_TXT))],
    ]
    story.append(styled_table(chk_data, [9 * mm, 44 * mm, 46 * mm, 33 * mm, 24 * mm, 22 * mm]))
    story.append(Spacer(1, 10))

    story.append(Paragraph("6. Routine de Suivi & Outils Communs", S_H2))
    tools_data = [
        [Paragraph(h, S_TH) for h in ["Outil / Rituel", "Lien / Fréquence", "Règle d'usage pour toute l'équipe"]],
        [Paragraph("<b>Dépôt Documentation</b>", S_CELL_B), Paragraph("github.com/Masteroy12345/eco-docs-references", S_CELL), Paragraph("Source unique de vérité pour tous les cahiers des charges, PPTX, PDF, Affiche et Planning.", S_CELL)],
        [Paragraph("<b>Dépôts Code & Vercel</b>", S_CELL_B), Paragraph("6 dépôts applicatifs + 3 URLs Vercel live", S_CELL), Paragraph("Tout commit sur `main` déclenche le build GitHub Actions (artefacts 24h) et le déploiement continu Vercel.", S_CELL)],
        [Paragraph("<b>Backend Appwrite</b>", S_CELL_B), Paragraph("appwrite.kernelforge.codes (ID 6b0e8422001e741bee56)", S_CELL), Paragraph("Ne jamais committer la clé API dans Git ; utiliser `.env` en local et GitHub Secrets en CI.", S_CELL)],
        [Paragraph("<b>Stand-up Asynchrone</b>", S_CELL_B), Paragraph("Chaque fin de créneau sur WhatsApp (3 lignes)", S_CELL), Paragraph("1) Ce que j'ai terminé · 2) Ce que je pousse sur Git/Figma · 3) Mon prochain blocage éventuel.", S_CELL)],
        [Paragraph("<b>Point Hebdomadaire</b>", S_CELL_B), Paragraph("Dimanche 19h00 WAT (Ravel + Nam) & 21h00 (CM)", S_CELL), Paragraph("Revue de l'avancement vs planning Gantt (20 min max) et verrouillage des priorités de la semaine suivante.", S_CELL)],
    ]
    story.append(styled_table(tools_data, [34 * mm, 64 * mm, 80 * mm], header_bg=C_GREEN_DARK))
    story.append(Spacer(1, 10))

    # Callout final
    callout = Table(
        [[Paragraph(
            "<b>ENGAGEMENT COLLECTIF :</b> Démarrage dès aujourd'hui <b>9 décembre 2026</b>. Chaque membre travaille sur ses créneaux dédiés, pousse ses avancées à la fin de sa session, et vise un <b>dépôt 100 % complet sur le site du concours Agorize le lundi 8 février 2027</b> (7 jours d'avance sur la clôture officielle du 15 février 2027).",
            ParagraphStyle("co", parent=S_BODY, textColor=C_GREEN_DARK, alignment=TA_CENTER)
        )]],
        colWidths=[W - 32 * mm]
    )
    callout.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), C_GOLD_LIGHT),
        ("BOX", (0, 0), (-1, -1), 1.2, C_GOLD),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    story.append(callout)

    doc.build(story, onFirstPage=draw_cover_and_chrome, onLaterPages=draw_cover_and_chrome)
    os.makedirs(os.path.dirname(OUT_PDF_EXPORTS), exist_ok=True)
    import shutil
    shutil.copy2(OUT_PDF, OUT_PDF_EXPORTS)
    print(f"PDF generated successfully: {OUT_PDF} ({os.path.getsize(OUT_PDF)/1024:.1f} KB)")


if __name__ == "__main__":
    build_pdf()
