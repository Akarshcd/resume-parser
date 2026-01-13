"""
Convert Label Studio annotations to spaCy training format
"""
import json
import random
from pathlib import Path

LABEL_STUDIO_EXPORT = "data/label_studio_export.json"
TRAIN_DATA_OUTPUT = "data/training/train.spacy"
DEV_DATA_OUTPUT = "data/training/dev.spacy"

def convert_label_studio_to_spacy(input_file, train_output, dev_output, split_ratio=0.8):
    """
    Convert Label Studio JSON export to spaCy binary format

    Args:
        input_file: Path to Label Studio export JSON
        train_output: Path to save training data
        dev_output: Path to save dev/validation data
        split_ratio: Train/dev split ratio (default 80/20)
    """
    import spacy
    from spacy.tokens import DocBin

    # Load blank spaCy model
    nlp = spacy.blank("en")

    # Load Label Studio annotations
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    train_docs = []
    dev_docs = []

    print(f"📥 Processing {len(data)} annotated documents...")

    for item in data:
        # Extract text and annotations
        text = item['data']['text']

        # Skip if no annotations
        if 'annotations' not in item or len(item['annotations']) == 0:
            continue

        annotations = item['annotations'][0]['result']

        # Create spaCy Doc
        doc = nlp.make_doc(text)
        entities = []

        for annotation in annotations:
            if annotation['type'] == 'labels':
                start = annotation['value']['start']
                end = annotation['value']['end']
                label = annotation['value']['labels'][0]

                # Create entity span
                span = doc.char_span(start, end, label=label, alignment_mode='expand')
                if span is not None:
                    entities.append(span)

        # Add entities to doc
        doc.ents = entities

        # Split train/dev
        if random.random() < split_ratio:
            train_docs.append(doc)
        else:
            dev_docs.append(doc)

    # Save as spaCy binary format
    train_db = DocBin(docs=train_docs)
    dev_db = DocBin(docs=dev_docs)

    Path(train_output).parent.mkdir(parents=True, exist_ok=True)
    train_db.to_disk(train_output)
    dev_db.to_disk(dev_output)

    print(f"✅ Conversion complete!")
    print(f"   Training samples: {len(train_docs)}")
    print(f"   Dev samples: {len(dev_docs)}")
    print(f"   📁 Train: {train_output}")
    print(f"   📁 Dev: {dev_output}")

if __name__ == "__main__":
    convert_label_studio_to_spacy(
        LABEL_STUDIO_EXPORT,
        TRAIN_DATA_OUTPUT,
        DEV_DATA_OUTPUT
    )
