# src/feature_engineering.py

import pandas as pd
import pickle
from sklearn.preprocessing import MultiLabelBinarizer
from src.config import PROCESSED_DATA_DIR

VECTORS_FILE = PROCESSED_DATA_DIR / "movie_vectors.pkl"

def build_genre_vectors(df):
    """
    Convert genre lists into binary vectors
    """
    mlb = MultiLabelBinarizer()
    genre_vectors = mlb.fit_transform(df["genres"])

    genre_df = pd.DataFrame(
        genre_vectors,
        columns=mlb.classes_,
        index=df.index
    )

    print("✅ Genre vectors created")
    return genre_df, mlb

def save_vectors(movie_df, genre_df, mlb):
    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

    with open(VECTORS_FILE, "wb") as f:
        pickle.dump(
            {
                "movies": movie_df,
                "vectors": genre_df,
                "mlb": mlb
            },
            f
        )

    print("💾 Movie vectors saved")
