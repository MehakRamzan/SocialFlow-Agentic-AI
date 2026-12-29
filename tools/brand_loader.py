import json
from pathlib import Path


def load_brand_data():
    file_path = Path(__file__).resolve().parent.parent / "data" / "brand.json"

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)