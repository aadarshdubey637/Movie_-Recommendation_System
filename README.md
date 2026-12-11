# 🎬 Movie Recommendation System

A content-based movie recommender built with Python and Streamlit. Select any movie and get 5 similar recommendations with posters fetched live from TMDB.

🚀 **Live App:** [https://movie-recommendationsystem-rettcozjn6rcw6nax2otc4.streamlit.app/](https://movie-recommendationsystem-rettcozjn6rcw6nax2otc4.streamlit.app/)

---

## How It Works

- Uses the **TMDB 5000 Movies** dataset
- Builds a **cosine similarity matrix** from movie metadata (genres, keywords, cast, crew, overview)
- On selection, finds the 5 most similar movies by similarity score
- Fetches movie posters in real time via the **TMDB API**

---

## Tech Stack

| Layer | Tool |
|---|---|
| Language | Python 3 |
| App Framework | Streamlit |
| ML / Data | Pandas, Scikit-learn, Pickle |
| API | TMDB (The Movie Database) |
| Deployment | Streamlit Community Cloud |

---

## Project Structure

```
Movie_recom_system/
├── app.py                  # Streamlit app
├── movie_list.pkl          # Preprocessed movie dataframe
├── similarity.pkl          # Precomputed cosine similarity matrix
├── recommender.ipynb       # Data preprocessing & model building notebook
├── requirements.txt        # Python dependencies
└── README.md
```

---

## Run Locally

**1. Clone the repository**
```bash
git clone https://github.com/aadarshdubey637/Movie_-Recommendation_System.git
cd Movie_-Recommendation_System
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Run the app**
```bash
streamlit run app.py
```

The app opens at `http://localhost:8501` in your browser.

---

## Dataset

- [TMDB 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata) from Kaggle
- Two files used: `tmdb_5000_movies.csv` and `tmdb_5000_credits.csv`

---

## Deployed On

[Streamlit Community Cloud](https://streamlit.io/cloud) — free hosting for Streamlit apps.
