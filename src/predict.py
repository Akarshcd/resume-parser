"""
Use trained NER model to extract entities from resumes
"""
import spacy
import json
from pathlib import Path

MODEL_PATH = "models/resume_ner/model-best"

def load_model():
    """Load the trained spaCy model"""
    try:
        nlp = spacy.load(MODEL_PATH)
        print(f"✅ Model loaded from: {MODEL_PATH}")
        return nlp
    except OSError:
        print(f"❌ Model not found at {MODEL_PATH}")
        print("Please train the model first using: python src/train.py")
        return None

def extract_entities(text, nlp):
    """
    Extract entities from resume text

    Args:
        text: Resume text
        nlp: Trained spaCy model

    Returns:
        Dictionary of extracted entities
    """
    doc = nlp(text)

    # Group entities by label
    entities = {}
    for ent in doc.ents:
        label = ent.label_
        if label not in entities:
            entities[label] = []
        entities[label].append({
            "text": ent.text,
            "start": ent.start_char,
            "end": ent.end_char
        })

    return entities

def format_resume_data(entities):
    """
    Convert extracted entities to structured resume format

    Args:
        entities: Dictionary of entities grouped by label

    Returns:
        Formatted resume dictionary
    """
    resume = {
        "Applicant Name": entities.get("NAME", [{}])[0].get("text", ""),
        "Email of Applicant": entities.get("EMAIL", [{}])[0].get("text", ""),
        "Phone Number": entities.get("PHONE", [{}])[0].get("text", ""),
        "Highest Educational Qualification": "",
        "Years of Experience": "",
        "City / Country": entities.get("LOCATION", [{}])[0].get("text", ""),
        "Skills": [s["text"] for s in entities.get("SKILLS", [])],
        "Companies": [c["text"] for c in entities.get("COMPANY", [])],
        "Projects": [p["text"] for p in entities.get("PROJECT", [])]
    }

    # Combine education details
    degrees = [d["text"] for d in entities.get("DEGREE", [])]
    universities = [u["text"] for u in entities.get("UNIVERSITY", [])]
    if degrees and universities:
        resume["Highest Educational Qualification"] = f"{degrees[0]} from {universities[0]}"
    elif degrees:
        resume["Highest Educational Qualification"] = degrees[0]

    # Extract years of experience
    exp_years = entities.get("EXPERIENCE_YEARS", [])
    if exp_years:
        resume["Years of Experience"] = exp_years[0]["text"]

    return resume

def parse_resume(pdf_path, nlp):
    """
    Complete pipeline to parse resume

    Args:
        pdf_path: Path to PDF resume
        nlp: Trained spaCy model

    Returns:
        Structured resume data
    """
    import pdfplumber

    # Extract text from PDF
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    # Extract entities
    entities = extract_entities(text, nlp)

    # Format as structured data
    resume_data = format_resume_data(entities)

    return resume_data, entities

def demo():
    """Demo the model on a sample resume"""
    nlp = load_model()
    if nlp is None:
        return

    # Test on a sample text file
    sample_file = "data/labeled/raw_text/NISHIKANTA BADYAKAR_CIVIL ENGINEERING  - 89.NISHIKANTA BADYAKAR.txt"

    if Path(sample_file).exists():
        with open(sample_file, 'r', encoding='utf-8') as f:
            text = f.read()

        print("\n" + "=" * 60)
        print("📄 Testing on sample resume...")
        print("=" * 60)

        entities = extract_entities(text, nlp)

        print("\n🎯 Extracted Entities:")
        for label, items in entities.items():
            print(f"\n{label}:")
            for item in items:
                print(f"  - {item['text']}")

        print("\n" + "=" * 60)
        print("📋 Structured Output:")
        print("=" * 60)
        resume_data = format_resume_data(entities)
        print(json.dumps(resume_data, indent=2, ensure_ascii=False))

    else:
        print(f"Sample file not found: {sample_file}")

if __name__ == "__main__":
    demo()
