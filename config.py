"""
Centralized configuration for AI Doc Analyzer.
"""

from pathlib import Path

# Directories
BASE_DIR = Path(__file__).parent
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

# File validation
ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png"}
MAX_FILE_SIZE_MB = 10

# ELA settings
ELA_QUALITY = 90  

# AI model
OLLAMA_MODEL = "llama3"

# API
API_HOST = "127.0.0.1"
API_PORT = 8000