import joblib
import pandas as pd

# Load trained files
movies = pd.read_pickle("movies.pkl")
model = joblib.load("recommendation_model.pkl")
tfidf_matrix = joblib.load("tfidf_matrix.pkl")


def get_recommendations(movie_title, n=10):

    matches = movies[
        movies["title"].str.lower() == movie_title.lower()
    ]

    if matches.empty:
        return []

    movie_index = matches.index[0]

    distances, indices = model.kneighbors(
        tfidf_matrix[movie_index],
        n_neighbors=n + 1
    )

    recommendations = []

    for index in indices[0][1:]:
        recommendations.append(movies.iloc[index]["title"])

    return recommendations


# Movies used for testing
test_movies = [
    "Toy Story",
    "Jumanji",
    "The Lion King",
    "Titanic",
    "Avatar"
]

print("=" * 50)
print("MOVIE RECOMMENDATION SYSTEM - TEST")
print("=" * 50)

passed = 0
total = len(test_movies)

for movie in test_movies:

    recommendations = get_recommendations(movie)

    if recommendations:
        print(f"\n✅ TEST PASSED: {movie}")
        print("Recommendations:")

        for i, recommendation in enumerate(recommendations, 1):
            print(f"{i}. {recommendation}")

        passed += 1

    else:
        print(f"\n❌ TEST FAILED: {movie}")

print("\n" + "=" * 50)
print(f"TEST RESULT: {passed}/{total} tests passed")
print("=" * 50)