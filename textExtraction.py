import pdfplumber

def extract_text_from_pdf(path):
    texts = []

    with pdfplumber.open(path) as pdf:
        for i, page in enumerate(pdf.pages):
            text = page.extract_text()
            print(f"Página {i} -> {len(text) if text else 0} caracteres")
            if text:
                texts.extend(text.split("\n"))
    return (texts);

import fitz

def extract_text_with_fitz(path):
    doc = fitz.open(path)
    lines = []
    for page in doc:
        text = page.get_text()
        lines.extend(text.split("\n"))
    return lines