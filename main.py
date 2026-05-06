#!/usr/bin/env python3
"""
OpenDeck — AI-Powered Presentation Generator
Generate stunning presentations from a topic using Gemini AI.

Usage:
    python main.py "Your Topic Here"
    python main.py "Machine Learning" --theme aurora --slides 12
    python main.py --list-themes
    python main.py --mock  # Test with mock data (no API key needed)
"""

import argparse
import os
import sys
import time

from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn
from rich.table import Table
from rich.text import Text
from rich import box

from themes import get_theme, list_themes, DEFAULT_THEME
from llm_service import generate_presentation_content, get_mock_presentation
from slide_builder import build_presentation

# Load .env file
load_dotenv()

console = Console()


# ─── BRANDING ──────────────────────────────────────────────────────────────────

BANNER = r"""
[bold bright_magenta]  ___                   ____           _    [/bold bright_magenta]
[bold bright_magenta] / _ \ _ __   ___ _ __ |  _ \  ___  ___| | __[/bold bright_magenta]
[bold bright_magenta]| | | | '_ \ / _ \ '_ \| | | |/ _ \/ __| |/ /[/bold bright_magenta]
[bold bright_magenta]| |_| | |_) |  __/ | | | |_| |  __/ (__|   < [/bold bright_magenta]
[bold bright_magenta] \___/| .__/ \___|_| |_|____/ \___|\___|_|\_\[/bold bright_magenta]
[bold bright_magenta]      |_|                                   [/bold bright_magenta]
[dim]           AI-Powered Presentation Generator[/dim]
"""


def show_banner():
    """Display the OpenDeck banner."""
    console.print(BANNER)


# ─── THEME TABLE ───────────────────────────────────────────────────────────────

def show_themes():
    """Display available themes in a styled table."""
    show_banner()

    table = Table(
        title="[bold]Available Themes[/bold]",
        box=box.ROUNDED,
        border_style="bright_magenta",
        header_style="bold bright_cyan",
        padding=(0, 2),
    )
    table.add_column("Name", style="bold white", min_width=12)
    table.add_column("Display", min_width=15)
    table.add_column("Style", min_width=30)

    theme_descriptions = {
        "midnight": "Deep navy + electric violet gradients",
        "aurora": "Dark mode with purple & blue accents",
        "minimal": "Clean white + charcoal, Apple-inspired",
        "sunset": "Warm coral & amber gradient tones",
        "neon": "Jet black with neon green & pink",
        "ocean": "Deep sea blues with aqua highlights",
    }

    for name, display in list_themes():
        desc = theme_descriptions.get(name, "")
        table.add_row(name, display, f"[dim]{desc}[/dim]")

    console.print(table)
    console.print()


# ─── GENERATION FLOW ───────────────────────────────────────────────────────────

def generate_with_progress(topic: str, num_slides: int, api_key: str = None) -> dict:
    """Run LLM generation with a pretty progress display."""
    steps = [
        ("🔍", "Researching topic...", 0.3),
        ("🧠", "Generating content with AI...", None),  # actual API call
        ("✅", "Content generated!", 0.2),
    ]

    result = None

    with Progress(
        SpinnerColumn(style="bright_magenta"),
        TextColumn("[bold bright_white]{task.description}"),
        console=console,
        transient=True,
    ) as progress:
        # Step 1: Researching
        task = progress.add_task(f"{steps[0][0]}  {steps[0][1]}", total=None)
        time.sleep(steps[0][2])
        progress.remove_task(task)

        # Step 2: Actual API call
        task = progress.add_task(f"{steps[1][0]}  {steps[1][1]}", total=None)
        result = generate_presentation_content(topic, num_slides, api_key)
        progress.remove_task(task)

        # Step 3: Done
        task = progress.add_task(f"{steps[2][0]}  {steps[2][1]}", total=None)
        time.sleep(steps[2][2])
        progress.remove_task(task)

    return result


def build_with_progress(data: dict, theme_name: str, output_path: str) -> str:
    """Build PPTX with a progress display."""
    theme = get_theme(theme_name)
    num_slides = len(data.get("slides", []))

    with Progress(
        SpinnerColumn(style="bright_magenta"),
        TextColumn("[bold bright_white]{task.description}"),
        BarColumn(bar_width=30, style="bright_magenta", complete_style="bright_cyan"),
        TextColumn("[dim]{task.completed}/{task.total} slides[/dim]"),
        console=console,
        transient=True,
    ) as progress:
        task = progress.add_task("🎨  Building presentation...", total=num_slides)

        # We build all at once but show progress
        for i in range(num_slides):
            time.sleep(0.1)  # Brief delay for visual feedback
            progress.update(task, advance=1)

    # Actual build
    result_path = build_presentation(data, theme, output_path)
    return result_path


# ─── MAIN ──────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="OpenDeck — AI-Powered Presentation Generator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py "Artificial Intelligence"
  python main.py "Climate Change" --theme aurora --slides 12
  python main.py "Startup Pitch" --theme minimal -o pitch_deck.pptx
  python main.py --list-themes
  python main.py --mock  # Test without API key
        """,
    )

    parser.add_argument(
        "topic",
        nargs="?",
        help="The presentation topic",
    )
    parser.add_argument(
        "--theme", "-t",
        default=DEFAULT_THEME,
        help=f"Presentation theme (default: {DEFAULT_THEME})",
    )
    parser.add_argument(
        "--slides", "-s",
        type=int,
        default=10,
        help="Number of slides to generate (default: 10)",
    )
    parser.add_argument(
        "--output", "-o",
        default=None,
        help="Output file path (default: <topic>.pptx)",
    )
    parser.add_argument(
        "--api-key",
        default=None,
        help="Gemini API key (or set GEMINI_API_KEY env var)",
    )
    parser.add_argument(
        "--list-themes",
        action="store_true",
        help="List available themes and exit",
    )
    parser.add_argument(
        "--mock",
        action="store_true",
        help="Use mock data instead of calling the LLM (for testing)",
    )

    args = parser.parse_args()

    # ── List themes ──
    if args.list_themes:
        show_themes()
        return

    # ── Require topic ──
    if not args.topic and not args.mock:
        show_banner()
        console.print("[bold red]Error:[/] Please provide a topic.\n")
        parser.print_help()
        return

    # ── Show banner ──
    show_banner()

    topic = args.topic or "The Future of Artificial Intelligence"
    theme_name = args.theme
    theme = get_theme(theme_name)

    # ── Config panel ──
    config_text = (
        f"[bold bright_white]Topic:[/]  {topic}\n"
        f"[bold bright_white]Theme:[/]  {theme.display_name}\n"
        f"[bold bright_white]Slides:[/] {args.slides}"
    )
    console.print(Panel(
        config_text,
        title="[bold bright_cyan]Configuration[/]",
        border_style="bright_magenta",
        padding=(1, 2),
    ))
    console.print()

    # ── Generate content ──
    if args.mock:
        console.print("[dim]Using mock data (no API call)...[/dim]")
        data = get_mock_presentation()
    else:
        data = generate_with_progress(topic, args.slides, args.api_key)

    pres_title = data.get("title", topic)
    num_slides = len(data.get("slides", []))

    console.print(f"[bold green]✓[/] Generated [bold]{num_slides}[/] slides: [italic]{pres_title}[/italic]")
    console.print()

    # ── Build PPTX ──
    if args.output:
        output_path = args.output
    else:
        # Sanitize topic for filename
        safe_name = "".join(c if c.isalnum() or c in " -_" else "" for c in topic)
        safe_name = safe_name.strip().replace(" ", "_")[:50]
        output_path = f"{safe_name}.pptx"

    result_path = build_with_progress(data, theme_name, output_path)

    # ── Success panel ──
    abs_path = os.path.abspath(result_path)
    success_text = (
        f"[bold bright_white]File:[/]   {abs_path}\n"
        f"[bold bright_white]Slides:[/] {num_slides}\n"
        f"[bold bright_white]Theme:[/]  {theme.display_name}"
    )
    console.print(Panel(
        success_text,
        title="[bold bright_green]✨ Presentation Created![/]",
        border_style="bright_green",
        padding=(1, 2),
    ))
    console.print()
    console.print("[dim]Open the .pptx file in PowerPoint, Google Slides, or LibreOffice Impress.[/dim]")


if __name__ == "__main__":
    main()
