from pathlib import Path


# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent

ASSETS_DIR = BASE_DIR / "assets"
FONTS_DIR = ASSETS_DIR / "fonts"
LOGO_DIR = ASSETS_DIR / "logo"
IMAGES_DIR = ASSETS_DIR / "images"
OUTPUT_DIR = BASE_DIR / "outputs"


# Instagram dimensions
WIDTH = 1080
HEIGHT = 1350

MARGIN = 80


# Brand colors
COLORS = {
    "dark": "#0A0A0A",
    "light": "#F8F8F8",
    "white": "#FFFFFF",
    "purple": "#B13BFF",
    "deep_purple": "#6410A8",
    "yellow": "#FFCC00",
    "gray": "#B8B8B8",
    "dark_gray": "#343434"
}


# Typography
FONTS = {
    "regular": FONTS_DIR / "Poppins-Regular.ttf",
    "medium": FONTS_DIR / "Poppins-Medium.ttf",
    "semibold": FONTS_DIR / "Poppins-SemiBold.ttf",
    "bold": FONTS_DIR / "Poppins-Bold.ttf"
}



# Brand Logos
LOGOS = {
    "white": LOGO_DIR / "pixlonex_white.png",
    "purple": LOGO_DIR / "pixlonex_purple.png"
}


# Create output directory
OUTPUT_DIR.mkdir(exist_ok=True)