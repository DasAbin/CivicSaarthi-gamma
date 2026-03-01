from fastapi import APIRouter, UploadFile, File, Form
from fastapi.responses import FileResponse
import os

try:
    from backend.core.asr import transcribe_audio
    from backend.core.tts import synthesize_speech
    from backend.core.language_map import detect_lang_from_text
except ImportError:
    from core.asr import transcribe_audio
    from core.tts import synthesize_speech
    from core.language_map import detect_lang_from_text

router = APIRouter()

@router.post("/asr")
async def asr_endpoint(file: UploadFile = File(...)):
    audio_bytes = await file.read()
    text, engine = transcribe_audio(audio_bytes)
    
    if text:
        return {"transcript": text, "engine_used": engine, "status": "success"}
    else:
        return {"transcript": None, "engine_used": engine, "status": "failed"}

@router.post("/tts")
async def tts_endpoint(text: str = Form(...)):
    lang = detect_lang_from_text(text)
    audio_url = synthesize_speech(text, lang)
    
    if audio_url:
        return {"audio_url": audio_url, "status": "success"}
    else:
        return {"status": "error", "message": "TTS synthesis failed"}
