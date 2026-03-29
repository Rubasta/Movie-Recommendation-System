# src/recommender/rl_agent.py

import pickle
import random
from collections import defaultdict
from pathlib import Path

MODEL_DIR = Path("models")
Q_TABLE_FILE = MODEL_DIR / "q_table.pkl"


class RLAgent:
    def __init__(self, alpha=0.1, epsilon=0.2):
        self.alpha = alpha        # learning rate
        self.epsilon = epsilon    # exploration rate
        self.q_table = defaultdict(float)

        MODEL_DIR.mkdir(exist_ok=True)

        if Q_TABLE_FILE.exists():
            with open(Q_TABLE_FILE, "rb") as f:
                self.q_table = pickle.load(f)

    def choose_genre(self, available_genres):
        # Exploration
        if random.random() < self.epsilon:
            return random.choice(available_genres)

        # Exploitation
        return max(
            available_genres,
            key=lambda g: self.q_table[g]
        )

    def update(self, genres, reward):
        for genre in genres:
            old_q = self.q_table[genre]
            self.q_table[genre] = old_q + self.alpha * (reward - old_q)

    def save(self):
        with open(Q_TABLE_FILE, "wb") as f:
            pickle.dump(self.q_table, f)
