# src/recommender/feedback_learner.py

import pickle
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from src.recommender.rl_agent import RLAgent
from src.config import PROCESSED_DATA_DIR

VECTORS_FILE = PROCESSED_DATA_DIR / "movie_vectors.pkl"


class FeedbackRecommender:
    def __init__(self, user_profile):
        with open(VECTORS_FILE, "rb") as f:
            data = pickle.load(f)

        self.movies = data["movies"]
        self.vectors = data["vectors"]
        self.genres = list(self.vectors.columns)

        self.user_profile = user_profile
        self.rl_agent = RLAgent()

    def recommend(self, top_n=5):
        # RL decides which genre to prioritize
        chosen_genre = self.rl_agent.choose_genre(self.genres)

        user_vector = np.array(
            self.user_profile.get_profile_vector(self.genres)
        ).reshape(1, -1)

        similarity_scores = cosine_similarity(
            user_vector, self.vectors
        )[0]

        self.movies["score"] = similarity_scores

        # Bias towards chosen genre
        self.movies["rl_bonus"] = self.movies["genres"].apply(
            lambda g: 1 if chosen_genre in g else 0
        )

        self.movies["final_score"] = (
            self.movies["score"] + 0.2 * self.movies["rl_bonus"]
        )

        return (
            self.movies
            .sort_values("final_score", ascending=False)
            .head(top_n)
        )

    def learn(self, movie_genres, reward):
        self.rl_agent.update(movie_genres, reward)
        self.rl_agent.save()
