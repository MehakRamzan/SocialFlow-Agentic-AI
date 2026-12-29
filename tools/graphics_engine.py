from PIL import Image, ImageDraw, ImageFont

from config.design_config import (
    WIDTH,
    HEIGHT,
    MARGIN,
    COLORS,
    FONTS,
    LOGOS,
    OUTPUT_DIR
)

def get_font(style, size):

    return ImageFont.truetype(
        str(FONTS[style]),
        size
    )


def create_background(background):

    image = Image.new(
        "RGBA",
        (WIDTH, HEIGHT),
        COLORS[background]
    )

    return image


def add_logo(image, background):

    logo_type = "purple" if background == "light" else "white"

    logo = Image.open(LOGOS[logo_type]).convert("RGBA")

    bbox = logo.getchannel("A").getbbox()

    if bbox:
        logo = logo.crop(bbox)

    logo.thumbnail(
        (210, 75),
        Image.Resampling.LANCZOS
    )

    image.alpha_composite(
        logo,
        (MARGIN, 75)
    )

    return image


def add_footer(image, background, slide_number, total=5):

    draw = ImageDraw.Draw(image)

    text_color = (
        COLORS["dark_gray"]
        if background == "light"
        else COLORS["white"]
    )

    # Slide counter
    draw.text(
        (MARGIN, HEIGHT - 100),
        f"{slide_number:02d} / {total:02d}",
        font=get_font("medium", 26),
        fill=text_color,
        anchor="lm"
    )

    # Progress indicators
    start_x = WIDTH - MARGIN - 184

    for i in range(total):

        color = (
            COLORS["yellow"]
            if i == slide_number - 1
            else text_color
        )

        x = start_x + i * 40

        draw.rounded_rectangle(
            (x, HEIGHT - 105, x + 24, HEIGHT - 97),
            radius=4,
            fill=color
        )

    return image