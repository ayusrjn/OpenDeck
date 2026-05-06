"""
OpenDeck LLM Service
Generates structured presentation content using the Gemini API.
"""

import json
import os

from google import genai
from google.genai import types
from rich.console import Console

console = Console()

# ─── STRUCTURED PROMPT ─────────────────────────────────────────────────────────

SYSTEM_PROMPT = """You are an expert presentation designer and content strategist. 
Your task is to generate a complete, professional presentation outline given a topic.

Rules:
1. Create engaging, concise slide content — NO walls of text.
2. Bullet points should be 8-15 words max each.
3. Use varied slide types for visual interest.
4. Include compelling statistics and data points where relevant (you can estimate/approximate).
5. The first slide MUST be type "title" and the last slide MUST be type "closing".
6. Include at least one "section" divider slide to break up the content.
7. Stats slides should have 3-4 stats with short labels.
8. Comparison slides should have balanced left/right content.
9. Speaker notes should be 1-2 sentences expanding on the slide content.
10. Make the content insightful, not generic. Avoid filler.

Available slide types:
- "title": Opening slide with title and subtitle
- "content": Standard slide with title and bullet points (3-5 bullets)
- "section": Section divider with a bold title and optional subtitle
- "comparison": Two-column comparison with headings and points
- "stats": Key statistics/metrics with large numbers and labels (3-4 stats)
- "closing": Final slide with thank you message and subtitle

Return ONLY valid JSON matching this exact structure:
{
  "title": "Presentation Title",
  "subtitle": "A compelling subtitle",  
  "slides": [
    {
      "type": "title",
      "title": "Presentation Title",
      "subtitle": "Compelling subtitle here"
    },
    {
      "type": "content",
      "title": "Slide Title",
      "bullets": ["Point 1", "Point 2", "Point 3"],
      "notes": "Speaker notes for this slide."
    },
    {
      "type": "section",
      "title": "Section Name",
      "subtitle": "Optional section subtitle"
    },
    {
      "type": "comparison",
      "title": "Comparison Title",
      "left_heading": "Option A",
      "left_points": ["Point 1", "Point 2", "Point 3"],
      "right_heading": "Option B",
      "right_points": ["Point 1", "Point 2", "Point 3"],
      "notes": "Speaker notes."
    },
    {
      "type": "stats",
      "title": "Key Metrics",
      "stats": [
        {"value": "95%", "label": "Accuracy Rate"},
        {"value": "2.5M", "label": "Users Worldwide"},
        {"value": "40%", "label": "Cost Reduction"}
      ],
      "notes": "Speaker notes."
    },
    {
      "type": "closing",
      "title": "Thank You",
      "subtitle": "Questions & Discussion"
    }
  ]
}"""


def generate_presentation_content(
    topic: str,
    num_slides: int = 10,
    api_key: str | None = None,
) -> dict:
    """
    Generate structured presentation content using Gemini API.
    
    Args:
        topic: The presentation topic.
        num_slides: Target number of slides (approximate).
        api_key: Gemini API key. Falls back to GEMINI_API_KEY env var.
    
    Returns:
        Parsed JSON dict with presentation structure.
    """
    key = api_key or os.environ.get("GEMINI_API_KEY")
    if not key:
        console.print("[bold red]Error:[/] No Gemini API key found.")
        console.print("Set GEMINI_API_KEY in your .env file or pass --api-key.")
        raise SystemExit(1)

    client = genai.Client(api_key=key)

    user_prompt = (
        f"Create a {num_slides}-slide presentation about: {topic}\n\n"
        f"Make it professional, insightful, and visually structured. "
        f"Use a mix of slide types (content, stats, comparison, section dividers) "
        f"to keep the audience engaged."
    )

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            response_mime_type="application/json",
            temperature=0.8,
        ),
    )

    try:
        data = json.loads(response.text)
    except json.JSONDecodeError as e:
        console.print(f"[bold red]Error parsing LLM response:[/] {e}")
        console.print("[dim]Raw response:[/]")
        console.print(response.text[:500])
        raise SystemExit(1)

    # Validate basic structure
    if "slides" not in data or not isinstance(data["slides"], list):
        console.print("[bold red]Error:[/] LLM response missing 'slides' array.")
        raise SystemExit(1)

    if len(data["slides"]) < 2:
        console.print("[bold red]Error:[/] LLM generated too few slides.")
        raise SystemExit(1)

    return data


# ─── MOCK DATA (for testing without API) ──────────────────────────────────────

MOCK_PRESENTATION = {
    "title": "The Future of Artificial Intelligence",
    "subtitle": "Transforming Industries & Reshaping Society",
    "slides": [
        {
            "type": "title",
            "title": "The Future of Artificial Intelligence",
            "subtitle": "Transforming Industries & Reshaping Society",
        },
        {
            "type": "content",
            "title": "What is Artificial Intelligence?",
            "bullets": [
                "Machines that simulate human cognitive functions",
                "Encompasses ML, deep learning, NLP, and computer vision",
                "From rule-based systems to neural network architectures",
                "Goal: augment human capability, not replace it",
            ],
            "notes": "AI is a broad field encompassing many sub-disciplines.",
        },
        {
            "type": "stats",
            "title": "AI by the Numbers",
            "stats": [
                {"value": "$1.8T", "label": "Global AI Market by 2030"},
                {"value": "97M", "label": "New Jobs Created by AI"},
                {"value": "77%", "label": "Companies Using or Exploring AI"},
                {"value": "40%", "label": "Productivity Gains with AI Adoption"},
            ],
            "notes": "The economic impact of AI is staggering and growing.",
        },
        {
            "type": "section",
            "title": "Industry Impact",
            "subtitle": "How AI is Transforming Key Sectors",
        },
        {
            "type": "content",
            "title": "AI in Healthcare",
            "bullets": [
                "Early disease detection through medical imaging analysis",
                "Drug discovery accelerated from years to months",
                "Personalized treatment plans based on genetic data",
                "Virtual health assistants for 24/7 patient support",
            ],
            "notes": "Healthcare is one of the most impactful applications of AI.",
        },
        {
            "type": "comparison",
            "title": "Traditional vs AI-Powered Approach",
            "left_heading": "Traditional Methods",
            "left_points": [
                "Manual data analysis",
                "Rule-based decision making",
                "Limited scalability",
                "Reactive problem solving",
            ],
            "right_heading": "AI-Powered Methods",
            "right_points": [
                "Automated pattern recognition",
                "Data-driven decisions",
                "Infinitely scalable",
                "Predictive problem prevention",
            ],
            "notes": "AI fundamentally changes how organizations operate.",
        },
        {
            "type": "section",
            "title": "Challenges & Ethics",
            "subtitle": "Navigating the Complexities of AI",
        },
        {
            "type": "content",
            "title": "Ethical Considerations",
            "bullets": [
                "Algorithmic bias and fairness in AI systems",
                "Data privacy and consent in training datasets",
                "Transparency and explainability of AI decisions",
                "Workforce displacement and reskilling needs",
                "Autonomous weapons and dual-use concerns",
            ],
            "notes": "Ethics must be at the forefront of AI development.",
        },
        {
            "type": "content",
            "title": "The Road Ahead",
            "bullets": [
                "Multimodal AI blending text, vision, and audio",
                "Edge AI bringing intelligence to devices",
                "AI regulation frameworks taking shape globally",
                "Human-AI collaboration as the new paradigm",
            ],
            "notes": "The next 5 years will be pivotal for AI adoption.",
        },
        {
            "type": "closing",
            "title": "Thank You",
            "subtitle": "Questions & Discussion",
        },
    ],
}


def get_mock_presentation() -> dict:
    """Return mock presentation data for testing."""
    return MOCK_PRESENTATION
