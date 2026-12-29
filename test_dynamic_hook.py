from templates.dynamic_hook import render_hook
from config.design_config import OUTPUT_DIR
from templates.hook_variants import render_hook

slide = {
    "slide_number": 1,
    "heading": "Who Answers Your Website at 2 AM?",
    "description": "Your customers are always online."
}

design = {
    "slide_number": 1,
    "template": "bold_hook",
    "alignment": "left",
    "highlight_text": "2 AM"
}


design["decoration"] = "cards"
image = render_hook(slide, design)

output_path = OUTPUT_DIR / "dynamic_slide.png"

image.save(output_path)

print("✅ Dynamic slide generated successfully")
print("Saved at:", output_path)

image.show()