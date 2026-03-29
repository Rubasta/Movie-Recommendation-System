# src/recommender/content_based.py

import pickle
from sklearn.metrics.pairwise import cosine_similarity
from src.config import PROCESSED_DATA_DIR

VECTORS_FILE = PROCESSED_DATA_DIR / "movie_vectors.pkl"

class ContentBasedRecommender:
    def __init__(self):
        with open(VECTORS_FILE, "rb") as f:
            data = pickle.load(f)

        self.movies = data["movies"]
        self.vectors = data["vectors"]

    def recommend_by_title(self, title, top_n=10):
        if title not in self.movies["title"].values:
            raise ValueError("Movie not found in dataset")

        idx = self.movies[self.movies["title"] == title].index[0]

        similarity_scores = cosine_similarity(
            [self.vectors.loc[idx]],
            self.vectors
        )[0]

        self.movies["score"] = similarity_scores

        recommendations = (
            self.movies
            .sort_values("score", ascending=False)
            .iloc[1 : top_n + 1]
        )

        return recommendations[["title", "genres", "vote_average"]]
