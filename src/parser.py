import spacy
import pdfplumber
import re
from typing import Dict, List

# LOAD spaCy MODEL

nlp = spacy.load("output")


# MAIN PARSER FUNCTION

def parse_resume(pdf_path: str) -> Dict[str, List]:
    """
    Parse a resume PDF and return structured data.
    """

    # PDF -> TEXT
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    # EMAIL (REGEX)

    email_regex = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    emails = set(re.findall(email_regex, text))

    # PHONE (UNIVERSAL RULE)

    clean_text = text
    clean_text = re.sub(r"[\(\)\-\.]", " ", clean_text)
    clean_text = re.sub(r"\s+", " ", clean_text)

    phone_regex = r"""
    (?<!\d)
    (?:\+?\d{1,3}\s*)?
    (?:\(?\d{2,5}\)?\s*)?
    \d{3,5}\s*\d{3,5}
    (?!\d)
    """

    raw_phones = re.findall(phone_regex, clean_text, flags=re.VERBOSE)

    phones = set()
    for p in raw_phones:
        digits = re.sub(r"\D", "", p)
        if 10 <= len(digits) <= 13 and not digits.startswith(("19", "20")):
            phones.add("+" + digits if len(digits) > 10 else digits)

    # NER (DEGREE, PROJECT, ETC.)
    doc = nlp(text)
    entities = []

    for ent in doc.ents:
        if ent.label_ in ["EMAIL", "PHONE"]:
            continue
        entities.append({
            "text": ent.text.strip(),
            "label": ent.label_
        })

    # FINAL OUTPUT
    return {
        "emails": list(emails),
        "phones": list(phones),
        "entities": entities
    }



# LOCAL TESTING (OPTIONAL)
if __name__ == "__main__":
    pdf_path = r"data\raw\pdf\KINGSHUK MONDAL_MSC_APPLIED GEOLOGY_2025 -hindalc_250227_181854 - Kingshuk Mondal.pdf"

    result = parse_resume(pdf_path)

    print("\n📄 Extracted Information:\n")

    for e in result["emails"]:
        print(f"{e:35} -> EMAIL")

    for p in result["phones"]:
        print(f"{p:35} -> PHONE")

    for ent in result["entities"]:
        print(f"{ent['text']:35} -> {ent['label']}")
