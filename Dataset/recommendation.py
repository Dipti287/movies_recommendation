import joblib
import pandas as pd

# Load trained files
movies = pd.read_pickle("movies.pkl")
model = joblib.load("recommendation_model.pkl")
tfidf_matrix = joblib.load("tfidf_matrix.pkl")


def recommend_movie(movie_title, number_of_recommendations=10):

    # Find movie by title
    matches = movies[
        movies["title"].fillna("").str.lower().str.strip()
        == movie_title.lower().strip()
    ]

    if matches.empty:
        return pd.DataFrame()

    # Get movie index
    movie_index = matches.index[0]

    # Find nearest movies
    distances, indices = model.kneighbors(
        tfidf_matrix[movie_index],
        n_neighbors=number_of_recommendations + 1
    )

    recommendations = []

    for distance, index in zip(
        distances[0][1:],
        indices[0][1:]
    ):

        similarity = (1 - distance) * 100

        recommendations.append({
            "title": movies.iloc[index]["title"],
            "overview": movies.iloc[index]["overview"],
            "similarity": similarity,
            "index": index
        })

    return pd.DataFrame(recommendations)


# Terminal testing
if __name__ == "__main__":

    movie_name = input("🎥 Enter a movie name: ")

    results = recommend_movie(movie_name, 10)

    if results.empty:
        print(f"\n❌ Movie '{movie_name}' not found.")

    else:
        print(
            f"\n🎬 Movies similar to '{movie_name}':\n"
        )

        for i, row in results.iterrows():

            print(
                f"{i + 1}. {row['title']} "
                f"({row['similarity']:.2f}% similarity)"
            )