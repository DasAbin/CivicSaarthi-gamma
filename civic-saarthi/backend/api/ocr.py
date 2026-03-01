from fastapi import APIRouter, UploadFile, File

try:
    from backend.core.ocr_engine import extract_text_from_image
    from backend.core.ingest_image import ingest_image
except ImportError:
    from core.ocr_engine import extract_text_from_image
    from core.ingest_image import ingest_image

router = APIRouter()

@router.post("/extract")
async def extract(file: UploadFile = File(...)):
    img_bytes = await file.read()
    text = extract_text_from_image(img_bytes)
    return {"text": text, "status": "success"}

@router.post("/upload")
async def upload(file: UploadFile = File(...)):
    img_bytes = await file.read()
    result = ingest_image(img_bytes, file.filename)
    return result
