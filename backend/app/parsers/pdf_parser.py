# Very simple PDF text extractor using pdfminer.six
from io import StringIO
from pdfminer.high_level import extract_text

def parse_pdf_text(path: str) -> str:
    try:
        text = extract_text(path)
        return text
    except Exception as e:
        return f"ERROR extracting pdf: {e}"
