import spacy
import re
nlp = spacy.load("output")

# ---------- RULES ----------

def extract_name_rule(text):
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    if not lines:
        return None
    first = lines[0]
    caps = sum(1 for w in first.split() if w[0].isupper())
    return first if 2 <= caps <= 4 else None


def extract_email_rule(text):
    match = re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
    return match.group() if match else None


def extract_university_rule(text):
    for line in text.split("\n"):
        if "university" in line.lower():
            return line.strip()
    return None


# ---------- NER ----------

def extract_with_ner(text):
    doc = nlp(text)
    entities = {}
    for ent in doc.ents:
        if ent.label_ not in entities:
            entities[ent.label_] = ent.text
    return entities


# ---------- COMBINE ----------

def parse_resume(text):
    entities = extract_with_ner(text)

    if "NAME" not in entities:
        name = extract_name_rule(text)
        if name:
            entities["NAME"] = name

    if "EMAIL" not in entities:
        email = extract_email_rule(text)
        if email:
            entities["EMAIL"] = email

    if "UNIVERSITY" not in entities:
        uni = extract_university_rule(text)
        if uni:
            entities["UNIVERSITY"] = uni

    return entities


# ---------- PDF ENTRY ----------

if __name__ == "__main__":
    txt_path = "data/raw/txt/ujjal cv - Ujjal Baskey.txt"
    import os
    print("File exists:", os.path.exists(txt_path))

    with open(txt_path, "r", encoding="utf-8") as f:
        text = f.read()

    result = parse_resume(text)

    print("\n📄 Extracted Entities:\n")
    for k, v in result.items():
        print(k, "->", v)



