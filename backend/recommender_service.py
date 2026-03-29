# backend/recommender_service.py

import pandas as pd
from src.user_profile import UserProfile
from src.recommender.feedback_learner import FeedbackRecommender
from src.config import CLEAN_MOVIES_FILE


class RecommenderService:
    def __init__(self):
        self.df = pd.read_csv(CLEAN_MOVIES_FILE)
        self.df["genres"] = self.df["genres"].apply(eval)

        self.user = UserProfile()
        self.recommender = FeedbackRecommender(self.user)

        self.last_recommendations = []   # ⭐ NEW

    def get_all_genres(self):
        return self.recommender.genres

    def init_user(self, genres):
        self.user = UserProfile()
        self.user.initialize_preferences(genres)
        self.recommender = FeedbackRecommender(self.user)
        self.last_recommendations = []

    def recommend(self):
        recs = self.recommender.recommend(top_n=5)
        self.last_recommendations = recs.reset_index().to_dict(orient="records")
        return self.last_recommendations

    def get_last_recommendations(self):
        return self.last_recommendations

    def feedback(self, movie_index, reward):
        movie = self.recommender.movies.loc[movie_index]
        self.user.update_feedback(movie["genres"], reward)
        self.recommender.learn(movie["genres"], reward)
