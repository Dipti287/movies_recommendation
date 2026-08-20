import streamlit as st

# ============================================================
# Find Your Next Fab
# Movie Search + Genre Filter + Rating Filter + Recommendations
# ============================================================

st.set_page_config(
    page_title="Find Your Next Fab",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ============================================================
# CSS
# ============================================================

st.markdown(
    """
    <style>
    .stApp {
        background:
            radial-gradient(circle at 10% 10%, rgba(100,60,255,.22), transparent 30%),
            radial-gradient(circle at 90% 10%, rgba(220,70,255,.16), transparent 30%),
            linear-gradient(135deg, #080812, #111126 50%, #080810);
        color: white;
    }

    .block-container {
        max-width: 1450px;
        padding-top: 2rem;
        padding-bottom: 4rem;
    }

    .hero {
        padding: 50px;
        border-radius: 28px;
        background: linear-gradient(
            135deg,
            rgba(102, 55, 255, .95),
            rgba(42, 24, 83, .95)
        );
        border: 1px solid rgba(255,255,255,.12);
        box-shadow: 0 25px 80px rgba(55,25,150,.35);
        margin-bottom: 35px;
    }

    .hero-badge {
        display: inline-block;
        padding: 8px 15px;
        border-radius: 30px;
        background: rgba(255,255,255,.13);
        color: white;
        font-size: 13px;
        font-weight: 700;
        margin-bottom: 18px;
    }

    .hero h1 {
        color: white;
        font-size: 58px;
        line-height: 1;
        margin: 0 0 18px 0;
        font-weight: 800;
    }

    .hero p {
        color: rgba(255,255,255,.78);
        font-size: 17px;
        max-width: 720px;
        line-height: 1.7;
        margin: 0;
    }

    .section-title {
        color: white;
        font-size: 30px;
        font-weight: 800;
        margin-top: 25px;
        margin-bottom: 5px;
    }

    .section-subtitle {
        color: #9999b2;
        margin-bottom: 20px;
    }

    .count {
        color: #d5c9ff;
        font-size: 16px;
        font-weight: 700;
        margin: 20px 0;
    }

    .movie-card {
        background: rgba(25,25,45,.92);
        border: 1px solid rgba(255,255,255,.08);
        border-radius: 20px;
        padding: 12px;
        margin-bottom: 25px;
        box-shadow: 0 15px 40px rgba(0,0,0,.28);
    }

    .movie-card:hover {
        border-color: rgba(170,100,255,.55);
    }

    .movie-name {
        color: white;
        font-size: 18px;
        font-weight: 800;
        margin-top: 12px;
        margin-bottom: 6px;
        min-height: 45px;
    }

    .movie-info {
        color: #a6a6bc;
        font-size: 13px;
        margin-bottom: 7px;
    }

    .movie-description {
        color: #9999ae;
        font-size: 13px;
        line-height: 1.55;
        min-height: 62px;
    }

    .genre {
        display: inline-block;
        padding: 5px 9px;
        border-radius: 8px;
        background: rgba(130,80,255,.16);
        color: #c9b4ff;
        font-size: 11px;
        font-weight: 700;
        margin-top: 5px;
    }

    .rating {
        color: #ffd447;
        font-weight: 800;
    }

    .recommend-box {
        padding: 20px;
        border-radius: 18px;
        background: linear-gradient(
            135deg,
            rgba(120,70,255,.18),
            rgba(220,70,255,.12)
        );
        border: 1px solid rgba(170,90,255,.25);
        margin: 25px 0;
    }

    .footer {
        text-align: center;
        color: #707087;
        padding: 40px 0 10px 0;
    }

    div[data-testid="stTextInput"] input {
        background: rgba(255,255,255,.06) !important;
        color: white !important;
        border: 1px solid rgba(255,255,255,.14) !important;
        border-radius: 12px !important;
    }

    div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
        background: rgba(255,255,255,.06) !important;
        color: white !important;
        border: 1px solid rgba(255,255,255,.14) !important;
        border-radius: 12px !important;
    }

    div[data-testid="stSlider"] label,
    div[data-testid="stSelectbox"] label,
    div[data-testid="stTextInput"] label {
        color: #d8d8e8 !important;
        font-weight: 700 !important;
    }

    div[data-testid="stButton"] button {
        width: 100%;
        border: 0;
        border-radius: 12px;
        color: white;
        font-weight: 800;
        background: linear-gradient(90deg,#783cff,#d34cff);
        box-shadow: 0 8px 25px rgba(130,50,255,.25);
    }

    div[data-testid="stButton"] button:hover {
        color: white;
        background: linear-gradient(90deg,#8d55ff,#df62ff);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ============================================================
# MOVIE DATA
# ============================================================

MOVIES = [
    {
        "title": "The Dark Knight",
        "year": 2008,
        "genre": "Action",
        "rating": 9.0,
        "duration": "2h 32m",
        "description": "Batman faces a criminal mastermind who pushes Gotham into chaos.",
        "poster": "https://image.tmdb.org/t/p/w500/qJ2tW6WMUDux911r6m7haRef0WH.jpg",
    },
    {
        "title": "The Shawshank Redemption",
        "year": 1994,
        "genre": "Drama",
        "rating": 9.3,
        "duration": "2h 22m",
        "description": "Two prisoners develop an enduring friendship while holding onto hope.",
        "poster": "https://image.tmdb.org/t/p/w500/q6y0Go1tsGEsmtFryDOJo3dEmqu.jpg",
    },
    {
        "title": "Inception",
        "year": 2010,
        "genre": "Sci-Fi",
        "rating": 8.8,
        "duration": "2h 28m",
        "description": "A skilled thief enters dreams to steal secrets and attempt the impossible.",
        "poster": "https://image.tmdb.org/t/p/w500/oYuLEt3zVCKq57qu2F8dT7NIa6f.jpg",
    },
    {
        "title": "Interstellar",
        "year": 2014,
        "genre": "Sci-Fi",
        "rating": 8.7,
        "duration": "2h 49m",
        "description": "Explorers travel beyond our galaxy in search of a future for humanity.",
        "poster": "https://image.tmdb.org/t/p/w500/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg",
    },
    {
        "title": "The Matrix",
        "year": 1999,
        "genre": "Sci-Fi",
        "rating": 8.7,
        "duration": "2h 16m",
        "description": "A hacker discovers that reality is not what it appears to be.",
        "poster": "https://image.tmdb.org/t/p/w500/f89U3ADr1oiB1s9GkdPOEpXUk5H.jpg",
    },
    {
        "title": "Avatar",
        "year": 2009,
        "genre": "Sci-Fi",
        "rating": 7.9,
        "duration": "2h 42m",
        "description": "A marine discovers a spectacular alien world and its people.",
        "poster": "https://image.tmdb.org/t/p/w500/jRXYjXNq0Cs2TcJjLkki24MLp7u.jpg",
    },
    {
        "title": "Avengers: Endgame",
        "year": 2019,
        "genre": "Action",
        "rating": 8.4,
        "duration": "3h 1m",
        "description": "The Avengers make one final attempt to reverse a devastating loss.",
        "poster": "https://image.tmdb.org/t/p/w500/or06FN3Dka5tukK1e9sl16pB3iy.jpg",
    },
    {
        "title": "Avengers: Infinity War",
        "year": 2018,
        "genre": "Action",
        "rating": 8.4,
        "duration": "2h 29m",
        "description": "Earth's heroes unite against an enemy seeking unimaginable power.",
        "poster": "https://image.tmdb.org/t/p/w500/7WsyChQLEftFiDOVTGkv3hFpyyt.jpg",
    },
    {
        "title": "Spider-Man: No Way Home",
        "year": 2021,
        "genre": "Action",
        "rating": 8.2,
        "duration": "2h 28m",
        "description": "Peter Parker's world changes when the multiverse begins to open.",
        "poster": "https://image.tmdb.org/t/p/w500/1g0dhYtq4irTY1GPXvft6k4YLjm.jpg",
    },
    {
        "title": "Iron Man",
        "year": 2008,
        "genre": "Action",
        "rating": 7.9,
        "duration": "2h 6m",
        "description": "A billionaire inventor builds an advanced suit and becomes a hero.",
        "poster": "https://image.tmdb.org/t/p/w500/78lPtwv72eTNqFW9COBYI0dWDJa.jpg",
    },
    {
        "title": "Black Panther",
        "year": 2018,
        "genre": "Action",
        "rating": 7.3,
        "duration": "2h 14m",
        "description": "A new king must defend Wakanda from a powerful challenger.",
        "poster": "https://image.tmdb.org/t/p/w500/uxzzxijgPIY7slzFvMotPv8wjKA.jpg",
    },
    {
        "title": "Gladiator",
        "year": 2000,
        "genre": "Action",
        "rating": 8.5,
        "duration": "2h 35m",
        "description": "A betrayed Roman general fights for justice and freedom.",
        "poster": "https://image.tmdb.org/t/p/w500/ty8TGRuvJLPUmAR1H1nRIsgwvim.jpg",
    },
    {
        "title": "The Lord of the Rings",
        "year": 2001,
        "genre": "Fantasy",
        "rating": 8.8,
        "duration": "2h 58m",
        "description": "A young hobbit begins a dangerous journey to destroy a powerful ring.",
        "poster": "https://image.tmdb.org/t/p/w500/6oom5QYQ2yQTMJIbnvbkBL9cHo6.jpg",
    },
    {
        "title": "Harry Potter and the Philosopher's Stone",
        "year": 2001,
        "genre": "Fantasy",
        "rating": 7.6,
        "duration": "2h 32m",
        "description": "A young wizard discovers his magical heritage and enters Hogwarts.",
        "poster": "https://image.tmdb.org/t/p/w500/hziiv14OpD73u9gAak4XDDfBKa2.jpg",
    },
    {
        "title": "Doctor Strange",
        "year": 2016,
        "genre": "Fantasy",
        "rating": 7.5,
        "duration": "1h 55m",
        "description": "A brilliant surgeon enters a hidden world of magic and dimensions.",
        "poster": "https://image.tmdb.org/t/p/w500/mzPnP190YLV4KFL3ZgsP7AsPEd2.jpg",
    },
    {
        "title": "Jurassic Park",
        "year": 1993,
        "genre": "Adventure",
        "rating": 8.2,
        "duration": "2h 7m",
        "description": "A dinosaur theme park becomes a fight for survival.",
        "poster": "https://image.tmdb.org/t/p/w500/oU7Oq2kFAAlGqbU4VoAE36g4hoI.jpg",
    },
    {
        "title": "Guardians of the Galaxy",
        "year": 2014,
        "genre": "Adventure",
        "rating": 8.0,
        "duration": "2h 1m",
        "description": "A group of unlikely heroes joins forces to protect the galaxy.",
        "poster": "https://image.tmdb.org/t/p/w500/r7vmZjiyZw9rpJMQJdXpjgiCOk9.jpg",
    },
    {
        "title": "Jumanji: Welcome to the Jungle",
        "year": 2017,
        "genre": "Adventure",
        "rating": 6.9,
        "duration": "1h 59m",
        "description": "Four students are pulled into a dangerous video game adventure.",
        "poster": "https://image.tmdb.org/t/p/w500/fZmoCfXAzxwtPg9vFxkboxog4wt.jpg",
    },
    {
        "title": "Toy Story",
        "year": 1995,
        "genre": "Animation",
        "rating": 8.3,
        "duration": "1h 21m",
        "description": "A group of toys discovers friendship, jealousy and adventure.",
        "poster": "https://image.tmdb.org/t/p/w500/uXDfjJbdP4ijW5hWSBrPrlKpxab.jpg",
    },
    {
        "title": "Finding Nemo",
        "year": 2003,
        "genre": "Animation",
        "rating": 8.2,
        "duration": "1h 40m",
        "description": "A nervous father crosses the ocean searching for his lost son.",
        "poster": "https://image.tmdb.org/t/p/w500/eHuGQ10FUzK1mdOY69wF5pGgEf5.jpg",
    },
    {
        "title": "Up",
        "year": 2009,
        "genre": "Animation",
        "rating": 8.3,
        "duration": "1h 36m",
        "description": "An elderly man begins an extraordinary adventure with a young scout.",
        "poster": "https://image.tmdb.org/t/p/w500/mFvoEwSfLqbcWwFsDjQebn9bzFe.jpg",
    },
    {
        "title": "Coco",
        "year": 2017,
        "genre": "Animation",
        "rating": 8.4,
        "duration": "1h 45m",
        "description": "A young musician journeys into the colorful world of his ancestors.",
        "poster": "https://image.tmdb.org/t/p/w500/gGEsBPAijhVUFoiNpgZXqRVWJt2.jpg",
    },
    {
        "title": "Inside Out",
        "year": 2015,
        "genre": "Animation",
        "rating": 8.1,
        "duration": "1h 35m",
        "description": "Emotions inside a young girl's mind struggle to help her adapt to change.",
        "poster": "https://image.tmdb.org/t/p/w500/2H1TmgdfNtsKlU9jKdeNyYL5y8T.jpg",
    },
    {
        "title": "Titanic",
        "year": 1997,
        "genre": "Romance",
        "rating": 7.9,
        "duration": "3h 14m",
        "description": "Two young people from different worlds find love aboard a legendary ship.",
        "poster": "https://image.tmdb.org/t/p/w500/9xjZS2rlVxm8SFx8kPC3aIGCOYQ.jpg",
    },
    {
        "title": "La La Land",
        "year": 2016,
        "genre": "Romance",
        "rating": 8.0,
        "duration": "2h 8m",
        "description": "A musician and an aspiring actress chase their dreams in Los Angeles.",
        "poster": "https://image.tmdb.org/t/p/w500/uDO8zWDhfWwoFdKS4fzkUJt0Rf0.jpg",
    },
    {
        "title": "Forrest Gump",
        "year": 1994,
        "genre": "Drama",
        "rating": 8.8,
        "duration": "2h 22m",
        "description": "An extraordinary life unfolds through decades of American history.",
        "poster": "https://image.tmdb.org/t/p/w500/arw2vcBveWOVZr6pxd9XTd1TdQa.jpg",
    },
    {
        "title": "The Prestige",
        "year": 2006,
        "genre": "Drama",
        "rating": 8.5,
        "duration": "2h 10m",
        "description": "Two rival magicians become obsessed with creating the ultimate illusion.",
        "poster": "https://image.tmdb.org/t/p/w500/37Fr7lY4QBHsuxlLJIfTNxW6nGW.jpg",
    },
    {
        "title": "The Social Network",
        "year": 2010,
        "genre": "Drama",
        "rating": 7.8,
        "duration": "2h 0m",
        "description": "The creation of a major social network changes friendship and business forever.",
        "poster": "https://image.tmdb.org/t/p/w500/n0ybibhJtQ5icDqTp8eRytcIHJx.jpg",
    },
    {
        "title": "Home Alone",
        "year": 1990,
        "genre": "Comedy",
        "rating": 7.7,
        "duration": "1h 43m",
        "description": "A young boy must protect his house when two burglars arrive.",
        "poster": "https://image.tmdb.org/t/p/w500/onTSipZ8R3bliBdKfPtsDuHTdlL.jpg",
    },
    {
        "title": "The Hangover",
        "year": 2009,
        "genre": "Comedy",
        "rating": 7.7,
        "duration": "1h 40m",
        "description": "A bachelor party goes wildly wrong during a trip to Las Vegas.",
        "poster":"https://image.tmdb.org/t/p/w500/uluhlXubGu1VxU63X9VHCLWDAYP.jpg",
    },
    {
        "title": "A Quiet Place",
        "year": 2018,
        "genre": "Horror",
        "rating": 7.5,
        "duration": "1h 30m",
        "description": "A family survives in silence while avoiding mysterious creatures.",
        "poster":  "https://image.tmdb.org/t/p/w500/nAU74GmpUk7t5iklEp3bufwDq4n.jpg",
    },
    {
        "title": "Get Out",
        "year": 2017,
        "genre": "Horror",
        "rating": 7.6,
        "duration": "1h 44m",
        "description": "A weekend visit becomes increasingly unsettling and mysterious.",
        "poster": "https://image.tmdb.org/t/p/w500/mE24wUCfjK8AoBBjaMjho7Rczr7.jpg",
    },
]

# ============================================================
# HERO
# ============================================================

st.markdown(
    """
    <div class="hero">
        <div class="hero-badge">🎬 PERSONAL MOVIE DISCOVERY</div>
        <h1>Find your next Fab</h1>
        <p>
            Discover movies you will love. Search thousands of possibilities,
            filter by genre and rating, and get personalized recommendations.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ============================================================
# FILTERS
# ============================================================

st.markdown(
    '<div class="section-title">Find your next Fab</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="section-subtitle">Search and refine the collection below.</div>',
    unsafe_allow_html=True,
)

col1, col2, col3 = st.columns([2, 1, 1])

with col1:
    search = st.text_input(
        "Search movies",
        placeholder="🔎  Search by movie name...",
    )

genres = ["All Genres"] + sorted(
    list(set(movie["genre"] for movie in MOVIES))
)

with col2:
    selected_genre = st.selectbox(
        "Genre",
        genres,
    )

with col3:
    minimum_rating = st.selectbox(
        "Minimum Rating",
        ["Any", "6+", "7+", "8+", "9+"],
    )

# ============================================================
# FILTER MOVIES
# ============================================================

filtered_movies = MOVIES.copy()

if search.strip():
    search_text = search.lower().strip()

    filtered_movies = [
        movie
        for movie in filtered_movies
        if search_text in movie["title"].lower()
        or search_text in movie["genre"].lower()
    ]

if selected_genre != "All Genres":
    filtered_movies = [
        movie
        for movie in filtered_movies
        if movie["genre"] == selected_genre
    ]

if minimum_rating != "Any":
    rating_value = float(minimum_rating.replace("+", ""))

    filtered_movies = [
        movie
        for movie in filtered_movies
        if movie["rating"] >= rating_value
    ]

# ============================================================
# COUNT
# ============================================================

st.markdown(
    f'<div class="count">🎥 {len(filtered_movies)} movie(s) found</div>',
    unsafe_allow_html=True,
)

# ============================================================
# RECOMMENDATION BUTTON
# ============================================================

recommend_col1, recommend_col2, recommend_col3 = st.columns(
    [1, 2, 1]
)

with recommend_col2:
    recommend_clicked = st.button(
        "✨ Get My Recommendations",
        use_container_width=True,
    )

if recommend_clicked:
    if filtered_movies:
        recommendations = sorted(
            filtered_movies,
            key=lambda movie: movie["rating"],
            reverse=True,
        )[:6]

        st.markdown(
            '<div class="recommend-box">',
            unsafe_allow_html=True,
        )

        st.markdown(
            "### ✨ Recommended for you",
        )

        st.write(
            "Based on your current search, genre and rating preferences:"
        )

        for movie in recommendations:
            st.write(
                f"🎬 **{movie['title']}** — "
                f"{movie['genre']} · ⭐ {movie['rating']}"
            )

        st.markdown("</div>", unsafe_allow_html=True)

# ============================================================
# MOVIE CARDS
# IMPORTANT:
# NO RAW HTML IS USED FOR THE MOVIE CONTENT.
# ============================================================

if not filtered_movies:

    st.warning(
        "No movies found. Try another title, genre, or rating."
    )

else:

    # Four movies per row
    for start in range(0, len(filtered_movies), 4):

        row_movies = filtered_movies[start:start + 4]

        columns = st.columns(4)

        for column, movie in zip(columns, row_movies):

            with column:

                # Card opening
                st.markdown(
                    '<div class="movie-card">',
                    unsafe_allow_html=True,
                )

                # REAL IMAGE
                st.image(
                    movie["poster"],
                    use_container_width=True,
                )

                # NORMAL STREAMLIT TEXT
                st.markdown(
                    f'<div class="movie-name">{movie["title"]}</div>',
                    unsafe_allow_html=True,
                )

                st.markdown(
                    f"""
                    <div class="movie-info">
                        {movie["year"]} &nbsp;•&nbsp;
                        {movie["duration"]} &nbsp;•&nbsp;
                        <span class="rating">⭐ {movie["rating"]}</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                st.markdown(
                    f'<span class="genre">{movie["genre"]}</span>',
                    unsafe_allow_html=True,
                )

                st.markdown(
                    f'<div class="movie-description">{movie["description"]}</div>',
                    unsafe_allow_html=True,
                )

                # Card closing
                st.markdown(
                    "</div>",
                    unsafe_allow_html=True,
                )

# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer">
        🎬 Find Your Next Fab &nbsp;•&nbsp; Movie Recommendation System
    </div>
    """,
    unsafe_allow_html=True,
)