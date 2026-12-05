<div align="center">

# 🎬 Movie Recommender System

**Discover your next favourite movie with content-based recommendations.**

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Open%20App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://akshay-movie-recommender-system.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Built%20with-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![GitHub](https://img.shields.io/badge/Source-GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/akshayrao23-afk/movie-recommender-system)

</div>

---

## 📌 Overview

The **Movie Recommender System** is a web application that suggests movies similar to a title selected by the user. Choose a movie from the dropdown and click **Recommend** to view five related movie suggestions with their posters.

The application is built with **Python** and **Streamlit**, and uses precomputed movie data and similarity scores to generate recommendations. Movie posters are retrieved using the **TMDB API**.

🌐 **Try the live application:** [akshay-movie-recommender-system.streamlit.app](https://akshay-movie-recommender-system.streamlit.app/)

## ✨ Features

- 🔎 **Movie selection** — choose a title from the available movie list.
- 🎯 **Similar movie suggestions** — receive five recommendations for the selected movie.
- 🖼️ **Movie posters** — view poster images alongside recommendation titles.
- ⚡ **Quick interaction** — get recommendations with a single click.
- 🌐 **Live deployment** — access the app through a public Streamlit URL.
- 🔐 **API key configuration** — keep the TMDB API key in Streamlit secrets rather than hard-coding it in the application.

## 🖥️ Screenshots

The following screenshots show recommendations for different selected movies.

### Avatar
![Avatar movie recommendations](screenshots/recommendations-avatar.png)

### Spider-Man 3
![Spider-Man movie recommendations](screenshots/recommendations-spider-man.png)

### The Chronicles of Narnia: Prince Caspian
![Narnia movie recommendations](screenshots/recommendations-narnia.png)

### Brave
![Brave movie recommendations](screenshots/recommendations-brave.png)

### Men in Black 3
![Men in Black movie recommendations](screenshots/recommendations-men-in-black.png)

## 🧰 Tech Stack

| Technology | Purpose |
|---|---|
| **Python** | Core programming language |
| **Streamlit** | Interactive web application and user interface |
| **Pandas** | Working with movie data |
| **Scikit-learn / similarity workflow** | Supporting the movie-similarity recommendation process |
| **Pickle** | Loading the saved movie data and similarity matrix |
| **TMDB API** | Fetching movie poster images |
| **Git & GitHub** | Version control and source-code hosting |
| **Streamlit Community Cloud** | Public application deployment |

## ⚙️ How It Works

1. The user selects a movie from the dropdown list.
2. The application finds the selected movie in the stored movie dataset.
3. It uses the precomputed similarity data to identify movies with similar content.
4. The application selects the top five recommendations.
5. The TMDB API is used to retrieve poster images for the recommended titles.
6. Streamlit displays the movie names and posters on the page.

> **Note:** Recommendations depend on the movie data and similarity file included with the project.

## 📁 Project Structure

A typical project layout for this application is shown below. Your local folder may contain additional development files.

```text
movie-recommender-system/
│
├── app.py
├── main.py
├── movies_dict.pkl
├── similarity.pkl
├── requirements.txt
├── .gitignore
│
└── .streamlit/
    └── secrets.toml       # Local only; do not commit this file
```

## 🚀 Run Locally

Follow these steps to run the application on your computer.

### 1. Clone the repository

```bash
git clone https://github.com/akshayrao23-afk/movie-recommender-system.git
cd movie-recommender-system
```

### 2. Create and activate a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the TMDB API key

Create a folder named `.streamlit` in the project root if it does not already exist. Inside it, create a file named `secrets.toml`:

```toml
TMDB_API_KEY = "your_tmdb_api_key"
```

Replace the placeholder with your own TMDB API key.

**Important:** Never upload `secrets.toml`, API keys, passwords, or other credentials to GitHub. The `.gitignore` file should exclude `.streamlit/secrets.toml`.

### 5. Start the Streamlit application

```bash
streamlit run app.py
```

Streamlit will provide a local URL (usually `http://localhost:8501`) where you can use the app.

## ☁️ Deployment

The project is deployed using **Streamlit Community Cloud** and connected to the GitHub repository.

To deploy your own copy:

1. Push the project code to a GitHub repository.
2. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/).
3. Select **Create app** and connect your repository.
4. Select the correct branch and the Streamlit entry-point file (`app.py`).
5. Open the app's **Settings / Secrets** section.
6. Add your secret in TOML format:

   ```toml
   TMDB_API_KEY = "your_tmdb_api_key"
   ```

7. Save the settings and allow the app to restart.

**Live project:** [Open Movie Recommender System](https://akshay-movie-recommender-system.streamlit.app/)

## 🔐 Security

- API credentials are stored in Streamlit secrets.
- `.streamlit/secrets.toml` should remain local and must not be committed.
- Do not expose private API keys in source code, screenshots, logs, or public repositories.
- If a key is accidentally published, revoke or rotate it with the provider.

## 🔮 Future Improvements

- Add genre, language, and release-year filters.
- Display movie ratings, release dates, and overviews.
- Add a search option for faster movie selection.
- Improve the interface with responsive recommendation cards.
- Add user watchlists and favourite movies.
- Evaluate recommendation relevance with suitable ranking metrics.

## 👨‍💻 Author

**Akshay Yadav**

- GitHub: [@akshayrao23-afk](https://github.com/akshayrao23-afk)
- Project repository: [movie-recommender-system](https://github.com/akshayrao23-afk/movie-recommender-system)
- Live application: [Movie Recommender System](https://akshay-movie-recommender-system.streamlit.app/)

---

<div align="center">

**If you find this project useful, consider giving the repository a ⭐**

*Built with Python, Streamlit, and a love for movies.*

</div>
