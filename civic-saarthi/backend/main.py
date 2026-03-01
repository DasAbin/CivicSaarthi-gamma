from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
import logging
import os
from pathlib import Path

try:
    # Try relative import (when running directly from backend directory)
    from api.chat import router as chat_router
    from api.voice import router as voice_router
    from api.pdf import router as pdf_router
    from api.ocr import router as ocr_router
    from api.health import router as health_router
except ImportError:
    # Fallback to absolute import (when running as module from root)
    from backend.api.chat import router as chat_router
    from backend.api.voice import router as voice_router
    from backend.api.pdf import router as pdf_router
    from backend.api.ocr import router as ocr_router
    from backend.api.health import router as health_router

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Get backend directory path
BACKEND_DIR = Path(__file__).parent
DATA_DIR = BACKEND_DIR / "data"
UPLOADS_DIR = DATA_DIR / "uploads"
CACHE_DIR = DATA_DIR / "cache"
INDEX_DIR = DATA_DIR / "index"

app = FastAPI(
    title="CivicSaarthi API",
    version="1.0.0",
    description="Backend for AI-powered civic assistant"
)

# CORS (allow frontend React dev server)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # For development. Will tighten later.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ensure data directories exist
os.makedirs(UPLOADS_DIR, exist_ok=True)
os.makedirs(CACHE_DIR, exist_ok=True)
os.makedirs(INDEX_DIR, exist_ok=True)

# Serve uploaded files
app.mount("/uploads", StaticFiles(directory=str(UPLOADS_DIR)), name="uploads")
app.mount("/cache", StaticFiles(directory=str(CACHE_DIR)), name="cache")

# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"status": "error", "message": "Internal server error"}
    )

# Register routers
app.include_router(chat_router, prefix="/api/chat", tags=["Chat"])
app.include_router(voice_router, prefix="/api/voice", tags=["Voice"])
app.include_router(pdf_router, prefix="/api/pdf", tags=["PDF"])
app.include_router(ocr_router, prefix="/api/ocr", tags=["OCR"])
app.include_router(health_router, prefix="/api/health", tags=["Health"])

@app.on_event("startup")
async def startup_event():
    logger.info("🚀 CivicSaarthi API starting up...")
    logger.info("📁 Data directories initialized")
    logger.info("✅ API ready to accept requests")

@app.get("/")
def root():
    return {"message": "CivicSaarthi API is running"}
