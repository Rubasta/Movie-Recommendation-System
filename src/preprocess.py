# src/preprocess.py

import pandas as pd
import ast
from src.config import CLEAN_MOVIES_FILE

def parse_genres(genre_str):
    """
    Convert genre stringified JSON into list of genre names
    """
    if pd.isna(genre_str):
        return []
    try:
        genres = ast.literal_eval(genre_str)
        return [g["name"] for g in genres]
    except:
        return []

def preprocess_movies(df):
    print("🔧 Preprocessing started...")

    # Keep only useful columns
    df = df[
        [
            "id",
            "title",
            "overview",
            "genres",
            "release_date",
            "vote_average",
            "vote_count",
            "popularity"
        ]
    ]

    # Drop rows with missing title or genres
    df = df.dropna(subset=["title", "genres"])

    # Parse genres
    df["genres"] = df["genres"].apply(parse_genres)

    # Remove movies with no genres
    df = df[df["genres"].map(len) > 0]

    # Convert release year
    df["release_year"] = pd.to_datetime(
        df["release_date"], errors="coerce"
    ).dt.year

    # Drop raw release_date
    df.drop(columns=["release_date"], inplace=True)

    print("✅ Preprocessing finished")
    return df

def save_clean_data(df):
    CLEAN_MOVIES_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEAN_MOVIES_FILE, index=False)
    print(f"💾 Clean data saved to {CLEAN_MOVIES_FILE}")
