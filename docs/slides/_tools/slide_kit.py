#!/usr/bin/env python3
"""Reusable Microsoft Fluent-inspired slide kit & layout validator for AB-730 decks.

Shared across Stage 5 Batch A (Day 1) and Batch B (Day 2 + Sprint) to guarantee
visual consistency, clean CJK typography, native editable vector diagrams,
complete speaker notes, and zero text-overflow / out-of-bounds defects.
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass
from typing import Iterable, Sequence

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Inches, Pt

# ---------------------------------------------------------------------------
# Design Tokens (16:9 Widescreen Classroom Clarity Theme)
# ---------------------------------------------------------------------------
SLIDE_W = 13.333
SLIDE_H = 7.500

FONT_MAIN = "Microsoft JhengHei UI"
FONT_LATIN = "Segoe UI"


class C:
    """Color palette."""

    BG_LIGHT = RGBColor(0xF5, 0xF7, 0xFC)
    BG_DARK = RGBColor(0x0B, 0x1B, 0x36)
    BG_DARK_ALT = RGBColor(0x13, 0x29, 0x4B)
    WHITE = RGBColor(0xFF, 0xFF, 0xFF)
    BORDER = RGBColor(0xD6, 0xE0, 0xF0)
    BORDER_DARK = RGBColor(0x2B, 0x45, 0x70)

    PRIMARY = RGBColor(0x0F, 0x6C, 0xBD)
    PRIMARY_LIGHT = RGBColor(0xE8, 0xF3, 0xFC)
    PURPLE = RGBColor(0x5B, 0x3F, 0xD9)
    PURPLE_LIGHT = RGBColor(0xF0, 0xEC, 0xFE)
    TEAL = RGBColor(0x0E, 0x7C, 0x7B)
    TEAL_LIGHT = RGBColor(0xE6, 0xF5, 0xF5)
    NAVY_TEXT = RGBColor(0x14, 0x21, 0x3D)
    MUTED = RGBColor(0x4A, 0x58, 0x72)
    LIGHT_TEXT = RGBColor(0xD9, 0xE4, 0xF5)

    GREEN = RGBColor(0x10, 0x7C, 0x10)
    GREEN_BG = RGBColor(0xE6, 0xF4, 0xEA)
    AMBER = RGBColor(0xB2, 0x5E, 0x00)
    AMBER_BG = RGBColor(0xFF, 0xF4, 0xE0)
    RED = RGBColor(0xC4, 0x2B, 0x1C)
    RED_BG = RGBColor(0xFD, 0xEC, 0xEC)
    SLATE_BG = RGBColor(0xEC, 0xF0, 0xF7)


# ---------------------------------------------------------------------------
# Low-level XML & Text Helpers
# ---------------------------------------------------------------------------
def new_presentation() -> Presentation:
    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W)
    prs.slide_height = Inches(SLIDE_H)
    return prs


def blank_slide(prs: Presentation, bg_color: RGBColor = C.BG_LIGHT):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = bg_color
    return slide


def _set_ea_font(run, font_name: str = FONT_MAIN):
    run.font.name = font_name
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:ea", "a:cs"):
        existing = rPr.find(qn(tag))
        if existing is not None:
            rPr.remove(existing)
        el = OxmlElement(tag)
        el.set("typeface", font_name)
        rPr.append(el)


def _set_cell_margins(cell, left=0.10, right=0.10, top=0.06, bottom=0.06):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.set("marL", str(int(Inches(left))))
    tcPr.set("marR", str(int(Inches(right))))
    tcPr.set("marT", str(int(Inches(top))))
    tcPr.set("marB", str(int(Inches(bottom))))


def _set_cell_borders(cell, color_hex: str = "D6E0F0", width_pt: float = 0.75):
    tcPr = cell._tc.get_or_add_tcPr()
    w = str(int(width_pt * 12700))
    for edge in ("lnL", "lnR", "lnT", "lnB"):
        existing = tcPr.find(qn(f"a:{edge}"))
        if existing is not None:
            tcPr.remove(existing)
        ln = OxmlElement(f"a:{edge}")
        ln.set("w", w)
        ln.set("cap", "flat")
        ln.set("cmpd", "sng")
        ln.set("algn", "ctr")
        solidFill = OxmlElement("a:solidFill")
        srgbClr = OxmlElement("a:srgbClr")
        srgbClr.set("val", color_hex)
        solidFill.append(srgbClr)
        ln.append(solidFill)
        tcPr.append(ln)


def set_notes(slide, notes_text: str):
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    tf.clear()
    lines = notes_text.strip().splitlines()
    for idx, line in enumerate(lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.text = line


def add_rect(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    fill: RGBColor | None = C.WHITE,
    border: RGBColor | None = C.BORDER,
    border_pt: float = 1.0,
    rounded: bool = True,
    radius: float = 0.06,
):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if rounded:
        try:
            shp.adjustments[0] = radius
        except Exception:
            pass
    if fill is not None:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
    else:
        shp.fill.background()
    if border is not None:
        shp.line.color.rgb = border
        shp.line.width = Pt(border_pt)
    else:
        shp.line.fill.background()
    shp.shadow.inherit = False
    return shp


def add_oval(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    fill: RGBColor,
    border: RGBColor | None = None,
    border_pt: float = 1.0,
):
    shp = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    if border is not None:
        shp.line.color.rgb = border
        shp.line.width = Pt(border_pt)
    else:
        shp.line.fill.background()
    shp.shadow.inherit = False
    return shp


def add_arrow(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    fill: RGBColor = C.PRIMARY,
    direction: str = "right",
):
    mapping = {
        "right": MSO_SHAPE.RIGHT_ARROW,
        "down": MSO_SHAPE.DOWN_ARROW,
        "left": MSO_SHAPE.LEFT_ARROW,
        "chevron": MSO_SHAPE.CHEVRON,
    }
    shp = slide.shapes.add_shape(
        mapping.get(direction, MSO_SHAPE.RIGHT_ARROW),
        Inches(x),
        Inches(y),
        Inches(w),
        Inches(h),
    )
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    shp.line.fill.background()
    shp.shadow.inherit = False
    return shp


def add_textbox(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    text: str = "",
    size: float = 14,
    color: RGBColor = C.NAVY_TEXT,
    bold: bool = False,
    align=PP_ALIGN.LEFT,
    valign=MSO_ANCHOR.TOP,
    line_spacing: float = 1.18,
    margin_lr: float = 0.04,
    margin_tb: float = 0.02,
):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(margin_lr)
    tf.margin_right = Inches(margin_lr)
    tf.margin_top = Inches(margin_tb)
    tf.margin_bottom = Inches(margin_tb)
    if text:
        lines = text.split("\n")
        for i, line in enumerate(lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = align
            p.line_spacing = line_spacing
            run = p.add_run()
            run.text = line
            run.font.size = Pt(size)
            run.font.bold = bold
            run.font.color.rgb = color
            _set_ea_font(run)
    return tb


def add_bullets(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    items: Sequence[str | tuple[str, str]],
    size: float = 13.5,
    color: RGBColor = C.NAVY_TEXT,
    lead_color: RGBColor = C.PRIMARY,
    bullet_char: str = "• ",
    space_after: float = 6,
    line_spacing: float = 1.18,
):
    """Add formatted bullets. Each item may be a plain str or (bold_lead, body)."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)

    for idx, item in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = line_spacing
        if isinstance(item, tuple):
            lead, body = item
            r0 = p.add_run()
            r0.text = bullet_char + lead
            r0.font.size = Pt(size)
            r0.font.bold = True
            r0.font.color.rgb = lead_color
            _set_ea_font(r0)
            if body:
                r1 = p.add_run()
                r1.text = body
                r1.font.size = Pt(size)
                r1.font.bold = False
                r1.font.color.rgb = color
                _set_ea_font(r1)
        else:
            r0 = p.add_run()
            r0.text = bullet_char + item
            r0.font.size = Pt(size)
            r0.font.bold = False
            r0.font.color.rgb = color
            _set_ea_font(r0)
    return tb


def add_pill(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    text: str,
    fill: RGBColor = C.PRIMARY_LIGHT,
    text_color: RGBColor = C.PRIMARY,
    size: float = 11,
    bold: bool = True,
    border: RGBColor | None = None,
):
    shp = add_rect(slide, x, y, w, h, fill=fill, border=border, rounded=True, radius=0.45)
    tf = shp.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.08)
    tf.margin_right = Inches(0.08)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = text_color
    _set_ea_font(r)
    return shp


# ---------------------------------------------------------------------------
# Standard Slide Scaffolds (Header / Footer / Cover / Section Divider)
# ---------------------------------------------------------------------------
def add_header(
    slide,
    kicker: str,
    title: str,
    badge: str = "",
    kicker_fill: RGBColor = C.PRIMARY_LIGHT,
    kicker_color: RGBColor = C.PRIMARY,
    badge_fill: RGBColor = C.SLATE_BG,
    badge_color: RGBColor = C.MUTED,
):
    # Top accent stripe
    add_rect(slide, 0, 0, SLIDE_W, 0.08, fill=kicker_color, border=None, rounded=False)
    # Kicker pill
    kw = max(1.6, min(4.2, len(kicker) * 0.145 + 0.45))
    add_pill(slide, 0.55, 0.22, kw, 0.30, kicker, fill=kicker_fill, text_color=kicker_color, size=10.5)
    # Right badge
    if badge:
        bw = max(1.7, min(3.6, len(badge) * 0.135 + 0.45))
        add_pill(
            slide,
            SLIDE_W - 0.55 - bw,
            0.22,
            bw,
            0.30,
            badge,
            fill=badge_fill,
            text_color=badge_color,
            size=10.5,
        )
    # Title
    add_textbox(
        slide,
        0.55,
        0.58,
        SLIDE_W - 1.10,
        0.58,
        title,
        size=24,
        color=C.NAVY_TEXT,
        bold=True,
    )
    # Thin divider line
    add_rect(slide, 0.55, 1.20, SLIDE_W - 1.10, 0.02, fill=C.BORDER, border=None, rounded=False)


def add_footer(slide, deck_label: str, page_num: int, total_pages: int, dark: bool = False):
    line_col = C.BORDER_DARK if dark else C.BORDER
    txt_col = C.LIGHT_TEXT if dark else C.MUTED
    add_rect(slide, 0.55, 7.05, SLIDE_W - 1.10, 0.015, fill=line_col, border=None, rounded=False)
    add_textbox(slide, 0.55, 7.11, 8.8, 0.28, deck_label, size=9.5, color=txt_col)
    add_textbox(
        slide,
        10.2,
        7.11,
        2.58,
        0.28,
        f"{page_num:02d} / {total_pages:02d}",
        size=9.5,
        color=txt_col,
        bold=True,
        align=PP_ALIGN.RIGHT,
    )


def add_cover_slide(
    prs: Presentation,
    eyebrow: str,
    title: str,
    subtitle: str,
    meta_chips: Sequence[str],
    right_cards: Sequence[tuple[str, str, RGBColor]],
    notes: str,
):
    slide = blank_slide(prs, bg_color=C.BG_DARK)
    # Decorative left & top accent
    add_rect(slide, 0, 0, SLIDE_W, 0.12, fill=C.PRIMARY, border=None, rounded=False)
    add_rect(slide, 0, 0.12, 0.14, SLIDE_H - 0.12, fill=C.PURPLE, border=None, rounded=False)

    add_pill(slide, 0.75, 0.85, 4.6, 0.38, eyebrow, fill=C.BG_DARK_ALT, text_color=RGBColor(0x7C, 0xC4, 0xFF), size=11.5, border=C.BORDER_DARK)
    add_textbox(slide, 0.75, 1.45, 7.5, 1.85, title, size=36, color=C.WHITE, bold=True, line_spacing=1.15)
    add_textbox(slide, 0.75, 3.35, 7.3, 1.15, subtitle, size=16.5, color=C.LIGHT_TEXT, line_spacing=1.35)

    # Meta chips row
    cx = 0.75
    cy = 4.95
    for chip in meta_chips:
        cw = max(2.1, len(chip) * 0.165 + 0.50)
        if cx + cw > 8.3:
            cx = 0.75
            cy += 0.52
        add_pill(slide, cx, cy, cw, 0.40, chip, fill=C.BG_DARK_ALT, text_color=C.WHITE, size=11.5, border=C.PRIMARY)
        cx += cw + 0.18

    # Right summary stack
    ry = 1.25
    for heading, desc, accent in right_cards:
        add_rect(slide, 8.65, ry, 4.05, 1.32, fill=C.BG_DARK_ALT, border=C.BORDER_DARK, rounded=True, radius=0.08)
        add_rect(slide, 8.65, ry, 0.10, 1.32, fill=accent, border=None, rounded=False)
        add_textbox(slide, 8.92, ry + 0.14, 3.64, 0.36, heading, size=13.2, color=C.WHITE, bold=True)
        add_textbox(slide, 8.92, ry + 0.54, 3.60, 0.66, desc, size=12, color=C.LIGHT_TEXT, line_spacing=1.25)
        ry += 1.54

    add_textbox(
        slide,
        0.75,
        6.82,
        11.9,
        0.35,
        "單一事實來源：Exam AB-730 官方考綱（2026/10/20 修訂）＋ 2026/11/16 Microsoft Copilot 更名過渡規則",
        size=10.5,
        color=RGBColor(0x94, 0xA8, 0xC7),
    )
    set_notes(slide, notes)
    return slide


def add_section_slide(
    prs: Presentation,
    section_tag: str,
    title: str,
    subtitle: str,
    objectives: Sequence[str],
    meta_right: Sequence[tuple[str, str]],
    accent: RGBColor,
    deck_label: str,
    page_num: int,
    total_pages: int,
    notes: str,
):
    slide = blank_slide(prs, bg_color=C.BG_DARK)
    add_rect(slide, 0, 0, SLIDE_W, 0.12, fill=accent, border=None, rounded=False)
    add_pill(slide, 0.70, 0.75, 3.4, 0.38, section_tag, fill=accent, text_color=C.WHITE, size=12)
    add_textbox(slide, 0.70, 1.35, 7.6, 1.55, title, size=32, color=C.WHITE, bold=True, line_spacing=1.18)
    add_textbox(slide, 0.70, 2.86, 7.6, 1.06, subtitle, size=14.2, color=C.LIGHT_TEXT, line_spacing=1.26)

    # Objectives box
    add_rect(slide, 0.70, 4.04, 7.6, 2.68, fill=C.BG_DARK_ALT, border=C.BORDER_DARK, rounded=True)
    add_textbox(slide, 0.95, 4.20, 7.1, 0.36, "本單元學習目標", size=14, color=RGBColor(0x7C, 0xC4, 0xFF), bold=True)
    add_bullets(
        slide,
        0.95,
        4.62,
        7.1,
        1.95,
        objectives,
        size=13.5,
        color=C.WHITE,
        lead_color=RGBColor(0x7C, 0xC4, 0xFF),
        bullet_char="▸ ",
        space_after=8,
    )

    # Right metric tiles
    ry = 1.35
    for k, v in meta_right:
        add_rect(slide, 8.75, ry, 3.95, 1.48, fill=C.BG_DARK_ALT, border=accent, border_pt=1.5, rounded=True)
        add_textbox(slide, 9.00, ry + 0.20, 3.45, 0.34, k, size=12, color=C.LIGHT_TEXT)
        add_textbox(slide, 9.00, ry + 0.58, 3.45, 0.72, v, size=22, color=C.WHITE, bold=True)
        ry += 1.72

    add_footer(slide, deck_label, page_num, total_pages, dark=True)
    set_notes(slide, notes)
    return slide


# ---------------------------------------------------------------------------
# High-Level Visual Components (Cards, Tables, Flowcharts, Traffic Lights)
# ---------------------------------------------------------------------------
def add_card(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    body: str | Sequence[str | tuple[str, str]],
    accent: RGBColor = C.PRIMARY,
    fill: RGBColor = C.WHITE,
    header_fill: RGBColor | None = None,
    title_size: float = 15,
    body_size: float = 13,
    top_bar: bool = True,
):
    add_rect(slide, x, y, w, h, fill=fill, border=C.BORDER, rounded=True, radius=0.05)
    if header_fill is not None:
        add_rect(slide, x, y, w, 0.48, fill=header_fill, border=None, rounded=False)
        add_textbox(slide, x + 0.16, y + 0.08, w - 0.32, 0.36, title, size=title_size, color=C.WHITE, bold=True)
        by = y + 0.58
    else:
        if top_bar:
            add_rect(slide, x, y, w, 0.09, fill=accent, border=None, rounded=False)
        add_textbox(slide, x + 0.16, y + 0.18, w - 0.32, 0.40, title, size=title_size, color=accent, bold=True)
        by = y + 0.62

    bh = h - (by - y) - 0.12
    if isinstance(body, str):
        add_textbox(slide, x + 0.16, by, w - 0.32, bh, body, size=body_size, color=C.NAVY_TEXT, line_spacing=1.24)
    else:
        add_bullets(slide, x + 0.14, by, w - 0.28, bh, body, size=body_size, color=C.NAVY_TEXT, lead_color=accent, space_after=5)


def add_callout(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    tag: str,
    text: str,
    bg: RGBColor = C.AMBER_BG,
    accent: RGBColor = C.AMBER,
    size: float = 13,
):
    add_rect(slide, x, y, w, h, fill=bg, border=accent, border_pt=1.0, rounded=True, radius=0.08)
    add_rect(slide, x, y, 0.12, h, fill=accent, border=None, rounded=False)
    tw = max(1.15, len(tag) * 0.16 + 0.30)
    add_pill(slide, x + 0.22, y + (h - 0.34) / 2, tw, 0.34, tag, fill=accent, text_color=C.WHITE, size=10.5)
    add_textbox(
        slide,
        x + 0.34 + tw,
        y + 0.08,
        w - (0.48 + tw),
        h - 0.16,
        text,
        size=size,
        color=C.NAVY_TEXT,
        bold=False,
        valign=MSO_ANCHOR.MIDDLE,
        line_spacing=1.18,
    )


def add_styled_table(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    headers: Sequence[str],
    rows: Sequence[Sequence[str]],
    col_widths: Sequence[float] | None = None,
    header_fill: RGBColor = C.BG_DARK,
    font_size: float = 12.2,
    header_size: float = 12.8,
    zebra_fill: RGBColor = RGBColor(0xF8, 0xFA, 0xFE),
    highlight_col: int | None = None,
    highlight_fill: RGBColor = C.PRIMARY_LIGHT,
):
    n_rows = len(rows) + 1
    n_cols = len(headers)
    tbl_shape = slide.shapes.add_table(n_rows, n_cols, Inches(x), Inches(y), Inches(w), Inches(h))
    tbl = tbl_shape.table
    tbl.first_row = True
    tbl.horz_banding = False

    if col_widths:
        total = sum(col_widths)
        for i, cw in enumerate(col_widths):
            tbl.columns[i].width = Inches(w * (cw / total))
    else:
        for i in range(n_cols):
            tbl.columns[i].width = Inches(w / n_cols)

    # Header row
    for c_idx, h_text in enumerate(headers):
        cell = tbl.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = header_fill
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        _set_cell_margins(cell, 0.10, 0.10, 0.06, 0.06)
        _set_cell_borders(cell, "B8C7E0", 0.75)
        tf = cell.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        r = p.add_run()
        r.text = h_text
        r.font.size = Pt(header_size)
        r.font.bold = True
        r.font.color.rgb = C.WHITE
        _set_ea_font(r)

    # Body rows
    for r_idx, row in enumerate(rows):
        for c_idx, val in enumerate(row):
            cell = tbl.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            if highlight_col is not None and c_idx == highlight_col:
                cell.fill.fore_color.rgb = highlight_fill
            else:
                cell.fill.fore_color.rgb = zebra_fill if r_idx % 2 == 1 else C.WHITE
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            _set_cell_margins(cell, 0.10, 0.10, 0.05, 0.05)
            _set_cell_borders(cell, "D6E0F0", 0.75)
            tf = cell.text_frame
            tf.word_wrap = True
            lines = str(val).split("\n")
            for li, line in enumerate(lines):
                p = tf.paragraphs[0] if li == 0 else tf.add_paragraph()
                p.alignment = PP_ALIGN.LEFT
                p.line_spacing = 1.14
                r = p.add_run()
                r.text = line
                r.font.size = Pt(font_size)
                r.font.bold = (c_idx == 0)
                if line.startswith("✅") or line.startswith("🟢"):
                    r.font.color.rgb = C.GREEN
                elif line.startswith("❌") or line.startswith("🔴") or line.startswith("不支援"):
                    r.font.color.rgb = C.RED
                elif line.startswith("⚠️") or line.startswith("🟡"):
                    r.font.color.rgb = C.AMBER
                else:
                    r.font.color.rgb = C.NAVY_TEXT
                _set_ea_font(r)

    return tbl_shape


def add_traffic_light_row(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    level: str,  # "green" | "amber" | "red"
    label: str,
    items: Sequence[str],
):
    palette = {
        "green": (C.GREEN, C.GREEN_BG, "🟢"),
        "amber": (C.AMBER, C.AMBER_BG, "🟡"),
        "red": (C.RED, C.RED_BG, "🔴"),
    }
    fg, bg, _ = palette[level]
    add_rect(slide, x, y, w, h, fill=bg, border=fg, border_pt=1.2, rounded=True, radius=0.06)
    # Signal dot + label column
    add_oval(slide, x + 0.22, y + (h - 0.44) / 2, 0.44, 0.44, fill=fg)
    add_textbox(
        slide,
        x + 0.78,
        y + 0.10,
        2.15,
        h - 0.20,
        label,
        size=15,
        color=fg,
        bold=True,
        valign=MSO_ANCHOR.MIDDLE,
    )
    add_rect(slide, x + 3.00, y + 0.16, 0.02, h - 0.32, fill=fg, border=None, rounded=False)
    add_bullets(
        slide,
        x + 3.18,
        y + 0.12,
        w - 3.36,
        h - 0.24,
        items,
        size=13,
        color=C.NAVY_TEXT,
        lead_color=fg,
        bullet_char="▸ ",
        space_after=4,
    )


# ---------------------------------------------------------------------------
# Automated Layout, Text-Overflow & Speaker-Notes Validator
# ---------------------------------------------------------------------------
@dataclass
class ValidationIssue:
    slide_no: int
    severity: str  # "ERROR" | "WARN"
    message: str


def _char_width_em(ch: str) -> float:
    code = ord(ch)
    if code < 128:
        return 0.56
    if 0x2E80 <= code <= 0x9FFF or 0xF900 <= code <= 0xFAFF or 0xFF00 <= code <= 0xFFEF:
        return 1.04
    return 0.85


def _estimate_text_height_in(text_frame, width_in: float) -> float:
    ml = (text_frame.margin_left or 0) / 914400
    mr = (text_frame.margin_right or 0) / 914400
    mt = (text_frame.margin_top or 0) / 914400
    mb = (text_frame.margin_bottom or 0) / 914400
    usable_w_pt = max(24.0, (width_in - ml - mr) * 72.0)

    total_pt = 0.0
    for p in text_frame.paragraphs:
        txt = p.text or ""
        # Determine largest font size in paragraph
        fs = 14.0
        for r in p.runs:
            if r.font.size is not None:
                fs = max(fs, r.font.size.pt) if r.font.size.pt else fs
        if p.runs:
            sizes = [r.font.size.pt for r in p.runs if r.font.size is not None]
            if sizes:
                fs = max(sizes)
        ls = p.line_spacing if isinstance(p.line_spacing, (int, float)) else 1.2
        if ls > 3.0:  # absolute pt spacing
            line_h_pt = ls
        else:
            line_h_pt = fs * ls * 1.05

        if not txt.strip():
            lines = 1
        else:
            width_pt = sum(_char_width_em(ch) * fs for ch in txt)
            lines = max(1, math.ceil(width_pt / usable_w_pt))

        sa = (p.space_after.pt if p.space_after else 0.0)
        sb = (p.space_before.pt if p.space_before else 0.0)
        total_pt += lines * line_h_pt + sa + sb

    return (total_pt / 72.0) + mt + mb


def validate_pptx(pptx_path: str, min_slides: int = 1, max_slides: int = 100) -> tuple[list[ValidationIssue], dict]:
    prs = Presentation(pptx_path)
    issues: list[ValidationIssue] = []
    n_slides = len(prs.slides)
    notes_count = 0
    total_shapes = 0
    table_slides = 0

    if n_slides < min_slides or n_slides > max_slides:
        issues.append(
            ValidationIssue(0, "ERROR", f"Slide count {n_slides} outside expected range [{min_slides}, {max_slides}]")
        )

    for idx, slide in enumerate(prs.slides, start=1):
        # 1. Speaker notes check
        notes_txt = ""
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
            notes_txt = slide.notes_slide.notes_text_frame.text.strip()
        if len(notes_txt) >= 30:
            notes_count += 1
        else:
            issues.append(ValidationIssue(idx, "ERROR", f"Missing or too-short speaker notes ({len(notes_txt)} chars)"))

        # 2. Shapes geometry & text overflow check
        has_table = False
        for shp in slide.shapes:
            total_shapes += 1
            x = shp.left / 914400
            y = shp.top / 914400
            w = shp.width / 914400
            h = shp.height / 914400

            if x < -0.02 or y < -0.02 or (x + w) > SLIDE_W + 0.05 or (y + h) > SLIDE_H + 0.05:
                issues.append(
                    ValidationIssue(
                        idx,
                        "ERROR",
                        f"Shape '{shp.name}' out of bounds: ({x:.2f},{y:.2f}) {w:.2f}x{h:.2f}",
                    )
                )

            if shp.has_table:
                has_table = True
                tbl = shp.table
                est_table_h = 0.0
                for r_i, row in enumerate(tbl.rows):
                    row_max_h = 0.25
                    for c_i, cell in enumerate(row.cells):
                        cw = tbl.columns[c_i].width / 914400
                        ch = _estimate_text_height_in(cell.text_frame, cw)
                        row_max_h = max(row_max_h, ch)
                    est_table_h += row_max_h
                if y + est_table_h > SLIDE_H - 0.38:
                    issues.append(
                        ValidationIssue(
                            idx,
                            "ERROR",
                            f"Table overflows slide bottom: y={y:.2f} + est_h={est_table_h:.2f} > {SLIDE_H - 0.38:.2f}",
                        )
                    )
            elif shp.has_text_frame:
                txt = shp.text_frame.text.strip()
                if not txt:
                    continue
                # Skip single-line pills with word_wrap=False (check width instead)
                if shp.text_frame.word_wrap is False:
                    fs = 11.0
                    for p in shp.text_frame.paragraphs:
                        for r in p.runs:
                            if r.font.size:
                                fs = r.font.size.pt
                    est_w = sum(_char_width_em(ch) * fs for ch in txt) / 72.0 + 0.16
                    if est_w > w * 1.15:
                        issues.append(
                            ValidationIssue(
                                idx,
                                "WARN",
                                f"Pill/label '{txt[:20]}' may clip horizontally (est_w={est_w:.2f} > w={w:.2f})",
                            )
                        )
                    continue

                est_h = _estimate_text_height_in(shp.text_frame, w)
                # Allow 12% tolerance for font metrics variance
                if est_h > h * 1.12 and (est_h - h) > 0.14:
                    preview = re.sub(r"\s+", " ", txt)[:36]
                    issues.append(
                        ValidationIssue(
                            idx,
                            "ERROR",
                            f"Text overflow in '{preview}...' (est_h={est_h:.2f}in > box_h={h:.2f}in, w={w:.2f}in)",
                        )
                    )
        if has_table:
            table_slides += 1

    stats = {
        "slides": n_slides,
        "notes_covered": notes_count,
        "total_shapes": total_shapes,
        "table_slides": table_slides,
        "errors": sum(1 for i in issues if i.severity == "ERROR"),
        "warnings": sum(1 for i in issues if i.severity == "WARN"),
    }
    return issues, stats
