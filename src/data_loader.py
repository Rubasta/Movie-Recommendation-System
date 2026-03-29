# src/data_loader.py

import pandas as pd
from src.config import RAW_MOVIES_FILE

def load_raw_movies():
    try:
        df = pd.read_csv(RAW_MOVIES_FILE, low_memory=False)
        print("✅ Raw dataset loaded")
        return df
    except FileNotFoundError:
        raise FileNotFoundError("❌ movies_metadata.csv not found in data/raw/")
