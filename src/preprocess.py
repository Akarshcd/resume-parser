import pdfplumber
from pathlib import Path

RAW_PDF_DIR = Path("data/raw/pdf")
OUTPUT_TEXT_DIR = Path("data/raw/txt")

OUTPUT_TEXT_DIR.mkdir(parents=True, exist_ok=True)

def pdf_to_text(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text.strip()

def process_all_pdfs():
    pdf_files = RAW_PDF_DIR.glob("*.pdf")

    for pdf_path in pdf_files:
        print(f"Processing: {pdf_path.name}")
        text = pdf_to_text(pdf_path)

        out_path = OUTPUT_TEXT_DIR / f"{pdf_path.stem}.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)

        print(f"Saved: {out_path}")

if __name__ == "__main__":
    process_all_pdfs()
