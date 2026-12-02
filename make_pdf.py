import re
import html
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable
)

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

pdfmetrics.registerFont(TTFont("DejaVu", FONT))
pdfmetrics.registerFont(TTFont("DejaVu-Bold", BOLD))

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="DocTitle", fontName="DejaVu-Bold", fontSize=19,
    leading=24, alignment=TA_CENTER, spaceAfter=18
))
styles.add(ParagraphStyle(
    name="H1x", fontName="DejaVu-Bold", fontSize=15,
    leading=19, spaceBefore=13, spaceAfter=8
))
styles.add(ParagraphStyle(
    name="H2x", fontName="DejaVu-Bold", fontSize=12,
    leading=16, spaceBefore=10, spaceAfter=6
))
styles.add(ParagraphStyle(
    name="H3x", fontName="DejaVu-Bold", fontSize=10,
    leading=13, spaceBefore=8, spaceAfter=5
))
styles.add(ParagraphStyle(
    name="Bodyx", fontName="DejaVu", fontSize=8.5,
    leading=12.5, spaceAfter=7
))
styles.add(ParagraphStyle(
    name="Smallx", fontName="DejaVu", fontSize=7,
    leading=9
))
styles.add(ParagraphStyle(
    name="Cellx", fontName="DejaVu", fontSize=6.5,
    leading=8
))
styles.add(ParagraphStyle(
    name="CellHeadx", fontName="DejaVu-Bold", fontSize=6.5,
    leading=8
))

def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r'<font name="DejaVu-Bold">\1</font>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", text)
    return text

def split_table(line):
    return [x.strip() for x in line.strip().strip("|").split("|")]

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("DejaVu", 7)
    canvas.setFillColor(colors.grey)
    canvas.drawString(18 * mm, 10 * mm, "CS3006 Programming Assignment 5")
    canvas.drawRightString(279 * mm, 10 * mm, f"Page {doc.page}")
    canvas.restoreState()

with open("writeup.md", encoding="utf-8") as f:
    lines = f.read().splitlines()

story = []
i = 0
first_title = True

while i < len(lines):
    line = lines[i].strip()

    if not line:
        i += 1
        continue

    if line == "---":
        story.append(Spacer(1, 5))
        story.append(HRFlowable(width="100%", thickness=0.6, color=colors.grey))
        story.append(Spacer(1, 8))
        i += 1
        continue

    if line.startswith("|"):
        rows = []
        while i < len(lines) and lines[i].strip().startswith("|"):
            cells = split_table(lines[i])
            if not all(re.fullmatch(r":?-{3,}:?", c.replace(" ", "")) for c in cells):
                rows.append(cells)
            i += 1

        if rows:
            ncols = max(len(r) for r in rows)
            data = []
            for r_index, row in enumerate(rows):
                row += [""] * (ncols - len(row))
                style = "CellHeadx" if r_index == 0 else "Cellx"
                data.append([Paragraph(inline(c), styles[style]) for c in row])

            available = landscape(A4)[0] - 36 * mm
            widths = [available / ncols] * ncols
            table = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
            table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E8EDF3")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
                ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#AAB2BD")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 4),
                ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]))
            story.append(table)
            story.append(Spacer(1, 9))
        continue

    if line.startswith("#"):
        level = len(line) - len(line.lstrip("#"))
        heading = line.lstrip("#").strip()
        if level == 1:
            if first_title:
                story.append(Paragraph(inline(heading), styles["DocTitle"]))
                first_title = False
            else:
                story.append(Paragraph(inline(heading), styles["H1x"]))
        elif level == 2:
            story.append(Paragraph(inline(heading), styles["H2x"]))
        else:
            story.append(Paragraph(inline(heading), styles["H3x"]))
        i += 1
        continue

    if line.startswith(r"\[") or line.startswith(r"\]"):
        formula = line.replace(r"\[", "").replace(r"\]", "")
        formula = formula.replace(r"\frac{T(1)}{T(t)}", "T(1) / T(t)")
        story.append(Paragraph(inline(formula), styles["Bodyx"]))
        i += 1
        continue

    if line.startswith("- ") or line.startswith("* "):
        story.append(Paragraph("• " + inline(line[2:]), styles["Bodyx"]))
        i += 1
        continue

    if re.match(r"^\d+\.\s", line):
        story.append(Paragraph(inline(line), styles["Bodyx"]))
        i += 1
        continue

    paragraph = [line]
    i += 1
    while i < len(lines):
        nxt = lines[i].strip()
        if not nxt or nxt.startswith(("#", "|", "---", "- ", "* ")):
            break
        paragraph.append(nxt)
        i += 1

    story.append(Paragraph(inline(" ".join(paragraph)), styles["Bodyx"]))

doc = SimpleDocTemplate(
    "CS3006_PA5_Writeup.pdf",
    pagesize=landscape(A4),
    rightMargin=18 * mm,
    leftMargin=18 * mm,
    topMargin=16 * mm,
    bottomMargin=18 * mm,
    title="CS3006 Programming Assignment 5 — Writeup",
    author="Esar Fatima"
)
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("Created CS3006_PA5_Writeup.pdf")
