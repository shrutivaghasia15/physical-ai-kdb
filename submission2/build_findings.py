from pathlib import Path
from xml.sax.saxutils import escape
import re

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Table, TableStyle,
    Spacer, PageBreak, KeepTogether
)
from pypdf import PdfReader

root = Path("submission2")
source = root / "findings.md"
output = root / "findings.pdf"
temporary = root / "findings.preview.pdf"

font_dir = Path("/System/Library/Fonts/Supplemental")
pdfmetrics.registerFont(TTFont("ReportArial", str(font_dir / "Arial.ttf")))
pdfmetrics.registerFont(TTFont("ReportArialBold", str(font_dir / "Arial Bold.ttf")))
pdfmetrics.registerFontFamily(
    "ReportArial", normal="ReportArial", bold="ReportArialBold"
)

def formatted(text):
    text = escape(text.strip())
    text = re.sub(r"`([^`]+)`", r'<font color="#344054">\1</font>', text)
    text = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"\*(.*?)\*", r"<i>\1</i>", text)
    return text

styles = {
    "title": ParagraphStyle(
        "ReportTitle", fontName="ReportArialBold",
        fontSize=14, leading=17, spaceAfter=8,
        textColor=colors.HexColor("#182230")
    ),
    "heading": ParagraphStyle(
        "ReportHeading", fontName="ReportArialBold",
        fontSize=10, leading=13, spaceBefore=9, spaceAfter=5
    ),
    "body": ParagraphStyle(
        "ReportBody", fontName="ReportArial",
        fontSize=8.5, leading=12, spaceAfter=6
    ),
    "table": ParagraphStyle(
        "ReportTable", fontName="ReportArial",
        fontSize=7, leading=9
    ),
}

def footer(canvas, doc):
    canvas.setFont("ReportArial", 8)
    canvas.setFillColor(colors.HexColor("#667085"))
    canvas.drawString(38, 27, "Shruti Vaghasia | NetID: sv3454")
    canvas.drawRightString(574, 27, f"Page {doc.page}")

lines = source.read_text().splitlines()
story = []
table_rows = []
in_table = False

def flush_table():
    global table_rows, in_table
    if not table_rows:
        return
    table = Table(table_rows, colWidths=[67, 235, 234], repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#F2F4F7")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBELOW", (0, 0), (-1, 0), 0.6, colors.HexColor("#98A2B3")),
        ("LINEBELOW", (0, 1), (-1, -1), 0.25, colors.HexColor("#EAECF0")),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(table)
    table_rows = []
    in_table = False

for line in lines:
    stripped = line.strip()

    if stripped.startswith("|"):
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        if all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
            continue
        table_rows.append([
            Paragraph(formatted(cell), styles["table"]) for cell in cells
        ])
        in_table = True
        continue

    if in_table:
        flush_table()

    if not stripped:
        continue
    if stripped.startswith("# "):
        story.append(Paragraph(formatted(stripped[2:]), styles["title"]))
    elif stripped.startswith("## "):
        if stripped.startswith("## 2."):
            story.append(PageBreak())
        story.append(Paragraph(formatted(stripped[3:]), styles["heading"]))
    else:
        story.append(Paragraph(formatted(stripped), styles["body"]))

flush_table()

doc = SimpleDocTemplate(
    str(temporary), pagesize=letter,
    leftMargin=38, rightMargin=38,
    topMargin=35, bottomMargin=43
)
doc.build(story, onFirstPage=footer, onLaterPages=footer)

pages = len(PdfReader(str(temporary)).pages)
print("Generated preview pages:", pages)

if pages != 2:
    print("Existing findings.pdf preserved; preview needs layout adjustment.")
else:
    temporary.replace(output)
    print("Updated:", output)
    print("Verified: exactly 2 pages")
