# 🎬 AI Movie Recommendation System (ML + Reinforcement Learning + Web App)

## 📌 Project Overview

This project is a **web-based AI movie recommendation system** that suggests movies based on user preferences and continuously improves using **machine learning and reinforcement learning**.

Users can:

* Select their preferred genres
* Receive personalized movie recommendations
* Provide feedback (Like/Dislike)
* See improved recommendations over time
* View previous suggestions (session history)

---

## 🚀 Features

### 🎯 Core Features

* Content-based movie recommendation system
* User preference modeling using genre weights
* Interactive feedback system (Like / Dislike)
* Reinforcement learning (Q-learning style) for continuous improvement
* Session-based recommendation history

### 🌐 Web Features

* Clean and responsive UI
* Genre selection interface
* Movie cards with ratings and genres
* Buttons for:

  * Continue recommendations
  * View last suggestions
  * Change preferences
  * Quit session

---

## 🧠 Machine Learning Approach

### 1. Content-Based Filtering

* Movies are represented using **genre vectors**
* User preferences are converted into vectors
* Recommendations are generated using **cosine similarity**

### 2. Feedback Learning

* User feedback updates genre weights:

  * 👍 Like → increase preference
  * 👎 Dislike → decrease preference

### 3. Reinforcement Learning

* Implemented using a **Q-learning / bandit approach**
* System learns which genres yield better rewards
* Stores learned values in `q_table.pkl`

---

## 🏗️ Project Structure

```
movie_recommender/
│
├── backend/
│   ├── app.py
│   ├── recommender_service.py
│
├── frontend/
│   ├── templates/
│   │   └── index.html
│   └── static/
│       ├── style.css
│       └── script.js
│
├── src/
│   ├── config.py
│   ├── data_loader.py
│   ├── preprocess.py
│   ├── feature_engineering.py
│   ├── user_profile.py
│   └── recommender/
│       ├── content_based.py
│       ├── feedback_learner.py
│       └── rl_agent.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   └── q_table.pkl
│
├── run.py
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/movie-recommender.git
cd movie-recommender
```

### 2️⃣ Create virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
python run.py
```

Open in browser:

```
http://127.0.0.1:5000/
```

---

## 🧪 How It Works (User Flow)

1. Select preferred genres
2. Click **Get Recommendations**
3. View recommended movies
4. Provide feedback (Like / Dislike)
5. System updates preferences and improves results
6. Use:

   * **Continue** → new recommendations
   * **Last Suggestions** → previous results
   * **Change Preferences** → reset
   * **Quit** → end session

---

## 📊 Technologies Used

### Backend

* Python
* Flask

### Machine Learning

* Pandas
* NumPy
* Scikit-learn

### Frontend

* HTML
* CSS
* JavaScript

---

## 🧠 Key Concepts Demonstrated

* Content-Based Recommendation Systems
* User Preference Modeling
* Reinforcement Learning (Q-learning / Bandits)
* REST API Design
* Full-stack integration (ML + Web)

---

## 🚀 Future Improvements

* User authentication & multiple user profiles
* Database integration (MongoDB / PostgreSQL)
* Movie poster integration (TMDB API)
* Search functionality
* React-based frontend
* Deployment on cloud (Render / AWS)

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repository and submit pull requests.

---

## 📄 License

This project is open-source and available under the MIT License.

---

## 🙌 Acknowledgements

* Kaggle datasets (The Movies Dataset)
* Scikit-learn documentation
* Flask documentation

---

## ⭐ If you like this project

Give it a star ⭐ on GitHub!
