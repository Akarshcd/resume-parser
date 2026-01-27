import spacy
import pdfplumber
import re

nlp = spacy.load("output")

pdf_path = "data/raw/pdf/Suvojit Sarker (CV) - Suvojit Sarker.pdf"

text = ""
with pdfplumber.open(pdf_path) as pdf:
    for page in pdf.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

doc = nlp(text)

# ---------- REGEX RULES ----------
email_regex = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
#phone_regex = r"\b(?:\+91[\s-]?)?[6-9]\d{9}\b"


emails = set(re.findall(email_regex, text))
#phones = set(re.findall(phone_regex, text))

print("\n📄 Extracted Information:\n")

# Print regex-based fields first
for email in emails:
    print(f"{email:30} -> EMAIL (regex)")

#for phone in phones:
 #   print(f"{phone:30} -> PHONE (regex)")

# Print ML-based entities (excluding email/phone)
for ent in doc.ents:
    if ent.label_ in ["EMAIL"]:# "PHONE"]:
        continue
    print(f"{ent.text:30} -> {ent.label_}")


