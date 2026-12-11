import os
import pickle
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import streamlit as st

st.set_page_config(page_title="Movie Recommender", layout="wide")

API_KEY = "cf700668a2d34a1f13ce390342800cd7"
PLACEHOLDER_POSTER = "https://via.placeholder.com/500x750?text=No+Poster+Available"


@st.cache_resource
def get_session():
    session = requests.Session()
    retry = Retry(
        total=3,
        backoff_factor=0.5,
        status_forcelist=[429, 500, 502, 503, 504],
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    return session


@st.cache_resource
def load_data():
    base = os.path.dirname(os.path.abspath(__file__))
    movies_df = pickle.load(open(os.path.join(base, "movie_list.pkl"), "rb"))
    sim_matrix = pickle.load(open(os.path.join(base, "similarity.pkl"), "rb"))
    return movies_df, sim_matrix


@st.cache_data(show_spinner=False)
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=en-US"
    try:
        session = get_session()
        response = session.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        poster_path = data.get("poster_path")
        if poster_path:
            return f"https://image.tmdb.org/t/p/w500/{poster_path}"
        return PLACEHOLDER_POSTER
    except requests.exceptions.RequestException:
        return PLACEHOLDER_POSTER


def recommend(movie, movies_df, sim_matrix):
    index = movies_df[movies_df["title"] == movie].index[0]
    distances = sorted(list(enumerate(sim_matrix[index])), reverse=True, key=lambda x: x[1])
    recommended_movie_names = []
    recommended_movie_posters = []

    for i in distances[1:6]:
        movie_id = movies_df.iloc[i[0]].movie_id
        recommended_movie_posters.append(fetch_poster(movie_id))
        recommended_movie_names.append(movies_df.iloc[i[0]].title)

    return recommended_movie_names, recommended_movie_posters


st.header("Movie Recommender System")
movies, similarity = load_data()

movie_list = movies["title"].values
selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movie_list,
)

if st.button("Show Recommendation"):
    with st.spinner("Fetching recommendations..."):
        names, posters = recommend(selected_movie, movies, similarity)

    cols = st.columns(5)
    for col, name, poster in zip(cols, names, posters):
        with col:
            st.caption(name)
            st.image(poster, use_container_width=True)