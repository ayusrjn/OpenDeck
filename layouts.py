"""
OpenDeck Slide Layouts
Individual slide type renderers using python-pptx.
Each layout function creates a fully-styled slide from structured data.
"""

from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

from themes import Theme


# ─── CONSTANTS ─────────────────────────────────────────────────────────────────

SLIDE_WIDTH = Inches(13.333)  # 16:9 widescreen
SLIDE_HEIGHT = Inches(7.5)

# Margins
MARGIN_LEFT = Inches(0.8)
MARGIN_RIGHT = Inches(0.8)
MARGIN_TOP = Inches(0.6)
MARGIN_BOTTOM = Inches(0.5)
CONTENT_WIDTH = SLIDE_WIDTH - MARGIN_LEFT - MARGIN_RIGHT


# ─── HELPER FUNCTIONS ─────────────────────────────────────────────────────────

def _add_text_box(slide, left, top, width, height, text, font_name, font_size,
                  font_color, bold=False, alignment=PP_ALIGN.LEFT,
                  word_wrap=True, anchor=MSO_ANCHOR.TOP):
    """Add a styled text box to a slide."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = word_wrap

    # Set vertical anchor
    tf.paragraphs[0].alignment = alignment

    p = tf.paragraphs[0]
    p.text = text
    p.alignment = alignment

    run = p.runs[0]
    run.font.name = font_name
    run.font.size = font_size
    run.font.color.rgb = font_color
    run.font.bold = bold

    return txBox


def _add_bullet_list(slide, left, top, width, height, bullets, theme, font_size=Pt(18)):
    """Add a styled bullet list to a slide."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True

    for i, bullet_text in enumerate(bullets):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()

        # Use accent bullet character
        p.text = f"▸  {bullet_text}"
        p.alignment = PP_ALIGN.LEFT
        p.space_after = Pt(12)
        p.line_spacing = Pt(30)

        run = p.runs[0]
        run.font.name = theme.body_font
        run.font.size = font_size
        run.font.color.rgb = theme.body_color

        # Color just the bullet character via a separate run approach
        # (We keep it simple — the whole line uses body_color)

    return txBox


def _add_accent_line(slide, left, top, width, theme):
    """Add a thin accent/divider line."""
    line_shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, left, top, width, Pt(3)
    )
    line_shape.fill.solid()
    line_shape.fill.fore_color.rgb = theme.accent_primary
    line_shape.line.fill.background()  # No border
    return line_shape


def _add_card(slide, left, top, width, height, theme):
    """Add a rounded rectangle card shape."""
    card = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height
    )
    card.fill.solid()
    card.fill.fore_color.rgb = theme.card_fill

    card.line.color.rgb = theme.card_border
    card.line.width = Pt(1)

    # Make corners slightly rounded
    card.adjustments[0] = 0.05

    return card


def _add_decorative_circle(slide, left, top, size, color, opacity=30):
    """Add a decorative circle for visual flair."""
    circle = slide.shapes.add_shape(
        MSO_SHAPE.OVAL, left, top, size, size
    )
    circle.fill.solid()
    circle.fill.fore_color.rgb = color
    circle.line.fill.background()

    # Set transparency (0 = opaque, 100000 = fully transparent)
    # python-pptx doesn't directly support fill transparency via API,
    # so we use a lighter color to simulate
    return circle


# ─── SLIDE LAYOUTS ─────────────────────────────────────────────────────────────

def render_title_slide(slide, data: dict, theme: Theme):
    """
    Render the opening title slide.
    Large centered title with subtitle below.
    Decorative accent line and shapes.
    """
    # Decorative circles (background elements)
    _add_decorative_circle(
        slide, Inches(-1), Inches(-1), Inches(4),
        theme.accent_primary
    )
    _add_decorative_circle(
        slide, Inches(10), Inches(4.5), Inches(5),
        theme.accent_secondary
    )

    # Main title
    title_text = data.get("title", "Presentation")
    _add_text_box(
        slide,
        left=Inches(1.2),
        top=Inches(2.0),
        width=Inches(11),
        height=Inches(2.0),
        text=title_text,
        font_name=theme.heading_font,
        font_size=Pt(52),
        font_color=theme.title_color,
        bold=True,
        alignment=PP_ALIGN.CENTER,
    )

    # Accent line
    _add_accent_line(
        slide,
        left=Inches(5.0),
        top=Inches(4.1),
        width=Inches(3.3),
        theme=theme,
    )

    # Subtitle
    subtitle_text = data.get("subtitle", "")
    if subtitle_text:
        _add_text_box(
            slide,
            left=Inches(2.0),
            top=Inches(4.4),
            width=Inches(9.3),
            height=Inches(1.2),
            text=subtitle_text,
            font_name=theme.body_font,
            font_size=Pt(24),
            font_color=theme.subtitle_color,
            bold=False,
            alignment=PP_ALIGN.CENTER,
        )


def render_content_slide(slide, data: dict, theme: Theme):
    """
    Render a standard content slide with title and bullet points.
    Clean layout with accent line under the title.
    """
    # Slide title
    title_text = data.get("title", "")
    _add_text_box(
        slide,
        left=MARGIN_LEFT,
        top=Inches(0.5),
        width=CONTENT_WIDTH,
        height=Inches(1.0),
        text=title_text,
        font_name=theme.heading_font,
        font_size=Pt(36),
        font_color=theme.heading_color,
        bold=True,
    )

    # Accent line under title
    _add_accent_line(
        slide,
        left=MARGIN_LEFT,
        top=Inches(1.45),
        width=Inches(2.5),
        theme=theme,
    )

    # Bullet points
    bullets = data.get("bullets", [])
    if bullets:
        _add_bullet_list(
            slide,
            left=Inches(1.0),
            top=Inches(1.8),
            width=Inches(10.5),
            height=Inches(5.0),
            bullets=bullets,
            theme=theme,
            font_size=Pt(20),
        )

    # Decorative element — small circle in bottom right
    _add_decorative_circle(
        slide, Inches(11.5), Inches(6.0), Inches(1.2),
        theme.accent_primary,
    )


def render_section_slide(slide, data: dict, theme: Theme):
    """
    Render a section divider slide.
    Large, bold centered text with decorative elements.
    """
    # Large decorative accent shape
    _add_decorative_circle(
        slide, Inches(-2), Inches(-2), Inches(6),
        theme.accent_primary,
    )
    _add_decorative_circle(
        slide, Inches(10), Inches(4), Inches(5),
        theme.accent_secondary,
    )

    # Section number / accent line
    _add_accent_line(
        slide,
        left=Inches(5.5),
        top=Inches(2.8),
        width=Inches(2.3),
        theme=theme,
    )

    # Section title
    title_text = data.get("title", "Section")
    _add_text_box(
        slide,
        left=Inches(1.5),
        top=Inches(3.0),
        width=Inches(10.3),
        height=Inches(1.5),
        text=title_text,
        font_name=theme.heading_font,
        font_size=Pt(44),
        font_color=theme.title_color,
        bold=True,
        alignment=PP_ALIGN.CENTER,
    )

    # Subtitle
    subtitle_text = data.get("subtitle", "")
    if subtitle_text:
        _add_text_box(
            slide,
            left=Inches(2.5),
            top=Inches(4.5),
            width=Inches(8.3),
            height=Inches(0.8),
            text=subtitle_text,
            font_name=theme.body_font,
            font_size=Pt(20),
            font_color=theme.subtitle_color,
            bold=False,
            alignment=PP_ALIGN.CENTER,
        )


def render_comparison_slide(slide, data: dict, theme: Theme):
    """
    Render a two-column comparison slide.
    Two cards side by side with headings and bullet points.
    """
    # Slide title
    title_text = data.get("title", "Comparison")
    _add_text_box(
        slide,
        left=MARGIN_LEFT,
        top=Inches(0.4),
        width=CONTENT_WIDTH,
        height=Inches(0.9),
        text=title_text,
        font_name=theme.heading_font,
        font_size=Pt(34),
        font_color=theme.heading_color,
        bold=True,
        alignment=PP_ALIGN.CENTER,
    )

    # Accent line
    _add_accent_line(
        slide,
        left=Inches(5.0),
        top=Inches(1.3),
        width=Inches(3.3),
        theme=theme,
    )

    # ── Left card ──
    card_top = Inches(1.7)
    card_height = Inches(5.2)
    card_width = Inches(5.5)

    _add_card(slide, Inches(0.6), card_top, card_width, card_height, theme)

    # Left heading
    left_heading = data.get("left_heading", "Option A")
    _add_text_box(
        slide,
        left=Inches(1.0),
        top=Inches(1.9),
        width=Inches(4.7),
        height=Inches(0.7),
        text=left_heading,
        font_name=theme.heading_font,
        font_size=Pt(24),
        font_color=theme.accent_primary,
        bold=True,
        alignment=PP_ALIGN.CENTER,
    )

    # Left points
    left_points = data.get("left_points", [])
    if left_points:
        _add_bullet_list(
            slide,
            left=Inches(1.2),
            top=Inches(2.8),
            width=Inches(4.5),
            height=Inches(3.8),
            bullets=left_points,
            theme=theme,
            font_size=Pt(16),
        )

    # ── Right card ──
    _add_card(slide, Inches(7.2), card_top, card_width, card_height, theme)

    # Right heading
    right_heading = data.get("right_heading", "Option B")
    _add_text_box(
        slide,
        left=Inches(7.6),
        top=Inches(1.9),
        width=Inches(4.7),
        height=Inches(0.7),
        text=right_heading,
        font_name=theme.heading_font,
        font_size=Pt(24),
        font_color=theme.accent_secondary,
        bold=True,
        alignment=PP_ALIGN.CENTER,
    )

    # Right points
    right_points = data.get("right_points", [])
    if right_points:
        _add_bullet_list(
            slide,
            left=Inches(7.8),
            top=Inches(2.8),
            width=Inches(4.5),
            height=Inches(3.8),
            bullets=right_points,
            theme=theme,
            font_size=Pt(16),
        )

    # VS divider circle
    vs_circle = slide.shapes.add_shape(
        MSO_SHAPE.OVAL,
        Inches(6.15), Inches(3.6), Inches(1.0), Inches(1.0),
    )
    vs_circle.fill.solid()
    vs_circle.fill.fore_color.rgb = theme.accent_primary
    vs_circle.line.fill.background()

    vs_tf = vs_circle.text_frame
    vs_tf.word_wrap = False
    vs_p = vs_tf.paragraphs[0]
    vs_p.text = "VS"
    vs_p.alignment = PP_ALIGN.CENTER
    vs_run = vs_p.runs[0]
    vs_run.font.name = theme.heading_font
    vs_run.font.size = Pt(18)
    vs_run.font.bold = True
    vs_run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)


def render_stats_slide(slide, data: dict, theme: Theme):
    """
    Render a statistics/metrics slide.
    Large numbers in cards arranged in a grid.
    """
    # Slide title
    title_text = data.get("title", "Key Metrics")
    _add_text_box(
        slide,
        left=MARGIN_LEFT,
        top=Inches(0.4),
        width=CONTENT_WIDTH,
        height=Inches(0.9),
        text=title_text,
        font_name=theme.heading_font,
        font_size=Pt(34),
        font_color=theme.heading_color,
        bold=True,
        alignment=PP_ALIGN.CENTER,
    )

    # Accent line
    _add_accent_line(
        slide,
        left=Inches(5.0),
        top=Inches(1.3),
        width=Inches(3.3),
        theme=theme,
    )

    stats = data.get("stats", [])
    if not stats:
        return

    num_stats = len(stats)
    
    # Calculate card layout
    if num_stats <= 2:
        card_width = Inches(5.0)
        gap = Inches(0.6)
        total_width = card_width * num_stats + gap * (num_stats - 1)
        start_left = (SLIDE_WIDTH - total_width) // 2
    elif num_stats == 3:
        card_width = Inches(3.6)
        gap = Inches(0.4)
        total_width = card_width * 3 + gap * 2
        start_left = (SLIDE_WIDTH - total_width) // 2
    else:  # 4 stats — 2x2 grid
        card_width = Inches(5.2)
        gap = Inches(0.5)

    card_height = Inches(3.2)
    card_top = Inches(2.2)

    for i, stat in enumerate(stats[:4]):
        if num_stats <= 3:
            left = start_left + i * (card_width + gap)
            top = card_top
        else:
            # 2x2 grid
            col = i % 2
            row = i // 2
            h_gap = Inches(0.5)
            v_gap = Inches(0.4)
            grid_width = card_width * 2 + h_gap
            grid_start = (SLIDE_WIDTH - grid_width) // 2
            left = grid_start + col * (card_width + h_gap)
            card_height_grid = Inches(2.4)
            top = Inches(1.8) + row * (card_height_grid + v_gap)
            card_height = card_height_grid

        # Card background
        _add_card(slide, left, top, card_width, card_height, theme)

        # Stat value (large number)
        value_text = stat.get("value", "0")
        _add_text_box(
            slide,
            left=left + Inches(0.2),
            top=top + Inches(0.4),
            width=card_width - Inches(0.4),
            height=Inches(1.4),
            text=value_text,
            font_name=theme.heading_font,
            font_size=Pt(48) if num_stats <= 3 else Pt(40),
            font_color=theme.stat_color,
            bold=True,
            alignment=PP_ALIGN.CENTER,
        )

        # Stat label
        label_text = stat.get("label", "")
        _add_text_box(
            slide,
            left=left + Inches(0.2),
            top=top + card_height - Inches(1.5),
            width=card_width - Inches(0.4),
            height=Inches(0.8),
            text=label_text,
            font_name=theme.body_font,
            font_size=Pt(16) if num_stats <= 3 else Pt(14),
            font_color=theme.body_color,
            bold=False,
            alignment=PP_ALIGN.CENTER,
        )


def render_closing_slide(slide, data: dict, theme: Theme):
    """
    Render the closing/thank you slide.
    Centered text with decorative elements.
    """
    # Decorative circles
    _add_decorative_circle(
        slide, Inches(0), Inches(5), Inches(4),
        theme.accent_secondary,
    )
    _add_decorative_circle(
        slide, Inches(10), Inches(-1), Inches(5),
        theme.accent_primary,
    )

    # Accent line
    _add_accent_line(
        slide,
        left=Inches(5.5),
        top=Inches(2.8),
        width=Inches(2.3),
        theme=theme,
    )

    # Title (Thank You)
    title_text = data.get("title", "Thank You")
    _add_text_box(
        slide,
        left=Inches(2.0),
        top=Inches(3.0),
        width=Inches(9.3),
        height=Inches(1.5),
        text=title_text,
        font_name=theme.heading_font,
        font_size=Pt(52),
        font_color=theme.title_color,
        bold=True,
        alignment=PP_ALIGN.CENTER,
    )

    # Subtitle
    subtitle_text = data.get("subtitle", "")
    if subtitle_text:
        _add_text_box(
            slide,
            left=Inches(3.0),
            top=Inches(4.5),
            width=Inches(7.3),
            height=Inches(0.8),
            text=subtitle_text,
            font_name=theme.body_font,
            font_size=Pt(22),
            font_color=theme.subtitle_color,
            bold=False,
            alignment=PP_ALIGN.CENTER,
        )


# ─── LAYOUT DISPATCHER ────────────────────────────────────────────────────────

LAYOUT_RENDERERS = {
    "title": render_title_slide,
    "content": render_content_slide,
    "section": render_section_slide,
    "comparison": render_comparison_slide,
    "stats": render_stats_slide,
    "closing": render_closing_slide,
}


def render_slide(slide, data: dict, theme: Theme):
    """Dispatch to the appropriate layout renderer."""
    slide_type = data.get("type", "content")
    renderer = LAYOUT_RENDERERS.get(slide_type, render_content_slide)
    renderer(slide, data, theme)
