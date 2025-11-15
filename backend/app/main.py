from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import FileResponse, JSONResponse
import shutil
import uuid
import os
from .parsers.pdf_parser import parse_pdf_text
from .parsers.docx_parser import parse_docx_text
from .ats.ats_client import get_ats_score_mock
from .ai.enhancer import enhance_resume_mock
from .generators.docx_generator import generate_docx
from .generators.latex_generator import generate_pdf_from_tex
from .schemas import ResumeSchema

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TMP_DIR = os.path.join(BASE_DIR, '..', '..', 'tmp')
os.makedirs(TMP_DIR, exist_ok=True)

app = FastAPI(title="AI Resume Agent - Backend")

@app.post('/upload')
async def upload_resume(file: UploadFile = File(...)):
    # Save uploaded file
    file_id = str(uuid.uuid4())
    saved_path = os.path.join(TMP_DIR, f"{file_id}_{file.filename}")
    with open(saved_path, 'wb') as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = ''
    if file.filename.lower().endswith('.pdf'):
        text = parse_pdf_text(saved_path)
    elif file.filename.lower().endswith(('.docx', '.doc')):
        text = parse_docx_text(saved_path)
    else:
        return JSONResponse({'error': 'Unsupported file type'}, status_code=400)

    # Mock parsed JSON - in prod parse into structured schema
    parsed = { 'raw_text': text }
    ats_before = get_ats_score_mock(parsed)

    return {
        'file_id': file_id,
        'parsed': parsed,
        'ats_before': ats_before
    }

@app.post('/enhance')
async def enhance_manual(payload: ResumeSchema):
    # payload is structured JSON
    parsed = payload.dict()
    ats_before = get_ats_score_mock(parsed)
    enhanced = enhance_resume_mock(parsed, ats_before)
    ats_after = get_ats_score_mock(enhanced)

    # Generate DOCX
    docx_path = generate_docx(enhanced, out_dir=TMP_DIR)
    # Generate PDF via latex template (mock)
    tex_path = os.path.join(TMP_DIR, 'out.tex')
    pdf_path = generate_pdf_from_tex(enhanced, tex_template_path=os.path.join(BASE_DIR, '..', 'public', 'templates', 'autocv.tex'), out_dir=TMP_DIR)

    return {
        'enhanced': enhanced,
        'ats_before': ats_before,
        'ats_after': ats_after,
        'docx': os.path.basename(docx_path),
        'pdf': os.path.basename(pdf_path)
    }

@app.get('/download/docx/{filename}')
async def download_docx(filename: str):
    path = os.path.join(TMP_DIR, filename)
    if os.path.exists(path):
        return FileResponse(path, media_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document', filename=filename)
    return JSONResponse({'error': 'file not found'}, status_code=404)

@app.get('/download/pdf/{filename}')
async def download_pdf(filename: str):
    path = os.path.join(TMP_DIR, filename)
    if os.path.exists(path):
        return FileResponse(path, media_type='application/pdf', filename=filename)
    return JSONResponse({'error': 'file not found'}, status_code=404)
