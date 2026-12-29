from config.design_config import FONTS, LOGOS
from PIL import Image, ImageFont

print("\nChecking Fonts...\n")

for name, path in FONTS.items():

    if path.exists():
        ImageFont.truetype(str(path), 40)
        print(f"✅ {name} font loaded")
    else:
        print(f"❌ Missing: {path.name}")


print("\nChecking Logos...\n")

for name, path in LOGOS.items():

    if path.exists():

        logo = Image.open(path)

        print(f"✅ {name} logo loaded")
        print("Size:", logo.size)
        print("Mode:", logo.mode)

    else:
        print(f"❌ Missing: {path.name}")