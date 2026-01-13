"""
Setup script to prepare data for Label Studio annotation
"""
import os
import json

RAW_TEXT_DIR = "data/labeled/raw_text"
LABEL_STUDIO_OUTPUT = "data/label_studio_import.json"

def prepare_label_studio_data():
    """Convert text files to Label Studio import format"""
    tasks = []

    for filename in os.listdir(RAW_TEXT_DIR):
        if filename.endswith('.txt'):
            filepath = os.path.join(RAW_TEXT_DIR, filename)

            with open(filepath, 'r', encoding='utf-8') as f:
                text = f.read()

            # Create task for Label Studio
            task = {
                "data": {
                    "text": text,
                    "filename": filename
                }
            }
            tasks.append(task)

    # Save as JSON for Label Studio import
    with open(LABEL_STUDIO_OUTPUT, 'w', encoding='utf-8') as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)

    print(f"✅ Created {len(tasks)} tasks for annotation")
    print(f"📁 Saved to: {LABEL_STUDIO_OUTPUT}")
    print(f"\nNext steps:")
    print("1. Run: label-studio start")
    print("2. Create new project")
    print("3. Import the JSON file")
    print("4. Start annotating!")

if __name__ == "__main__":
    prepare_label_studio_data()
