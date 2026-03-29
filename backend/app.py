# backend/app.py

from flask import Flask, request, jsonify, render_template
from backend.recommender_service import RecommenderService
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

app = Flask(
    __name__,
    template_folder=BASE_DIR / "frontend" / "templates",
    static_folder=BASE_DIR / "frontend" / "static"
)

recommender_service = RecommenderService()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/genres", methods=["GET"])
def get_genres():
    return jsonify(recommender_service.get_all_genres())


@app.route("/init", methods=["POST"])
def init_user():
    data = request.json
    recommender_service.init_user(data["genres"])
    return jsonify({"status": "initialized"})


@app.route("/recommend", methods=["GET"])
def recommend():
    return jsonify(recommender_service.recommend())


@app.route("/feedback", methods=["POST"])
def feedback():
    data = request.json
    recommender_service.feedback(
        movie_index=data["movie_index"],
        reward=data["reward"]
    )
    return jsonify({"status": "feedback recorded"})
# backend/app.py

@app.route("/last_recommendations", methods=["GET"])
def last_recommendations():
    return jsonify(recommender_service.get_last_recommendations())
