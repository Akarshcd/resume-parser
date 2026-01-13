import os
import pdfplumber

RAW_PDF_DIR = "data/raw_resumes"
OUTPUT_TEXT_DIR = "data/labeled/raw_text"

os.makedirs(OUTPUT_TEXT_DIR, exist_ok=True)

def pdf_to_text(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            if page.extract_text():
                text += page.extract_text() + "\n"
    return text.strip()

def process_all_pdfs():
    for file in os.listdir(RAW_PDF_DIR):
        if file.lower().endswith(".pdf"):
            pdf_path = os.path.join(RAW_PDF_DIR, file)
            text = pdf_to_text(pdf_path)

            out_name = file.replace(".pdf", ".txt")
            out_path = os.path.join(OUTPUT_TEXT_DIR, out_name)

            with open(out_path, "w", encoding="utf-8") as f:
                f.write(text)

            print(f"Saved: {out_path}")

if __name__ == "__main__":
    process_all_pdfs()
