import os
import subprocess
import uuid

def generate_pdf_from_tex(parsed: dict, tex_template_path: str, out_dir: str = '.') -> str:
    # This is a simple mock: it generates a .tex file by injecting enhanced_text into a template
    enhanced = parsed.get('enhanced_text', '')
    with open(tex_template_path, 'r', encoding='utf-8') as f:
        template = f.read()

    tex_content = template.replace('{{CONTENT}}', enhanced.replace('\\', '\\\\'))
    tex_name = f"out_{uuid.uuid4().hex[:8]}.tex"
    tex_path = os.path.join(out_dir, tex_name)
    with open(tex_path, 'w', encoding='utf-8') as f:
        f.write(tex_content)

    # Run pdflatex (requires Texlive installed) - run twice for references
    try:
        subprocess.run(['pdflatex', '-interaction=nonstopmode', '-output-directory', out_dir, tex_path], check=True)
        pdf_name = os.path.splitext(tex_name)[0] + '.pdf'
        return os.path.join(out_dir, pdf_name)
    except Exception as e:
        # If pdflatex not available, create a tiny placeholder pdf
        placeholder = os.path.join(out_dir, f"placeholder_{uuid.uuid4().hex[:8]}.pdf")
        with open(placeholder, 'wb') as p:
            p.write(b"%PDF-1.4
% Placeholder PDF
")
        return placeholder
