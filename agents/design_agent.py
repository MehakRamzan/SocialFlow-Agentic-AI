"""Single illustrated cover followed by four matching editorial pages."""
from uuid import uuid4
from PIL import Image, ImageDraw
from config.design_config import OUTPUT_DIR, COLORS, LOGOS, WIDTH, HEIGHT
from tools.decorations import PATTERNS
from tools.design_utils import render_cover, text_block, PAD, font

PAGES = [
    ("bold_hook", "Cover"),
    ("problem", "The problem"),
    ("solution", "The solution"),
    ("benefits", "The benefits"),
    ("cta", "Next step"),
]


def indexed(rows):
    mapping = {row["slide_number"]: row for row in rows}
    if len(rows) != 5 or set(mapping) != set(range(1, 6)):
        raise ValueError("Expected slide numbers 1 to 5 exactly once")
    return mapping


def render_inner(slide, design, label):
    """Use one light template for pages 2–5 regardless of the AI's styling."""
    page = slide["slide_number"]
    im = Image.new("RGB", (WIDTH, HEIGHT), COLORS["light"])
    draw = ImageDraw.Draw(im)
    purple, ink = COLORS["deep_purple"], COLORS["dark"]
    right = WIDTH - PAD
    with Image.open(LOGOS["purple"]) as src:
        logo = src.convert("RGBA")
    logo = logo.crop(logo.getchannel("A").getbbox())
    logo = logo.resize((202, round(202 * logo.height / logo.width)), Image.Resampling.LANCZOS)
    im.paste(logo, (PAD, PAD), logo)
    draw.text((right, PAD+20), "PIXLONEX  /  INSIGHTS", font=font(25), fill=ink, anchor="rm")
    # One small geometric signature, identical across the four reading pages.
    for i in range(3):
        x = PAD + i*33
        draw.ellipse((x, 292, x+24, 316), fill=(purple, COLORS["purple"], COLORS["yellow"])[i])
    draw.text((PAD+119, 304), label.upper(), font=font(30), fill=purple, anchor="lm")
    text_block(draw, slide["heading"], 356, 722, ink, False, 98, purple,
               design.get("highlight_text", ""))
    draw.rounded_rectangle((PAD+6, 758, PAD+130, 770), 6, fill=COLORS["yellow"])
    text_block(draw, slide["description"], 820, 1130, COLORS["dark_gray"],
               False, 48, style="regular")
    y = HEIGHT-PAD-20
    draw.text((PAD, y), f"{page:02} / 05", font=font(27), fill=ink, anchor="lm")
    for i in range(5):
        x = WIDTH//2-85+i*36
        draw.rounded_rectangle((x, y-4, x+24, y+4), 4,
                               fill=purple if i==page-1 else COLORS["gray"])
    draw.text((right, y), "PIXLONEX" if page==5 else "Swipe  >",
              font=font(26), fill=ink, anchor="rm")
    return im


def design_agent(state):
    slides = indexed(state["content"]["slides"])
    designs = indexed(state["design_instructions"]["slides"])
    images = []
    for n, (template, label) in enumerate(PAGES, 1):
        plan = designs[n]
        if plan["template"] != template:
            raise ValueError(f"Expected {template} on slide {n}")
        if n == 1:
            if plan["decoration"] not in PATTERNS:
                raise ValueError("Unknown cover decoration")
            images.append(render_cover(slides[n], plan))
        else:
            images.append(render_inner(slides[n], plan, label))
    folder = OUTPUT_DIR / "carousels" / uuid4().hex
    folder.mkdir(parents=True)
    paths = []
    for n, image in enumerate(images, 1):
        path = folder / f"slide_{n:02}.png"
        image.save(path)
        paths.append(str(path))
    return {"generated_images": paths, "last_agent": "design"}
