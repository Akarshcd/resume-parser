# json_to_spacy_simple.py
import json
import spacy
from spacy.tokens import DocBin
from spacy.util import filter_spans
from pathlib import Path

# ✅ CORRECT PATH (based on your folder)
INPUT_JSON = "data/annotated/resume_annotations_60.json"
OUTPUT_SPACY = "data/training/all.spacy"

def convert():
    print("Loading JSON from:", INPUT_JSON)

    nlp = spacy.blank("en")

    with open(INPUT_JSON, "r", encoding="utf-8") as f:
        data = json.load(f)

    print("Total tasks in JSON:", len(data))

    docs = []

    for item in data:
        text = item.get("data", {}).get("text", "")
        if not text:
            continue

        results = []
        for ann in item.get("annotations", []):
            results.extend(ann.get("result", []))

        if not results:
            continue

        doc = nlp.make_doc(text)
        spans = []

        for r in results:
            if r.get("type") == "labels":
                value = r.get("value", {})
                start = value.get("start")
                end = value.get("end")
                labels = value.get("labels")

                if start is None or end is None or not labels:
                    continue

                span = doc.char_span(start, end, label=labels[0], alignment_mode="expand")
                if span:
                    spans.append(span)

        if not spans:
            continue

        doc.ents = filter_spans(spans)
        docs.append(doc)

    Path(OUTPUT_SPACY).parent.mkdir(parents=True, exist_ok=True)
    DocBin(docs=docs).to_disk(OUTPUT_SPACY)

    print("✅ Conversion complete")
    print("Total docs written:", len(docs))
    print("Output file:", OUTPUT_SPACY)

if __name__ == "__main__":
    convert()
