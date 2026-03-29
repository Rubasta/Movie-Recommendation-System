# src/user_profile.py

from collections import defaultdict

class UserProfile:
    def __init__(self):
        # genre -> weight
        self.genre_weights = defaultdict(float)

    def initialize_preferences(self, genres):
        """
        Initial preferences from user input
        """
        for genre in genres:
            self.genre_weights[genre] += 1.0

    def update_feedback(self, genres, reward):
        """
        Update preferences based on feedback
        reward = +1 (like), -1 (dislike)
        """
        for genre in genres:
            self.genre_weights[genre] += reward

    def get_profile_vector(self, all_genres):
        """
        Convert user preferences into vector
        """
        return [self.genre_weights[g] for g in all_genres]
