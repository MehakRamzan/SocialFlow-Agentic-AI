"""SocialFlow light cover. Put this module in templates/."""
from math import cos, pi
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
S = 3
W, H = 1080, 1350
PAD = 96
PAPER, INK, VIOLET, GOLD = "#FFF9F1", "#310E36", "#8A0ED4", "#FFCC00"


def font(size):
    return ImageFont.truetype(str(ROOT/"assets/fonts/Poppins-Bold.ttf"), size*S)


def point(x,y):
    return (round(x*S), round(y*S))


def landscape(draw):
    draw.ellipse((*point(710,680), *point(892,862)), fill=GOLD)
    def hill(y0, start, span, amplitude, shift, count):
        for n in range(count):
            t = n/(count-1)
            points = []
            for x in range(-2, W+3, 2):
                phase = 2*pi*(x-start-shift*t)/span
                y = y0 + 188*t + 116*t*t - amplitude*cos(phase) - 0.035*x
                points.append(point(x,y))
            if not n:
                draw.polygon(points+[point(W+2,H),point(-2,H)], fill=PAPER)
            draw.line(points, fill=VIOLET, width=round(S*2.6), joint="curve")
    hill(880, 75, 935, 78, -245, 24)
    hill(1070, 673, 1530, 90, -327, 22)
    draw.rectangle((0,1220*S,W*S,H*S), fill=PAPER)


def heading_layout(text, highlight):
    """Find up to three balanced lines and keep a highlighted phrase together."""
    import re
    from itertools import combinations

    words = text.split()
    if not words:
        raise ValueError("Slide heading is empty")
    def key(word):
        return re.sub(r"[^\w]", "", word.casefold())

    normalized = list(map(key, words))
    target = list(map(key, highlight.split()))
    n = len(words)
    # Ignore a highlight that covers the whole heading or isn't present.
    start, stop = max(0, n-1), n
    if 0 < len(target) <= 3 and len(target) < n:
        for i in range(n-len(target)+1):
            if normalized[i:i+len(target)] == target:
                start, stop = i, i+len(target)
                break

    probe = font(100)
    widths = [probe.getlength(w)/(100*S) for w in words]
    gap = probe.getlength(" ")/(100*S)
    choices = []
    for count in range(1, min(n, 3)+1):
        for cuts in combinations(range(1, n), count-1):
            edges = (0, *cuts, n)
            rows = list(zip(edges, edges[1:]))
            lengths = [sum(widths[a:b])+gap*(b-a-1) for a,b in rows]
            size = min(168, 443/(1.08*count), (W-2*PAD-10)/max(lengths))
            penalty = 0.14*(max(lengths)-min(lengths))/max(lengths)
            if any(start < cut < stop for cut in cuts):
                penalty += 0.18
            choices.append((size*(1-penalty), int(size), rows))
    _, size, rows = max(choices)
    while size >= 40:
        face = font(size)
        space = face.getlength(" ")
        if all(sum(face.getlength(w) for w in words[a:b]) +
               space*(b-a-1) <= (W-2*PAD-6)*S for a,b in rows):
            return words, rows, face, start, stop
        size -= 1
    raise ValueError("Heading too long. Shorten the copy.")


def headline(draw, text, highlight, alignment):
    words, rows, face, start, stop = heading_layout(text, highlight)
    step = round(face.size*1.08)
    baseline = 435*S - (len(rows)-1)*step/2 + face.size*0.30
    for row,(a,b) in enumerate(rows):
        gap = face.getlength(" ")
        length = sum(face.getlength(w) for w in words[a:b]) + gap*(b-a-1)
        x = (W*S-length)/2 if alignment == "center" else (PAD+3)*S
        for i in range(a,b):
            color = VIOLET if start <= i < stop else INK
            draw.text((round(x), round(baseline+row*step)), words[i],
                      font=face, fill=color, anchor="ls")
            x += face.getlength(words[i])+gap


def render_hook(slide, design, category="AI AUTOMATION"):
    if slide["slide_number"] != 1 or design["slide_number"] != 1:
        raise ValueError("This template expects slide 1 and its design.")
    if design["template"] != "bold_hook":
        raise ValueError("Expected a bold_hook design.")
    if font(26).getlength(category) > 645*S:
        raise ValueError("Shorten the category label.")
    image = Image.new("RGB",point(W,H),PAPER)
    d = ImageDraw.Draw(image)
    with Image.open(ROOT/"assets/logo/pixlonex_purple.png") as source:
        logo = source.convert("RGBA")
    logo = logo.crop(logo.getchannel("A").getbbox())
    logo = logo.resize(point(198,198*logo.height/logo.width),Image.Resampling.LANCZOS)
    image.paste(logo,point(PAD,PAD),logo)
    d.text(point(W-PAD,PAD+20),category,font=font(26),fill=INK,anchor="rm")
    headline(d, slide["heading"], design.get("highlight_text", ""), design.get("alignment", "left"))
    art = Image.new("RGB", point(W,H), PAPER)
    landscape(ImageDraw.Draw(art))
    strip = art.crop((0,650*S,W*S,1220*S))
    strip = strip.resize(point(W-2*PAD,(W-2*PAD)*570/W),Image.Resampling.LANCZOS)
    image.paste(strip,point(PAD,680))
    d.text(point(PAD,H-PAD-18),"01 / 05",font=font(29),fill=INK,anchor="lm")
    d.text(point(W-PAD-78,H-PAD-18),"Swipe",font=font(30),fill=INK,anchor="rm")
    d.line([point(W-PAD-58,H-PAD-18),point(W-PAD-2,H-PAD-18)],fill=INK,width=4*S)
    d.line([point(W-PAD-18,H-PAD-34),point(W-PAD-2,H-PAD-18),point(W-PAD-18,H-PAD-2)],fill=INK,width=4*S)
    return image.resize((W,H),Image.Resampling.LANCZOS)
