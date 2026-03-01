try:
    from backend.core.asr import transcribe_audio
    from backend.core.ocr_engine import extract_text_from_image
    from backend.core.ingest_image import ingest_image
    from backend.core.ingest_pdf import ingest_pdf
    from backend.services.chat_service import answer_query
    from backend.core.language_map import detect_lang_from_text
    from backend.core.tts import synthesize_speech
except ImportError:
    from core.asr import transcribe_audio
    from core.ocr_engine import extract_text_from_image
    from core.ingest_image import ingest_image
    from core.ingest_pdf import ingest_pdf
    from services.chat_service import answer_query
    from core.language_map import detect_lang_from_text
    from core.tts import synthesize_speech

def process_voice(file_bytes, mode="default", tts=False):
    # 1. Speech → Text
    text, engine = transcribe_audio(file_bytes)
    if not text:
        return {
            "query": None,
            "engine": engine,
            "answer": None,
            "sources": [],
            "audio": None,
            "error": "Failed to transcribe audio"
        }
    
    lang = detect_lang_from_text(text)

    # 2. RAG + LLM
    result = answer_query(text, mode=mode)

    # 3. Optional speech output
    audio_path = None
    if tts:
        audio_path = synthesize_speech(result["answer"], lang)

    return {
        "query": text,
        "engine": engine,
        "answer": result["answer"],
        "sources": result["sources"],
        "audio": audio_path
    }


def process_text(query, mode="default", tts=False):
    lang = detect_lang_from_text(query)

    # RAG + LLM
    result = answer_query(query, mode=mode)

    # Optional TTS
    audio_path = None
    if tts:
        audio_path = synthesize_speech(result["answer"], lang)

    return {
        "query": query,
        "answer": result["answer"],
        "sources": result["sources"],
        "audio": audio_path
    }


def process_image(image_bytes, filename, mode="default"):
    # ingest into FAISS
    ingest_result = ingest_image(image_bytes, filename)
    
    if ingest_result.get("status") != "success":
        return ingest_result

    # extract text to use for query
    extracted = extract_text_from_image(image_bytes)

    # proceed like text
    return process_text(extracted, mode=mode)


def process_pdf(pdf_bytes, filename, mode="default"):
    # ingest into FAISS
    ingest_result = ingest_pdf(pdf_bytes, filename)
    
    # We don't automatically query anything — PDF ingestion only
    return ingest_result
