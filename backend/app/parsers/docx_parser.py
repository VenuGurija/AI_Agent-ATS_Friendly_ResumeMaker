from docx import Document

def parse_docx_text(path: str) -> str:
    try:
        doc = Document(path)
        full = []
        for p in doc.paragraphs:
            full.append(p.text)
        return '\n'.join(full)
    except Exception as e:
        return f"ERROR extracting docx: {e}"
