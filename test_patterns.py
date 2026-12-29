from pathlib import Path
from templates.hook_variants import render_hook
from tools.decorations import PATTERNS


OUTPUT_DIR = Path("output/patterns")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


slide = {
    "slide_number": 1,
    "heading": "Your Business Sleeps. AI Doesn't.",
    "description": (
        "Keep customer conversations going, "
        "even after business hours."
    )
}


design = {
    "slide_number": 1,
    "template": "bold_hook",
    "background": "light",
    "alignment": "left",
    "accent_color": "purple",
    "highlight_text": "AI Doesn't."
}


print("\nGenerating Design Variations...\n")


for pattern in PATTERNS:

    design["decoration"] = pattern

    image = render_hook(slide, design)

    file_path = OUTPUT_DIR / f"{pattern}.png"

    image.save(file_path)

    print(f"✅ Generated: {pattern}.png")


print("\nAll designs generated successfully!")
print(f"Output Folder: {OUTPUT_DIR.resolve()}")