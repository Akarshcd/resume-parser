"""
Setup script to prepare data for Label Studio annotation
"""
import json
from pathlib import Path

# ✅ CORRECT PATH (matches your project)
RAW_TEXT_DIR = Path("data/raw/txt")

# ✅ Where JSON should be saved
OUTPUT_JSON = Path("data/annotated/label_studio_import.json")
OUTPUT_JSON.parent.mkdir(parents=True, exist_ok=True)

def prepare_label_studio_data():
    tasks = []

    for txt_file in RAW_TEXT_DIR.glob("*.txt"):
        with open(txt_file, "r", encoding="utf-8") as f:
            text = f.read()

        if text.strip():  # safety check
            tasks.append({
                "data": {
                    "text": text
                }
            })

    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)

    print(f"✅ Created {len(tasks)} tasks")
    print(f"📁 Saved to: {OUTPUT_JSON}")

if __name__ == "__main__":
    prepare_label_studio_data()

