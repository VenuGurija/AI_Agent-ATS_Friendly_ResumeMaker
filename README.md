# AI Resume Agent - Starter

This is a starter implementation for the AI-Powered Resume Builder & ATS Optimization Agent assignment. The project contains:

- A FastAPI backend (mock integrations for ATS and LLM)
- A minimal Next.js frontend for upload and results
- Basic DOCX and PDF generation logic

## Local setup

### Backend

1. `cd backend/app`
2. Create a virtualenv: `python -m venv venv && source venv/bin/activate`
3. `pip install -r requirements.txt`
4. `uvicorn app.main:app --reload --port 8000`

### Frontend

1. `cd frontend`
2. `npm install`
3. `npm run dev`
4. Open `http://localhost:3000`

## Replacing mocks with real services
- Replace `ai/enhancer.py` with functions calling OpenAI/Gemini APIs.
- Replace `ats/ats_client.py` with real ATS scoring API calls.
- Ensure you set your API keys as environment variables and secure them in deployment.

## Deployment
- Backend: Dockerize and deploy to Render, Railway, or your preferred platform.
- Frontend: Deploy to Vercel (connect this repo) and set `NEXT_PUBLIC_API_URL` to your backend URL.
