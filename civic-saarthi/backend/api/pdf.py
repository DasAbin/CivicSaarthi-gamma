from fastapi import APIRouter, UploadFile, File

try:
    from backend.core.ingest_pdf import ingest_pdf
except ImportError:
    from core.ingest_pdf import ingest_pdf

router = APIRouter()

@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    pdf_bytes = await file.read()
    result = ingest_pdf(pdf_bytes, file.filename)
    return result
