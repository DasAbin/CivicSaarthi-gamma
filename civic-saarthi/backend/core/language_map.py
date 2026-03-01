LANG_MAP = {
    "en": {
        "asr": "en-IN",
        "tts": "Aditi",
        "polly_lang": "en-IN"
    },
    "hi": {
        "asr": "hi-IN",
        "tts": "Aditi",   # supports Hinglish
        "polly_lang": "hi-IN"
    }
}

def detect_lang_from_text(text):
    # simple heuristic
    hindi_chars = sum(1 for c in text if '\u0900' <= c <= '\u097F')
    if hindi_chars > 3:
        return "hi"
    return "en"
