import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "eventiq-dev-secret-key")
    DEBUG = os.getenv("FLASK_DEBUG", "True").lower() == "true"

    DATABASE_DIR = BASE_DIR / "database"
    DATABASE_PATH = DATABASE_DIR / "eventiq.db"

    JSON_SORT_KEYS = False
    JSONIFY_PRETTYPRINT_REGULAR = True

    CORS_ORIGINS = [
        "http://127.0.0.1:5000",
        "http://localhost:5000",
    ]
