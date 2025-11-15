from docx import Document
import os
import uuid

def generate_docx(parsed: dict, out_dir: str = '.') -> str:
    doc = Document()
    name = parsed.get('personal', {}).get('name', 'Candidate') if isinstance(parsed.get('personal', {}), dict) else 'Candidate'
    doc.add_heading(name, level=1)

    text = parsed.get('enhanced_text', '')
    for line in text.split('\n'):
        doc.add_paragraph(line)

    out_name = f"resume_{uuid.uuid4().hex[:8]}.docx"
    path = os.path.join(out_dir, out_name)
    doc.save(path)
    return path
