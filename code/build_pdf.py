"""Build the manuscript PDF from the Markdown source.

Dependencies: reportlab, pillow.
Run from repository root: python3 code/build_pdf.py
"""
from pathlib import Path
import re, html, sys
from PIL import Image as PILImage
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Image,
                                Table, TableStyle, PageBreak, KeepTogether)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = Path(__file__).resolve().parents[1]
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "manuscript/lombardo_janus_complex_phase_v0.3.md"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "manuscript/lombardo_janus_complex_phase_v0.3.pdf"
if not SRC.is_absolute():
    SRC = ROOT / SRC
if not OUT.is_absolute():
    OUT = ROOT / OUT

pdfmetrics.registerFont(TTFont("Serif", "/usr/share/fonts/dejavu-serif-fonts/DejaVuSerif.ttf"))
pdfmetrics.registerFont(TTFont("Serif-Bold", "/usr/share/fonts/dejavu-serif-fonts/DejaVuSerif-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Serif-Italic", "/usr/share/fonts/dejavu-serif-fonts/DejaVuSerif-Italic.ttf"))
pdfmetrics.registerFont(TTFont("Sans", "/usr/share/fonts/dejavu-sans-fonts/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("Sans-Bold", "/usr/share/fonts/dejavu-sans-fonts/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFontFamily("Serif", normal="Serif", bold="Serif-Bold", italic="Serif-Italic")

styles = {
    "title": ParagraphStyle("title", fontName="Serif-Bold", fontSize=19, leading=24,
                            alignment=TA_CENTER, spaceAfter=6),
    "subtitle": ParagraphStyle("subtitle", fontName="Serif-Italic", fontSize=12.5, leading=17,
                               alignment=TA_CENTER, spaceAfter=10),
    "h2": ParagraphStyle("h2", fontName="Sans-Bold", fontSize=13, leading=16,
                         spaceBefore=14, spaceAfter=6, textColor=colors.HexColor("#17365d")),
    "h3": ParagraphStyle("h3", fontName="Sans-Bold", fontSize=11, leading=14,
                         spaceBefore=10, spaceAfter=4, textColor=colors.HexColor("#17365d")),
    "body": ParagraphStyle("body", fontName="Serif", fontSize=10, leading=14.5,
                           alignment=TA_JUSTIFY, spaceAfter=6),
    "eq": ParagraphStyle("eq", fontName="Serif", fontSize=10.5, leading=15,
                         alignment=TA_CENTER, spaceBefore=4, spaceAfter=8),
    "caption": ParagraphStyle("caption", fontName="Serif-Italic", fontSize=9, leading=12.5,
                              alignment=TA_JUSTIFY, spaceBefore=3, spaceAfter=10),
    "cell": ParagraphStyle("cell", fontName="Sans", fontSize=7.4, leading=9.5),
    "cellhead": ParagraphStyle("cellhead", fontName="Sans-Bold", fontSize=7.4, leading=9.5,
                               textColor=colors.white),
}

REPLACEMENTS = [
    (r"\theta", "θ"), (r"\rho", "ρ"), (r"\pi", "π"), (r"\Delta", "Δ"),
    (r"\chi", "χ"), (r"\Upsilon", "Υ"), (r"\Phi", "Φ"), (r"\nabla", "∇"),
    (r"\propto", "∝"), (r"\simeq", "≃"), (r"\approx", "≈"), (r"\pm", "±"),
    (r"\times", "×"), (r"\infty", "∞"), (r"\arctan", "arctan"),
    (r"\sin", "sin"), (r"\cos", "cos"), (r"\ln", "ln"), (r"\log", "log"),
    (r"\sqrt", "√"), (r"\int", "∫"), (r"\partial", "∂"),
    (r"\mathcal{L}", "L"), (r"\Lambda", "Λ"), (r"\odot", "☉"),
    (r"\qquad", "    "), (r"\quad", "  "), (r"\,", " "),
    (r"\mathrm{pc}", "pc"), (r"\mathrm{ret}", "ret"), (r"\mathrm{adv}", "adv"),
    (r"\mathrm{tot}", "tot"), (r"\mathrm{halo}", "halo"),
    (r"\mathrm{disk}", "disk"), (r"\mathrm{bul}", "bul"),
    (r"\mathrm{gas}", "gas"), (r"\mathrm{mod}", "mod"),
    (r"\mathrm{flat}", "flat"), (r"\mathrm{coupling}", "coupling"),
    (r"\mathrm{HI}", "HI"),
]

def clean(text):
    text = text.strip()
    text = text.replace(r"\odot", "sun").replace(r"\delta", "δ")
    text = re.sub(r"\\mathrm\{([^{}]+)\}", r"\1", text)
    text = re.sub(r"\\tag\{([^{}]+)\}", r"    (\1)", text)
    for a, b in REPLACEMENTS:
        text = text.replace(a, b)
    for _ in range(3):
        text = re.sub(r"\\frac\{([^{}]+)\}\{([^{}]+)\}", r"(\1)/(\2)", text)
        text = re.sub(r"\\tfrac\{([^{}]+)\}\{([^{}]+)\}", r"(\1)/(\2)", text)
    text = re.sub(r"\\left|\\right", "", text)
    text = re.sub(r"_\{([^{}]+)\}", r"_\1", text)
    text = re.sub(r"\^\{([^{}]+)\}", r"^\1", text)
    text = text.replace("$", "").replace("{", "").replace("}", "")
    text = text.replace("\\", "")
    text = html.escape(text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", text)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    return text

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Sans", 7.5)
    canvas.setFillColor(colors.HexColor("#666666"))
    canvas.drawString(20 * mm, 12 * mm, "Lombardo, Janus Complex Phase, v0.3, " + SRC.stem.rsplit("_",1)[-1].upper() if SRC.stem[-3:-2]=="_" else "Lombardo, Janus Complex Phase, v0.3")
    canvas.drawRightString(190 * mm, 12 * mm, str(doc.page))
    canvas.restoreState()

lines = SRC.read_text().splitlines()
story = []
i = 0
title_done = False
subtitle_done = False
while i < len(lines):
    line = lines[i].rstrip()
    if not line.strip():
        i += 1
        continue
    if line.startswith("!["):
        m = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", line)
        path = ROOT / "manuscript" / m.group(2)
        with PILImage.open(path) as im:
            w, h = im.size
        width = 170 * mm
        height = width * h / w
        if height > 215 * mm:
            height = 215 * mm
            width = height * w / h
        story.append(Image(str(path), width=width, height=height))
        i += 1
        continue
    if line.startswith("|"):
        rows = []
        while i < len(lines) and lines[i].startswith("|"):
            cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
                rows.append(cells)
            i += 1
        data = []
        for ri, row in enumerate(rows):
            style = styles["cellhead"] if ri == 0 else styles["cell"]
            data.append([Paragraph(clean(c), style) for c in row])
        ncol = len(rows[0])
        table = Table(data, colWidths=[170 * mm / ncol] * ncol, repeatRows=1)
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365d")),
            ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#bbbbbb")),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 3),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ]))
        story.append(table)
        story.append(Spacer(1, 4 * mm))
        continue
    if line.startswith("$$"):
        story.append(Paragraph(clean(line.strip("$")), styles["eq"]))
        i += 1
        continue
    if line.startswith("# "):
        story.append(Paragraph(clean(line[2:]), styles["title"]))
        title_done = True
        i += 1
        continue
    if line.startswith("## "):
        text = line[3:]
        if not subtitle_done:
            story.append(Paragraph(clean(text), styles["subtitle"]))
            subtitle_done = True
        else:
            story.append(Paragraph(clean(text), styles["h2"]))
        i += 1
        continue
    if line.startswith("### "):
        story.append(Paragraph(clean(line[4:]), styles["h3"]))
        i += 1
        continue
    # paragraph: gather until blank line or block start
    parts = [line]
    i += 1
    while i < len(lines) and lines[i].strip() and not lines[i].startswith(("#", "|", "![", "$$")):
        parts.append(lines[i].strip())
        i += 1
    text = " ".join(parts)
    style = styles["caption"] if text.startswith("**Figure") else styles["body"]
    if text == "**Gregory Lombardo**" or text.startswith(("Independent researcher", "Chercheur indépendant", "Ricercatore indipendente", "Investigador independiente", "Version 0.3", "Versione 0.3", "Versión 0.3")):
        centered = ParagraphStyle("centered", parent=styles["body"], alignment=TA_CENTER)
        story.append(Paragraph(clean(text), centered))
    else:
        story.append(Paragraph(clean(text), style))

doc = SimpleDocTemplate(str(OUT), pagesize=A4,
                        leftMargin=20 * mm, rightMargin=20 * mm,
                        topMargin=18 * mm, bottomMargin=18 * mm,
                        title=lines[0].lstrip("# ").strip(),
                        author="Gregory Lombardo")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("PDF written:", OUT)
