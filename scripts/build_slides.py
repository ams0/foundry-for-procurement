"""
Generate two PPTX slides for the Foundry-for-Procurement pro-code use cases.
Style: dark navy + cyan accent, matching the Microsoft enterprise deck format.

Run:
    python3 scripts/build_slides.py
Output:
    slides/foundry-procurement-use-cases.pptx
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pathlib import Path

# Brand palette (sampled from master deck)
NAVY = RGBColor(0x0A, 0x1F, 0x44)
NAVY_DEEP = RGBColor(0x05, 0x14, 0x2E)
CYAN = RGBColor(0x33, 0xCC, 0xFF)
TEAL = RGBColor(0x00, 0xB0, 0xA8)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0xCF, 0xD8, 0xDC)
MID_GRAY = RGBColor(0x8A, 0x9A, 0xA8)
ORANGE = RGBColor(0xF2, 0x8B, 0x3C)  # status badge
GREEN_BADGE = RGBColor(0x18, 0xB5, 0x7E)

# A4 landscape: 11.69" x 8.27" (matches master deck page size 841.89 x 595.276 pts)
SLIDE_W = Inches(11.69)
SLIDE_H = Inches(8.27)


def add_background(slide, color=NAVY_DEEP):
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_W, SLIDE_H)
    bg.fill.solid()
    bg.fill.fore_color.rgb = color
    bg.line.fill.background()
    bg.shadow.inherit = False
    return bg


def add_header_bar(slide):
    """Navy header band + cyan underline, matching master deck."""
    band = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(0.55), SLIDE_W, Inches(0.55))
    band.fill.solid()
    band.fill.fore_color.rgb = NAVY
    band.line.fill.background()
    rule = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(1.10), SLIDE_W, Emu(38100))
    rule.fill.solid()
    rule.fill.fore_color.rgb = CYAN
    rule.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(0.45), Inches(0.62), Inches(8.0), Inches(0.45))
    tf = tb.text_frame
    tf.margin_left = tf.margin_right = 0
    p = tf.paragraphs[0]
    p.text = "Foundry for Procurement  |  Pro-code use cases"
    r = p.runs[0]
    r.font.size = Pt(11)
    r.font.color.rgb = WHITE
    r.font.name = "Segoe UI"


def add_footer(slide):
    tb = slide.shapes.add_textbox(Inches(9.6), Inches(7.92), Inches(2.0), Inches(0.3))
    tf = tb.text_frame
    tf.margin_left = tf.margin_right = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.RIGHT
    p.text = "github.com/ams0/foundry-for-procurement"
    r = p.runs[0]
    r.font.size = Pt(9)
    r.font.color.rgb = MID_GRAY
    r.font.name = "Segoe UI"


def add_status_badge(slide, label, color):
    badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.3), Inches(1.45), Inches(1.95), Inches(0.38))
    badge.adjustments[0] = 0.5
    badge.fill.solid()
    badge.fill.fore_color.rgb = color
    badge.line.fill.background()
    tf = badge.text_frame
    tf.margin_left = Inches(0.1)
    tf.margin_right = Inches(0.1)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.text = label
    r = p.runs[0]
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.color.rgb = WHITE
    r.font.name = "Segoe UI"


def add_use_case_icon(slide, glyph):
    circle = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.45), Inches(1.35), Inches(0.7), Inches(0.7))
    circle.fill.solid()
    circle.fill.fore_color.rgb = TEAL
    circle.line.fill.background()
    tf = circle.text_frame
    tf.margin_left = tf.margin_right = Inches(0)
    tf.margin_top = tf.margin_bottom = Inches(0)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.text = glyph
    r = p.runs[0]
    r.font.size = Pt(28)
    r.font.bold = True
    r.font.color.rgb = WHITE


def add_title(slide, text):
    # Width stops before the right column (col_x = 5.4") to avoid overlap.
    tb = slide.shapes.add_textbox(Inches(0.45), Inches(2.15), Inches(4.85), Inches(1.4))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = 0
    p = tf.paragraphs[0]
    p.text = text
    r = p.runs[0]
    r.font.size = Pt(24)
    r.font.bold = True
    r.font.color.rgb = WHITE
    r.font.name = "Segoe UI"


def add_about_box(slide, text):
    """Gradient teal-to-cyan rounded box, matching deck."""
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.45), Inches(6.7), Inches(4.6), Inches(1.05))
    box.adjustments[0] = 0.12
    box.fill.solid()
    box.fill.fore_color.rgb = TEAL
    box.line.fill.background()
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.18)
    tf.margin_right = Inches(0.18)
    tf.margin_top = Inches(0.10)
    p = tf.paragraphs[0]
    p.text = text
    r = p.runs[0]
    r.font.size = Pt(10)
    r.font.bold = True
    r.font.color.rgb = WHITE
    r.font.name = "Segoe UI"


def add_visual_placeholder(slide, label):
    """Placeholder for architecture image."""
    box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.45), Inches(3.6), Inches(4.6), Inches(3.0))
    box.fill.solid()
    box.fill.fore_color.rgb = NAVY
    box.line.color.rgb = CYAN
    box.line.width = Pt(0.75)
    tf = box.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_right = Inches(0.2)
    tf.margin_top = Inches(0.2)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.text = label
    r = p.runs[0]
    r.font.size = Pt(11)
    r.font.italic = True
    r.font.color.rgb = LIGHT_GRAY
    r.font.name = "Segoe UI"


def add_section(slide, x, y, w, h, heading, bullets, heading_color=CYAN):
    """Right-side Challenge / Solution / Benefits block with thin divider line."""
    # Thin divider line on top
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, Emu(9525))
    line.fill.solid()
    line.fill.fore_color.rgb = MID_GRAY
    line.line.fill.background()

    # Heading
    head = slide.shapes.add_textbox(x, y + Inches(0.08), w, Inches(0.35))
    htf = head.text_frame
    htf.margin_left = htf.margin_right = 0
    hp = htf.paragraphs[0]
    hp.text = heading
    hr = hp.runs[0]
    hr.font.size = Pt(15)
    hr.font.bold = True
    hr.font.color.rgb = heading_color
    hr.font.name = "Segoe UI"

    # Bullets
    body = slide.shapes.add_textbox(x, y + Inches(0.45), w, h - Inches(0.45))
    btf = body.text_frame
    btf.word_wrap = True
    btf.margin_left = btf.margin_right = 0
    for i, line_text in enumerate(bullets):
        p = btf.paragraphs[0] if i == 0 else btf.add_paragraph()
        p.text = f"•  {line_text}"
        for r in p.runs:
            r.font.size = Pt(11)
            r.font.color.rgb = WHITE
            r.font.name = "Segoe UI"
        p.space_after = Pt(4)


def build_use_case_slide(prs, *, badge_label, badge_color, title, glyph,
                         visual_label, about_text,
                         challenge, solution, benefits):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
    add_background(slide)
    add_header_bar(slide)
    add_status_badge(slide, badge_label, badge_color)
    add_use_case_icon(slide, glyph)
    add_title(slide, title)
    add_visual_placeholder(slide, visual_label)
    add_about_box(slide, about_text)

    # Right column: Challenge / Solution / Benefits — pushed slightly down to clear title
    col_x = Inches(5.6)
    col_w = Inches(5.65)
    add_section(slide, col_x, Inches(2.30), col_w, Inches(1.55), "Challenge", challenge)
    add_section(slide, col_x, Inches(3.95), col_w, Inches(1.85), "Solution", solution)
    add_section(slide, col_x, Inches(5.95), col_w, Inches(1.85), "Benefits", benefits)

    add_footer(slide)
    return slide


def main():
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    # ---------- Slide 1: Contract Compliance & Leakage Detection ----------
    build_use_case_slide(
        prs,
        badge_label="Foundry  |  Pro-code",
        badge_color=TEAL,
        title="Contract Compliance & Leakage Detection",
        glyph="⚖",  # scales
        visual_label="[ Multi-agent architecture\n  Foundry Agent Service + Document Intelligence\n  + SAP/Ariba MCP connectors ]",
        about_text=(
            "Enterprise context: thousands of supplier contracts across regions "
            "and business units. Spend often happens off-contract, at "
            "non-contracted prices, or under non-standard terms — leakage is "
            "invisible until audit."
        ),
        challenge=[
            "Spend leaks off-contract or at the wrong price/terms",
            "Price variance vs. contracted ladders goes undetected",
            "Non-standard terms hide inside free-text POs and invoices",
            "Manual spot-checks miss 98%+ of contract value flows",
        ],
        solution=[
            "Pro-code multi-agent system on Azure AI Foundry Agent Service",
            "Contract Extractor agent: SKUs, pricing ladders, incoterms (Doc Intelligence)",
            "Match agent: PO/invoice ↔ contract via embeddings + business rules",
            "Leakage Detector agent + Recommendation agent (“switch to contract X”)",
            "Grounded on Ariba Contracts, S/4 PIRs, POs, invoices via MCP",
        ],
        benefits=[
            ">40% audit cost reduction (industry benchmark)",
            "Automated audit on 100% of contracts vs. manual sampling",
            "Leakage identification of 1–1.5% of total spend audited",
            "Higher on-contract %, recovered € leakage, improved compliance",
        ],
    )

    # ---------- Slide 2: Automated Order Confirmation Processing ----------
    build_use_case_slide(
        prs,
        badge_label="Foundry  |  Pro-code",
        badge_color=TEAL,
        title="Automated Order Confirmation Processing",
        glyph="✉",  # envelope
        visual_label="[ IDP + matching ML + GenAI exception summarizer\n  Foundry Agents orchestrated over S/4 + Ariba\n  + supplier email/EDI inbound ]",
        about_text=(
            "Enterprise context: high volume of supplier Order Confirmations "
            "arrive as PDF, EDI and email. Mismatches in price, quantity and "
            "delivery date are caught too late — or not at all."
        ),
        challenge=[
            "Manual reading & reconciliation of OCs against POs at scale",
            "Mismatches in price, quantity, delivery date go undetected",
            "Late detection = missed window to act before delivery",
            "Inconsistent formats per supplier/category (PDF, EDI, email)",
        ],
        solution=[
            "Pro-code agent system on Azure AI Foundry Agent Service",
            "Extraction agent: Document Intelligence fine-tuned per OC format",
            "Matching agent: rule-based tolerance + ML on historical decisions",
            "Exception agent: GenAI summary with mismatch detail & next action",
            "Auto-accept within tolerance; route exceptions via MCP to S/4 + buyer",
        ],
        benefits=[
            "Manual OC processing hours eliminated end-to-end",
            "Earlier visibility of late delivery and price drift",
            "% auto-accepted within tolerance climbs steadily over time",
            "Higher OTIF, fewer goods-receipt surprises, cleaner AP downstream",
        ],
    )

    out_dir = Path(__file__).resolve().parent.parent / "slides"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "foundry-procurement-use-cases.pptx"
    prs.save(out_path)
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
