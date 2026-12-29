from templates.hook_template import render_hook
from config.design_config import OUTPUT_DIR


image = render_hook()

output_path = OUTPUT_DIR / "slide_01.png"

image.convert("RGB").save(
    output_path,
    quality=100
)

print("✅ Instagram post generated successfully!")
print("Saved at:", output_path)

image.show()