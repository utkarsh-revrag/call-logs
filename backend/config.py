"""Settings: read from .env locally, and from Render's environment when live."""

import os
from pathlib import Path

from dotenv import load_dotenv

# .env lives in the project root, one folder up from backend/
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

DATABASE_URL = os.environ["DATABASE_URL"]
ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "http://localhost:5173").split(",")
