"""
Convert Label Studio annotations to spaCy training format
"""

import json
import random
from pathlib import Path
import spacy
from spacy.tokens import DocBin
from spacy.util import filter_spans


# ===== PATHS =====
LABEL_STUDIO_EXPORT = "data/annotated/resume_annotations_60.json"
TRAIN_DATA_OUTPUT = "data/training/train.spacy"
DEV_DATA_OUTPUT = "data/training/dev.spacy"


def convert_label_studio_to_spacy(
    input_file,
    train_output,
    dev_output,
    split_ratio=0.8
):
    # Create blank spaCy pipeline
    nlp = spacy.blank("en")

    # Load Label Studio export
    with open(input_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    train_docs = []
    dev_docs = []

    print(f"📥 Total resumes in JSON: {len(data)}")

    for idx, item in enumerate(data, start=1):
        text = item.get("data", {}).get("text", "")
        if not text:
            continue

        # Collect ALL annotations
        annotations = []
        for ann in item.get("annotations", []):
            annotations.extend(ann.get("result", []))

        if not annotations:
            continue

        doc = nlp.make_doc(text)
        spans = []

        for a in annotations:
            if a.get("type") != "labels":
                continue

            value = a.get("value", {})
            start = value.get("start")
            end = value.get("end")
            labels = value.get("labels")

            if start is None or end is None or not labels:
                continue

            # 🔧 FIX: Trim leading & trailing whitespace
            while start < end and text[start].isspace():
                start += 1

            while end > start and text[end - 1].isspace():
                end -= 1

            if start >= end:
                continue

            span = doc.char_span(
                start,
                end,
                label=labels[0],
                alignment_mode="expand"
            )

            if span:
                spans.append(span)

        if not spans:
            continue

        # ✅ Remove overlapping entities
        filtered_spans = filter_spans(spans)
        if not filtered_spans:
            continue

        doc.ents = filtered_spans

        # 🔀 Train / Dev split
        if random.random() < split_ratio:
            train_docs.append(doc)
        else:
            dev_docs.append(doc)

    # Save spaCy binaries
    Path(train_output).parent.mkdir(parents=True, exist_ok=True)

    DocBin(docs=train_docs).to_disk(train_output)
    DocBin(docs=dev_docs).to_disk(dev_output)

    print("✅ Conversion complete")
    print(f"🟢 Train docs: {len(train_docs)}")
    print(f"🔵 Dev docs: {len(dev_docs)}")


if __name__ == "__main__":
    convert_label_studio_to_spacy(
        LABEL_STUDIO_EXPORT,
        TRAIN_DATA_OUTPUT,
        DEV_DATA_OUTPUT
    )
