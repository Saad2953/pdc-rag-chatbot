from pathlib import Path
import fitz
import json

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# PDF source directory
RAW_DIR = BASE_DIR / "data" / "raw"

# Output directory
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def extract_pdf_text(pdf_path):

    extracted_pages = []

    try:
        pdf = fitz.open(pdf_path)

        for page_number, page in enumerate(pdf):

            text = page.get_text("text").strip()

            if text:
                extracted_pages.append({
                    "source": pdf_path.name,
                    "category": pdf_path.parent.name,
                    "page": page_number + 1,
                    "text": text
                })

        pdf.close()

    except Exception as error:
        print(f"Error reading {pdf_path.name}: {error}")

    return extracted_pages


def load_all_pdfs():

    all_documents = []

    pdf_files = list(RAW_DIR.rglob("*.pdf"))

    print(f"Found {len(pdf_files)} PDF files.")

    for pdf_path in pdf_files:

        print(f"Processing: {pdf_path.name}")

        pages = extract_pdf_text(pdf_path)

        all_documents.extend(pages)

    output_file = PROCESSED_DIR / "extracted_text.jsonl"

    with open(output_file, "w", encoding="utf-8") as file:

        for document in all_documents:
            file.write(
                json.dumps(document, ensure_ascii=False) + "\n"
            )

    print("\nPDF extraction completed!")
    print(f"Total pages extracted: {len(all_documents)}")
    print(f"Output saved at: {output_file}")


if __name__ == "__main__":
    load_all_pdfs()
