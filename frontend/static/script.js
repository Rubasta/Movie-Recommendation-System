let movies = [];

fetch("/genres")
  .then(res => res.json())
  .then(genres => {
    const div = document.getElementById("genres");
    genres.forEach(g => {
      div.innerHTML += `
        <label class="genre-item">
          <input type="checkbox" value="${g}"> ${g}
        </label>
      `;
    });
  });

function startSession() {
  const selected = Array.from(
    document.querySelectorAll("input:checked")
  ).map(i => i.value);

  if (selected.length === 0) {
    alert("Please select at least one genre");
    return;
  }

  fetch("/init", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ genres: selected })
  }).then(() => {
    document.getElementById("genre-section").classList.add("hidden");
    document.getElementById("recommendation-section").classList.remove("hidden");
    loadRecommendations();
  });
}

function loadRecommendations() {
  fetch("/recommend")
    .then(res => res.json())
    .then(data => {

      // ✅ HIDE history label (fresh recommendations)
      document.getElementById("history-label").classList.add("hidden");

      movies = data;
      const grid = document.getElementById("movies");
      grid.innerHTML = "";

      data.forEach(m => {
        grid.innerHTML += `
          <div class="movie-card">
            <h3>${m.title}</h3>
            <p>${m.genres.join(", ")}</p>
            <p>⭐ ${m.vote_average}</p>
            <button onclick="sendFeedback(${m.index}, 1)">👍 Like</button>
            <button onclick="sendFeedback(${m.index}, -1)">👎 Dislike</button>
          </div>
        `;
      });
    });
}

function sendFeedback(index, reward) {
  fetch("/feedback", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ movie_index: index, reward })
  }).then(() => loadRecommendations());
}

function resetSession() {
  document.getElementById("recommendation-section").classList.add("hidden");
  document.getElementById("genre-section").classList.remove("hidden");
}

function endSession() {
  alert("Session ended. Thanks for using the recommender!");
  location.reload();
}

function loadLastRecommendations() {
  fetch("/last_recommendations")
    .then(res => res.json())
    .then(data => {
      if (!data || data.length === 0) {
        alert("No previous recommendations available.");
        return;
      }

      // 🔥 FORCE UI STATE
      document.getElementById("genre-section").classList.add("hidden");
      document.getElementById("recommendation-section").classList.remove("hidden");

      // ✅ SHOW history label
      document.getElementById("history-label").classList.remove("hidden");

      movies = data;
      const grid = document.getElementById("movies");
      grid.innerHTML = "";

      data.forEach(m => {
        grid.innerHTML += `
          <div class="movie-card">
            <h3>${m.title}</h3>
            <p>${m.genres.join(", ")}</p>
            <p>⭐ ${m.vote_average}</p>
            <button onclick="sendFeedback(${m.index}, 1)">👍 Like</button>
            <button onclick="sendFeedback(${m.index}, -1)">👎 Dislike</button>
          </div>
        `;
      });
    });
}
