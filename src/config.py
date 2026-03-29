# src/config.py

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

RAW_MOVIES_FILE = RAW_DATA_DIR / "movies_metadata.csv"
CLEAN_MOVIES_FILE = PROCESSED_DATA_DIR / "movies_cleaned.csv"
