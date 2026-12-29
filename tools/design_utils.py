"""Shared Pixlonex portrait layout. All coordinates are in output pixels."""
import re
from PIL import Image, ImageDraw, ImageFont
from config.design_config import COLORS, FONTS, LOGOS, WIDTH, HEIGHT, MARGIN
from tools.decorations import draw_decoration, PAPER

PAD = max(MARGIN, 96)
SPAN = WIDTH - 2 * PAD


def font(size, style="bold"):
    return ImageFont.truetype(str(FONTS[style]), size)


def text_block(draw, text, top, bottom, color, center, size,
               accent=None, highlight="", style="bold"):
    words = text.split()
    if not words:
        raise ValueError("Each slide needs a heading and description")
    clean = lambda s: re.sub(r"[^\w]", "", s.casefold())
    keys = list(map(clean, words))
    phrase = list(map(clean, highlight.split()))
    marked = set()
    if 0 < len(phrase) <= 3 and len(phrase) < len(words):
        for i in range(len(words)):
            if keys[i:i+len(phrase)] == phrase:
                marked = set(range(i, i+len(phrase)))
                break
    for px in range(size, 27, -2):
        face = font(px, style)
        space = face.getlength(" ")
        lengths = [face.getlength(w) for w in words]
        lines, width = [[]], 0
        for i, length in enumerate(lengths):
            if width and width + space + length > SPAN - 16:
                lines.append([])
                width = 0
            lines[-1].append(i)
            width += (space if width else 0) + length
        step = round(px * 1.22)
        if len(lines)*step <= bottom-top and max(lengths) <= SPAN-16:
            break
    else:
        raise ValueError(f"Shorten this text to fit: {text}")
    y = (top+bottom-(len(lines)-1)*step)/2
    for line in lines:
        length = sum(lengths[i] for i in line) + space*(len(line)-1)
        x = (WIDTH-length)/2 if center else PAD+6
        for i in line:
            fill = accent if accent and i in marked else color
            draw.text((round(x),round(y)),words[i],font=face,fill=fill,anchor="lm")
            x += lengths[i]+space
        y += step


def render_slide(slide, design, label, layout="standard"):
    theme = design["background"]
    light = theme == "light"
    bg = COLORS["deep_purple" if theme == "purple" else theme]
    ink = COLORS["dark" if light else "white"]
    accent = COLORS["deep_purple" if light else design["accent_color"]]
    if theme == "purple" and design["accent_color"] == "purple":
        accent = COLORS["yellow"]
    im = Image.new("RGB", (WIDTH, HEIGHT), bg)
    d = ImageDraw.Draw(im)
    center = design["alignment"] == "center"
    with Image.open(LOGOS["purple" if light else "white"]) as src:
        logo = src.convert("RGBA")
    logo = logo.crop(logo.getchannel("A").getbbox())
    logo = logo.resize((202, round(202*logo.height/logo.width)), Image.Resampling.LANCZOS)
    im.paste(logo, (PAD,PAD), logo)
    right = WIDTH-PAD
    d.text((right,PAD+20),label,font=font(25),anchor="rm",fill=ink)
    typo = design["decoration"] == "typography"
    # Keep the description visible exactly once, including on the cover.
    head, body, art_top = (195,490),(510,735),755
    if layout == "visual_first":
        head, body, art_top = (605,908),(930,1150),188
    elif layout == "split":
        head, body, art_top = (178,473),(914,1144),495
    if typo:
        head, body = (230,650),(714,1100)
        d.rounded_rectangle((PAD,672,right,681),4,fill=accent)
    else:
        # The existing pattern library draws onto warm paper.
        # Frame the artwork without distorting the original aspect ratio.
        h = 384
        panel = Image.new("RGB",(SPAN,h),PAPER)
        draw_decoration(panel, slide, design, (96,0,984,467))
        mask = Image.new("L",panel.size)
        ImageDraw.Draw(mask).rounded_rectangle((0,0,SPAN-1,h-1),34,fill=255)
        im.paste(panel,(PAD,art_top),mask)
    text_block(d,slide["heading"],*head,ink,center,114 if typo else 96,
               accent, design.get("highlight_text",""))
    text_block(d,slide["description"],*body,ink,center,58 if typo else 42,
               style="bold" if typo else "regular")
    n = slide["slide_number"]
    y = HEIGHT-PAD-20
    d.text((PAD,y),f"{n:02} / 05",font=font(27),fill=ink,anchor="lm")
    for i in range(5):
        x = WIDTH//2-85+i*36
        d.rounded_rectangle((x,y-4,x+24,y+4),4,fill=accent if i==n-1 else
                            COLORS["gray" if light else "dark_gray"])
    d.text((right,y),"PIXLONEX" if n==5 else "Swipe  >",font=font(26),fill=ink,anchor="rm")
    return im


def render_cover(slide, design):
    return render_slide(slide, design, "PIXLONEX  /  INSIGHTS")
