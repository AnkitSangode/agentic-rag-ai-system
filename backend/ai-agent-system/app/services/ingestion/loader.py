from PyPDF2 import PdfReader


def load_pdf(file) -> str:
    reader = PdfReader(file.file)

    full_text = ""

    for page in reader.pages:
        page_text = page.extract_text() or ""

        if page_text.strip():
            full_text += page_text + "\n"

    # ✅ check AFTER processing all pages
    if not full_text.strip():
        raise ValueError("No readable text found in PDF")

    return full_text