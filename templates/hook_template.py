from PIL import ImageDraw

from config.design_config import (
    WIDTH,
    HEIGHT,
    MARGIN,
    COLORS
)

from tools.graphics_engine import (
    create_background,
    get_font,
    add_logo,
    add_footer
)


def render_hook():

    image = create_background("dark")

    draw = ImageDraw.Draw(image)

    # Add branding
    image = add_logo(image, "dark")

    # Category label
    draw.text(
        (MARGIN, 310),
        "AI AUTOMATION",
        font=get_font("semibold", 29),
        fill=COLORS["purple"]
    )

    # Accent line
    draw.rounded_rectangle(
        (MARGIN, 375, MARGIN + 95, 385),
        radius=5,
        fill=COLORS["yellow"]
    )

    # Main heading
    draw.text(
        (MARGIN, 430),
        "Your Business",
        font=get_font("bold", 108),
        fill=COLORS["white"]
    )

    draw.text(
        (MARGIN, 565),
        "Sleeps.",
        font=get_font("bold", 108),
        fill=COLORS["white"]
    )

    # Highlighted heading
    draw.text(
        (MARGIN, 700),
        "AI Doesn't.",
        font=get_font("bold", 120),
        fill=COLORS["yellow"]
    )

    # Supporting description
    draw.multiline_text(
        (MARGIN, 925),
        "Keep customer conversations going,\neven after business hours.",
        font=get_font("regular", 39),
        fill=COLORS["gray"],
        spacing=12
    )

    # Footer
    image = add_footer(image, "dark", 1)

    return image
