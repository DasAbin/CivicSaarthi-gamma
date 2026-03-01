import os
import boto3
import uuid
from dotenv import load_dotenv
import subprocess
from pathlib import Path

try:
    from backend.utils.file_io import save_temp_file
    from backend.core.language_map import LANG_MAP
except ImportError:
    from utils.file_io import save_temp_file
    from core.language_map import LANG_MAP

load_dotenv()

AWS_REGION = os.getenv("AWS_REGION", "ap-south-1")
AWS_ACCESS_KEY = os.getenv("AWS_ACCESS_KEY_ID")
AWS_SECRET = os.getenv("AWS_SECRET_ACCESS_KEY")

# Get backend directory for path resolution
BACKEND_DIR = Path(__file__).parent.parent
TEMP_AUDIO_DIR = BACKEND_DIR / "data" / "cache"

# Initialize AWS clients only if credentials are available
s3 = None
transcribe = None

if AWS_ACCESS_KEY and AWS_SECRET:
    try:
        s3 = boto3.client("s3", region_name=AWS_REGION)
        transcribe = boto3.client("transcribe", region_name=AWS_REGION)
    except Exception:
        pass

def aws_transcribe_audio(file_path, lang="en"):
    if not transcribe:
        return None
    
    job_name = f"job-{uuid.uuid4()}"
    media_uri = f"file://{os.path.abspath(file_path)}"

    lang_code = LANG_MAP[lang]["asr"]

    try:
        transcribe.start_transcription_job(
            TranscriptionJobName=job_name,
            Media={"MediaFileUri": media_uri},
            MediaFormat="wav",
            LanguageCode=lang_code,
        )

        # Poll result
        import time
        max_wait = 60  # 60 seconds max
        wait_time = 0
        
        while wait_time < max_wait:
            time.sleep(2)
            wait_time += 2
            
            result = transcribe.get_transcription_job(TranscriptionJobName=job_name)
            status = result["TranscriptionJob"]["TranscriptionJobStatus"]

            if status == "COMPLETED":
                output = result["TranscriptionJob"]["Transcript"]["TranscriptFileUri"]
                import requests
                text = requests.get(output).json()["results"]["transcripts"][0]["transcript"]
                # Clean up job
                try:
                    transcribe.delete_transcription_job(TranscriptionJobName=job_name)
                except:
                    pass
                return text

            if status == "FAILED":
                return None

        return None

    except Exception:
        return None


def whisper_fallback(file_path):
    try:
        cmd = [
            "whisper",
            file_path,
            "--model", "small",
            "--language", "hi"  # whisper auto-detects but this speeds up
        ]
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        txt_path = file_path + ".txt"
        if os.path.exists(txt_path):
            with open(txt_path, "r", encoding="utf-8") as f:
                return f.read().strip()
        return None
    except Exception:
        return None


def transcribe_audio(audio_bytes, lang="en"):
    file_path = save_temp_file(str(TEMP_AUDIO_DIR), audio_bytes, ".wav")

    # Try AWS first
    text = aws_transcribe_audio(file_path, lang)
    if text:
        return text, "aws"

    # Whisper fallback
    text = whisper_fallback(file_path)
    if text:
        return text, "whisper"

    return None, "failed"
