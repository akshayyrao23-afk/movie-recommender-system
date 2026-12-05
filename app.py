
import streamlit as st
import pandas as pd
import pickle
import requests
import os
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from huggingface_hub import hf_hub_download


TMDB_API_KEY = st.secrets["TMDB_API_KEY"]

if not TMDB_API_KEY:
    st.error("TMDB API key not found.")
    st.stop()

session = requests.Session()

retry_strategy = Retry(
    total=3,
    connect=3,
    read=2,
    backoff_factor=1,
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["GET"]
)

adapter = HTTPAdapter(max_retries=retry_strategy)

session.mount("https://", adapter)


def fetch_poster(movie_id):

    url = f"https://api.themoviedb.org/3/movie/{movie_id}"

    params = {
        "api_key": TMDB_API_KEY,
        "language": "en-US"
    }

    try:
        response = session.get(
            url,
            params=params,
            timeout=(10, 30)
        )

        response.raise_for_status()

        data = response.json()

        poster_path = data.get("poster_path")

        if poster_path:
            return (
                "https://image.tmdb.org/t/p/w500"
                + poster_path
            )

        print(f"No poster available for movie ID: {movie_id}")
        return None

    except requests.exceptions.RequestException as e:

        print(f"Error fetching poster for movie {movie_id}: {e}")
        return None

def recommend(movie):

    movie_index = movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    recommended_movies_posters = []

    for i in movies_list:

        movie_id = movies.iloc[i[0]].movie_id

        recommended_movies.append(
            movies.iloc[i[0]].title
        )

        recommended_movies_posters.append(
            fetch_poster(movie_id)
        )

    return recommended_movies, recommended_movies_posters


# Download movie dictionary from Hugging Face
movie_dict_path = hf_hub_download(
    repo_id="theakshayx/movie-recommender-assets",
    filename="movie_dict.pkl"
)

# Download similarity matrix from Hugging Face
similarity_path = hf_hub_download(
    repo_id="theakshayx/movie-recommender-assets",
    filename="similarity.pkl"
)

# Load downloaded pickle files
movies_dict = pickle.load(
    open(movie_dict_path, 'rb')
)

movies = pd.DataFrame(movies_dict)

similarity = pickle.load(
    open(similarity_path, 'rb')
)


st.title('Movie Recommender System')

selected_movie_name = st.selectbox(
    'Choose a movie to recommend',
    movies['title'].values
)

if st.button('Recommend'):

    name, posters = recommend(selected_movie_name)

    cols = st.columns(5)

    for i in range(len(name)):

        with cols[i]:

            st.text(name[i])

            if posters[i] is not None:
                st.image(posters[i])
            else:
                st.write("Poster unavailable")





