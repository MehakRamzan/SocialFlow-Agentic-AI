"""SocialFlow: reusable light-theme artwork for the 888 x 468 cover slot."""
from math import cos, sin, pi, exp
from pathlib import Path
from typing import Literal, get_args
from zlib import crc32
from PIL import Image, ImageDraw, ImageFont

Decoration = Literal["waves", "circles", "dot_grid", "abstract",
                     "gradient", "diagonal", "typography", "cards"]
PATTERNS = get_args(Decoration)
PAPER, INK, PURPLE, GOLD = "#FFF9F1", "#310E36", "#8A0ED4", "#FFCC00"
LILAC = "#D6BBFC"
FONT = Path(__file__).resolve().parents[1] / "assets/fonts/Poppins-Bold.ttf"


def choose_pattern(slide, design):
    name = design.get("decoration")
    if name in PATTERNS:
        return name
    # Keep an old saved post reproducible when no decoration field exists.
    options = PATTERNS[:6]
    return options[crc32(slide["heading"].encode("utf8")) % len(options)]


def draw_decoration(canvas, slide, design, box=(96,680,984,1148)):
    """Paste into the given 1080-unit box on a normal or supersampled canvas."""
    name = choose_pattern(slide, design)
    s = 3
    def xy(*numbers):
        return tuple(round(v*s) for v in numbers)
    art = Image.new("RGB",xy(888,468),PAPER)
    d = ImageDraw.Draw(art)

    def circle(x,y,r,color,stroke=0):
        bounds = xy(x-r,y-r,x+r,y+r)
        if stroke:
            d.ellipse(bounds,outline=color,width=round(stroke*s))
        else:
            d.ellipse(bounds,fill=color)

    def line(points, color, width):
        d.line([xy(*p) for p in points],fill=color,width=round(width*s),joint="curve")

    if name == "waves":
        circle(660,99,75,GOLD)
        for y0,offset,span,amp,shift,count in [(880,75,935,78,-245,24),
                                              (1070,673,1530,90,-327,22)]:
            for i in range(count):
                t = i/(count-1)
                path = []
                for x in range(-2,1084,2):
                    y = y0+188*t+116*t*t-amp*cos(2*pi*(x-offset-shift*t)/span)-.035*x
                    path.append((x*888/1080,(y-650)*468/570))
                if not i:
                    d.polygon([xy(*p) for p in path]+[xy(890,470),xy(-2,470)],fill=PAPER)
                line(path,PURPLE,2.2)

    elif name == "circles":
        for r in range(54,530,18):
            circle(260,232,r,PURPLE,2.6)
        circle(260,232,32,INK)
        circle(655,232,112,GOLD)
        circle(655,232,20,INK)

    elif name == "dot_grid":
        for i in range(32):
            for j in range(16):
                x,y = 17+27.55*i, 22+28*j
                radius = 1.5 + 11*exp(-((y-230-115*sin(x/120))/108)**2)
                circle(x,y,radius, PURPLE if i<24 else INK)
        circle(665,131,65,GOLD)

    elif name == "abstract":
        # Overlapping geometric petals
        for x,c in [(0,INK),(222,PURPLE),(444,LILAC),(666,GOLD)]:
            d.pieslice(xy(x,12,x+444,456),90,270,fill=c)
        for x,c in [(222,LILAC),(444,GOLD),(666,INK)]:
            d.pieslice(xy(x-444,12,x,456),270,360,fill=c)
        circle(666,234,37,PAPER)

    elif name == "gradient":
        small = Image.new("RGB",(222,117))
        pixels = []
        for j in range(117):
            for i in range(222):
                x,y=i/221,j/116
                w=exp(-((y-.59-.22*sin(6*x))/ .27)**2)
                v=exp(-((x-.56)/.38)**2)
                pixels.append(tuple(round(a+(b-a)*w) for a,b in zip(
                    (255,249,241),(183-99*v,68-55*v,255-62*v))))
        small.putdata(pixels)
        art=small.resize(art.size,Image.Resampling.BICUBIC)
        d=ImageDraw.Draw(art)
        circle(673,115,81,GOLD)
        line([(x,280+87*sin(6*x/888)) for x in range(889)],PAPER,3)

    elif name == "diagonal":
        for i in range(11):
            x=44+i*66
            y=413-i*32
            line([(x,500),(x+172,y-80)], PURPLE if i<8 else INK,34)
        line([(596,47),(855,47),(855,306)],GOLD,42)
        line([(543,359),(855,47)],GOLD,42)

    elif name == "typography":
        text = " ".join(slide.get("description","").split())
        if not text:
            raise ValueError("Typography requires slide description.")
        for size in range(68,21,-2):
            face = ImageFont.truetype(str(FONT),size*s)
            rows = []
            for word in text.split():
                if rows and face.getlength(rows[-1]+" "+word) <= 815*s:
                    rows[-1]+=" "+word
                else:
                    rows.append(word)
            if len(rows)*size*1.3<400 and all(face.getlength(r)<=815*s for r in rows):
                break
        else:
            raise ValueError("Shorten the description for typography.")
        d.rounded_rectangle(xy(0,47,13,421),radius=6*s,fill=GOLD)
        for i,row in enumerate(rows):
            y=234+(i-(len(rows)-1)/2)*size*1.3
            d.text(xy(52,y),row,font=face,fill=PURPLE if i==len(rows)-1 else INK,anchor="lm")

    elif name == "cards":
        # No invented marketing copy. The three panels use hand-drawn icons.
        for i,color in enumerate((LILAC,PURPLE,GOLD)):
            x=302*i
            y=(100,52,4)[i]
            d.rounded_rectangle(xy(x,y,x+284,y+362),radius=36*s,fill=color)
            cx,cy=x+142,y+181
            if i==0:
                d.rounded_rectangle(xy(cx-70,cy-58,cx+70,cy+43),radius=30*s,outline=INK,width=9*s)
                line([(cx-23,cy+43),(cx-44,cy+70)],INK,9)
                for dx in (-30,0,30):
                    circle(cx+dx,cy-7,7,INK)
            elif i==1:
                d.polygon([xy(cx+a,cy+b) for a,b in ((14,-90),(-62,12),(-8,12),(-18,90),(62,-12),(5,-12))],fill=PAPER)
            else:
                circle(cx,cy,79,INK,9)
                line([(cx-41,cy),(cx-11,cy+28),(cx+43,cy-31)],INK,10)

    scale=canvas.width/1080
    left,top,right,bottom=[round(n*scale) for n in box]
    canvas.paste(art.resize((right-left,bottom-top),Image.Resampling.LANCZOS),(left,top))
    return name
