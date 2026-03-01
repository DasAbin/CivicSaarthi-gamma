from fastapi import APIRouter, UploadFile, File, Form
from pydantic import BaseModel

try:
    from backend.services.pipeline import process_text, process_voice, process_image, process_pdf
except ImportError:
    from services.pipeline import process_text, process_voice, process_image, process_pdf

router = APIRouter()

class ChatInput(BaseModel):
    query: str
    mode: str = "default"
    tts: bool = False

@router.post("/text")
async def chat_text(payload: ChatInput):
    return process_text(payload.query, payload.mode, payload.tts)


@router.post("/voice")
async def chat_voice(mode: str = Form("default"), tts: bool = Form(False), file: UploadFile = File(...)):
    file_bytes = await file.read()
    return process_voice(file_bytes, mode, tts)


@router.post("/image")
async def chat_image(mode: str = Form("default"), file: UploadFile = File(...)):
    file_bytes = await file.read()
    return process_image(file_bytes, file.filename, mode)


@router.post("/pdf")
async def chat_pdf(mode: str = Form("default"), file: UploadFile = File(...)):
    pdf_bytes = await file.read()
    return process_pdf(pdf_bytes, file.filename, mode)
