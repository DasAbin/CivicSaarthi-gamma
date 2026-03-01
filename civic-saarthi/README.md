# Civic Saarthi

Full-stack AI Assistant platform with RAG, PDF ingestion, OCR, Voice ASR/TTS, and bilingual chat capabilities.

## Project Structure

```
civic-saarthi/
├── backend/          # FastAPI backend
├── frontend/         # React + Vite frontend
└── README.md
```

## Quick Start

### Backend

```bash
cd backend
pip install -r requirements.txt
python run.py
```

Backend runs on `http://localhost:8000`

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend runs on `http://localhost:3000`

## Features

- RAG (Retrieval Augmented Generation)
- PDF ingestion
- Image OCR
- Voice ASR (AWS Transcribe)
- Voice TTS (AWS Polly)
- Bilingual chat
- Chat UI with citations
- Mode selectors
