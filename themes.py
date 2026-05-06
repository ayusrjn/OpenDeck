"""
OpenDeck Theme Definitions
Premium color palettes, gradients, and typography for presentations.
"""

from dataclasses import dataclass, field
from pptx.dml.color import RGBColor


@dataclass
class GradientStop:
    """A single gradient color stop."""
    position: int  # 0-100000 (percentage * 1000)
    color: str     # Hex color without '#'


@dataclass
class Theme:
    """Complete theme definition for a presentation."""
    name: str
    display_name: str

    # Background gradient
    bg_gradient: list[GradientStop] = field(default_factory=list)
    bg_gradient_angle: int = 5400000  # 90 degrees (top to bottom)

    # Title slide specific gradient (optional override)
    title_bg_gradient: list[GradientStop] = field(default_factory=list)

    # Text colors
    title_color: RGBColor = field(default_factory=lambda: RGBColor(0xFF, 0xFF, 0xFF))
    subtitle_color: RGBColor = field(default_factory=lambda: RGBColor(0xCC, 0xCC, 0xCC))
    body_color: RGBColor = field(default_factory=lambda: RGBColor(0xE0, 0xE0, 0xE0))
    heading_color: RGBColor = field(default_factory=lambda: RGBColor(0xFF, 0xFF, 0xFF))

    # Accent colors
    accent_primary: RGBColor = field(default_factory=lambda: RGBColor(0x6C, 0x5C, 0xE7))
    accent_secondary: RGBColor = field(default_factory=lambda: RGBColor(0x00, 0xCE, 0xC9))

    # Shape / card colors
    card_fill: RGBColor = field(default_factory=lambda: RGBColor(0x2D, 0x2D, 0x3F))
    card_opacity: int = 85  # percentage
    card_border: RGBColor = field(default_factory=lambda: RGBColor(0x44, 0x44, 0x66))

    # Bullet / icon accent
    bullet_color: RGBColor = field(default_factory=lambda: RGBColor(0x6C, 0x5C, 0xE7))

    # Stat number color
    stat_color: RGBColor = field(default_factory=lambda: RGBColor(0x6C, 0x5C, 0xE7))

    # Divider / decoration
    divider_color: RGBColor = field(default_factory=lambda: RGBColor(0x6C, 0x5C, 0xE7))

    # Fonts
    heading_font: str = "Calibri"
    body_font: str = "Calibri"

    # Section divider background (gradient override)
    section_bg_gradient: list[GradientStop] = field(default_factory=list)


# ─── THEME DEFINITIONS ────────────────────────────────────────────────────────

MIDNIGHT = Theme(
    name="midnight",
    display_name="🌙 Midnight",
    bg_gradient=[
        GradientStop(0, "0F0C29"),
        GradientStop(50000, "302B63"),
        GradientStop(100000, "24243E"),
    ],
    bg_gradient_angle=5400000,
    title_bg_gradient=[
        GradientStop(0, "0F0C29"),
        GradientStop(50000, "302B63"),
        GradientStop(100000, "24243E"),
    ],
    title_color=RGBColor(0xFF, 0xFF, 0xFF),
    subtitle_color=RGBColor(0xA0, 0x9C, 0xD4),
    body_color=RGBColor(0xD4, 0xD2, 0xEB),
    heading_color=RGBColor(0xFF, 0xFF, 0xFF),
    accent_primary=RGBColor(0x7C, 0x6C, 0xF7),
    accent_secondary=RGBColor(0x45, 0xA0, 0xF5),
    card_fill=RGBColor(0x1E, 0x1B, 0x3A),
    card_border=RGBColor(0x3D, 0x38, 0x6B),
    bullet_color=RGBColor(0x7C, 0x6C, 0xF7),
    stat_color=RGBColor(0x45, 0xA0, 0xF5),
    divider_color=RGBColor(0x7C, 0x6C, 0xF7),
    heading_font="Calibri",
    body_font="Calibri",
    section_bg_gradient=[
        GradientStop(0, "1A1640"),
        GradientStop(100000, "302B63"),
    ],
)

AURORA = Theme(
    name="aurora",
    display_name="🌌 Aurora",
    bg_gradient=[
        GradientStop(0, "0D1117"),
        GradientStop(40000, "161B22"),
        GradientStop(100000, "0D1117"),
    ],
    bg_gradient_angle=5400000,
    title_bg_gradient=[
        GradientStop(0, "0D1117"),
        GradientStop(30000, "1A0A2E"),
        GradientStop(70000, "0A1628"),
        GradientStop(100000, "0D1117"),
    ],
    title_color=RGBColor(0xFF, 0xFF, 0xFF),
    subtitle_color=RGBColor(0xA8, 0xDA, 0xDC),
    body_color=RGBColor(0xC9, 0xD1, 0xD9),
    heading_color=RGBColor(0xF0, 0xF6, 0xFC),
    accent_primary=RGBColor(0xBD, 0x5C, 0xF3),
    accent_secondary=RGBColor(0x58, 0xA6, 0xFF),
    card_fill=RGBColor(0x16, 0x1B, 0x22),
    card_border=RGBColor(0x30, 0x36, 0x3D),
    bullet_color=RGBColor(0xBD, 0x5C, 0xF3),
    stat_color=RGBColor(0x58, 0xA6, 0xFF),
    divider_color=RGBColor(0xBD, 0x5C, 0xF3),
    heading_font="Calibri",
    body_font="Calibri",
    section_bg_gradient=[
        GradientStop(0, "1A0A2E"),
        GradientStop(100000, "0A1628"),
    ],
)

MINIMAL = Theme(
    name="minimal",
    display_name="⬜ Minimal",
    bg_gradient=[
        GradientStop(0, "FFFFFF"),
        GradientStop(100000, "F5F5F7"),
    ],
    bg_gradient_angle=5400000,
    title_bg_gradient=[
        GradientStop(0, "FFFFFF"),
        GradientStop(100000, "F0F0F2"),
    ],
    title_color=RGBColor(0x1D, 0x1D, 0x1F),
    subtitle_color=RGBColor(0x6E, 0x6E, 0x73),
    body_color=RGBColor(0x33, 0x33, 0x36),
    heading_color=RGBColor(0x1D, 0x1D, 0x1F),
    accent_primary=RGBColor(0x00, 0x71, 0xE3),
    accent_secondary=RGBColor(0x34, 0xC7, 0x59),
    card_fill=RGBColor(0xF5, 0xF5, 0xF7),
    card_border=RGBColor(0xD2, 0xD2, 0xD7),
    bullet_color=RGBColor(0x00, 0x71, 0xE3),
    stat_color=RGBColor(0x00, 0x71, 0xE3),
    divider_color=RGBColor(0x00, 0x71, 0xE3),
    heading_font="Calibri",
    body_font="Calibri",
    section_bg_gradient=[
        GradientStop(0, "F0F0F2"),
        GradientStop(100000, "E8E8ED"),
    ],
)

SUNSET = Theme(
    name="sunset",
    display_name="🌅 Sunset",
    bg_gradient=[
        GradientStop(0, "1A0A00"),
        GradientStop(40000, "2D1810"),
        GradientStop(100000, "1A0F0A"),
    ],
    bg_gradient_angle=5400000,
    title_bg_gradient=[
        GradientStop(0, "1A0500"),
        GradientStop(40000, "3D1A0A"),
        GradientStop(100000, "1A0F0A"),
    ],
    title_color=RGBColor(0xFF, 0xFF, 0xFF),
    subtitle_color=RGBColor(0xF5, 0xC5, 0x9E),
    body_color=RGBColor(0xF0, 0xDB, 0xC8),
    heading_color=RGBColor(0xFF, 0xF0, 0xE0),
    accent_primary=RGBColor(0xFF, 0x6B, 0x35),
    accent_secondary=RGBColor(0xFF, 0xA0, 0x50),
    card_fill=RGBColor(0x2D, 0x18, 0x10),
    card_border=RGBColor(0x5C, 0x33, 0x20),
    bullet_color=RGBColor(0xFF, 0x6B, 0x35),
    stat_color=RGBColor(0xFF, 0xA0, 0x50),
    divider_color=RGBColor(0xFF, 0x6B, 0x35),
    heading_font="Calibri",
    body_font="Calibri",
    section_bg_gradient=[
        GradientStop(0, "3D1A0A"),
        GradientStop(100000, "2D1810"),
    ],
)

NEON = Theme(
    name="neon",
    display_name="💚 Neon",
    bg_gradient=[
        GradientStop(0, "0A0A0A"),
        GradientStop(50000, "111111"),
        GradientStop(100000, "0A0A0A"),
    ],
    bg_gradient_angle=5400000,
    title_bg_gradient=[
        GradientStop(0, "0A0A0A"),
        GradientStop(100000, "0F0F0F"),
    ],
    title_color=RGBColor(0xFF, 0xFF, 0xFF),
    subtitle_color=RGBColor(0x39, 0xFF, 0x14),
    body_color=RGBColor(0xD0, 0xD0, 0xD0),
    heading_color=RGBColor(0xFF, 0xFF, 0xFF),
    accent_primary=RGBColor(0x39, 0xFF, 0x14),
    accent_secondary=RGBColor(0xFF, 0x00, 0x80),
    card_fill=RGBColor(0x15, 0x15, 0x15),
    card_border=RGBColor(0x39, 0xFF, 0x14),
    bullet_color=RGBColor(0x39, 0xFF, 0x14),
    stat_color=RGBColor(0xFF, 0x00, 0x80),
    divider_color=RGBColor(0x39, 0xFF, 0x14),
    heading_font="Calibri",
    body_font="Calibri",
    section_bg_gradient=[
        GradientStop(0, "0A0F0A"),
        GradientStop(100000, "0F150F"),
    ],
)

OCEAN = Theme(
    name="ocean",
    display_name="🌊 Ocean",
    bg_gradient=[
        GradientStop(0, "0A192F"),
        GradientStop(50000, "112240"),
        GradientStop(100000, "0A192F"),
    ],
    bg_gradient_angle=5400000,
    title_bg_gradient=[
        GradientStop(0, "0A192F"),
        GradientStop(50000, "0D2137"),
        GradientStop(100000, "0A192F"),
    ],
    title_color=RGBColor(0xFF, 0xFF, 0xFF),
    subtitle_color=RGBColor(0x64, 0xFF, 0xDA),
    body_color=RGBColor(0xCC, 0xD6, 0xF6),
    heading_color=RGBColor(0xE6, 0xF1, 0xFF),
    accent_primary=RGBColor(0x64, 0xFF, 0xDA),
    accent_secondary=RGBColor(0x57, 0xCB, 0xFF),
    card_fill=RGBColor(0x11, 0x22, 0x40),
    card_border=RGBColor(0x23, 0x3A, 0x5C),
    bullet_color=RGBColor(0x64, 0xFF, 0xDA),
    stat_color=RGBColor(0x64, 0xFF, 0xDA),
    divider_color=RGBColor(0x57, 0xCB, 0xFF),
    heading_font="Calibri",
    body_font="Calibri",
    section_bg_gradient=[
        GradientStop(0, "0D2137"),
        GradientStop(100000, "112240"),
    ],
)

# ─── THEME REGISTRY ───────────────────────────────────────────────────────────

THEMES: dict[str, Theme] = {
    "midnight": MIDNIGHT,
    "aurora": AURORA,
    "minimal": MINIMAL,
    "sunset": SUNSET,
    "neon": NEON,
    "ocean": OCEAN,
}

DEFAULT_THEME = "midnight"


def get_theme(name: str) -> Theme:
    """Get a theme by name, falling back to default."""
    return THEMES.get(name.lower(), THEMES[DEFAULT_THEME])


def list_themes() -> list[tuple[str, str]]:
    """Return list of (name, display_name) tuples."""
    return [(t.name, t.display_name) for t in THEMES.values()]
