import boto3
import os
from dotenv import load_dotenv
from pathlib import Path

try:
    from backend.core.language_map import LANG_MAP
    from backend.utils.file_io import save_temp_file
except ImportError:
    from core.language_map import LANG_MAP
    from utils.file_io import save_temp_file

load_dotenv()

# Get backend directory for path resolution
BACKEND_DIR = Path(__file__).parent.parent
TEMP_AUDIO_DIR = BACKEND_DIR / "data" / "cache"

AWS_REGION = os.getenv("AWS_REGION", "ap-south-1")
AWS_ACCESS_KEY = os.getenv("AWS_ACCESS_KEY_ID")
AWS_SECRET = os.getenv("AWS_SECRET_ACCESS_KEY")

# Initialize Polly client only if credentials are available
polly = None

if AWS_ACCESS_KEY and AWS_SECRET:
    try:
        polly = boto3.client("polly", region_name=AWS_REGION)
    except Exception:
        pass

def synthesize_speech(text, lang="en"):
    if not polly:
        return None
    
    voice = LANG_MAP[lang]["tts"]
    lang_code = LANG_MAP[lang]["polly_lang"]

    try:
        response = polly.synthesize_speech(
            Text=text,
            OutputFormat="mp3",
            VoiceId=voice,
            LanguageCode=lang_code
        )

        audio_bytes = response["AudioStream"].read()
        file_path = save_temp_file(str(TEMP_AUDIO_DIR), audio_bytes, ".mp3")
        
        # Return relative URL path for static file serving
        filename = os.path.basename(file_path)
        return f"/cache/{filename}"
    except Exception as e:
        return None
