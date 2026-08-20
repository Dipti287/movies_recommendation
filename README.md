# 🎬 Find Your Next Fab --- Movie Recommendation System

A **Streamlit-based movie discovery and recommendation web application**
built with Python.

## ✨ Features

-   🔎 Search movies by title, genre, or description
-   🎭 Filter movies by genre
-   ⭐ Filter movies by minimum rating
-   🎬 Display movie posters
-   📅 Display release year
-   ⏱️ Display movie duration
-   📝 Display movie descriptions
-   ✨ Generate movie recommendations
-   🌙 Modern dark/purple Streamlit interface
-   📊 Supports a large movie dataset stored in CSV format

## 🛠️ Technologies

-   **Python**
-   **Streamlit** --- Web interface
-   **Pandas** --- CSV/data processing
-   **AST** --- Genre data parsing
-   **TMDB image URLs** --- Movie posters
-   **CSV** --- Movie dataset

## 📂 Project Structure

``` text
Recommendation_system/
└── Dataset/
    ├── app.py
    ├── movies_metadata.csv
    ├── ratings.csv
    ├── ratings_small.csv
    ├── links.csv
    ├── links_small.csv
    ├── credits.csv
    ├── keywords.csv
    └── README.md
```

The current Streamlit application primarily uses
**`movies_metadata.csv`** for movie information.

## 📊 Dataset

The main dataset contains fields such as:

-   Movie title
-   Release date
-   Genres
-   Runtime
-   Overview/description
-   Average rating
-   Poster path

The application cleans and processes these fields before displaying
them.

## ⚙️ Installation

### 1. Clone the repository

``` bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
cd YOUR-REPOSITORY
```

### 2. Create a virtual environment (recommended)

``` bash
python -m venv venv
```

On Windows:

``` bash
venv\Scripts\activate
```

### 3. Install dependencies

Create a `requirements.txt` file:

``` text
streamlit
pandas
```

Then run:

``` bash
pip install -r requirements.txt
```

## ▶️ Run the Application

Open a terminal in the folder containing `app.py`:

``` bash
streamlit run app.py
```

The application will normally be available at:

``` text
http://localhost:8501
```

## 🔍 How It Works

### Search

Enter a movie name in the search box. The application searches the movie
collection and displays matching results.

### Genre Filter

Select a genre from the dropdown to display movies belonging to that
genre.

### Rating Filter

Choose a minimum rating:

``` text
Any
6+
7+
8+
9+
```

### Recommendations

Click **Get My Recommendations** to receive recommendations from the
currently filtered movies.

The current recommendation logic ranks matching movies by their rating
and displays the highest-rated results.

## 🖼️ Movie Posters

Movie posters are displayed using TMDB poster paths.

The application constructs poster URLs using:

``` text
https://image.tmdb.org/t/p/w500/
```

If a poster is unavailable, the application displays a fallback message.

## 🚀 Future Improvements

-   🤖 Implement a true content-based recommendation algorithm
-   🧠 Add TF-IDF and cosine similarity
-   ⭐ Use `ratings.csv` for personalized recommendations
-   🎭 Combine genres, keywords, cast, and descriptions
-   🎬 Add a detailed movie page
-   ❤️ Add favorites/watchlist functionality
-   📈 Add movie statistics and visualizations
-   ☁️ Deploy with Streamlit Community Cloud
-   ⚡ Optimize loading for very large datasets

## ⚠️ Notes

-   Keep `movies_metadata.csv` in the expected dataset folder.
-   Large CSV datasets may take some time to load.
-   Poster availability depends on the corresponding poster path.
-   Never upload passwords, API keys, or other secrets to GitHub.

## 📌 Recommendation Flow

``` text
User preferences
       ↓
Search movies
       ↓
Genre filter
       ↓
Rating filter
       ↓
Rank matching movies by rating
       ↓
Display recommendations
```

## 👨‍💻 Author

**Ashutosh Pandey**

Python + Streamlit Movie Recommendation Project.

## ⭐ Support

If you like the project, consider giving the GitHub repository a ⭐ and
improving it with new recommendation features.

------------------------------------------------------------------------

**Made with Python 🐍 and Streamlit 🎬**
