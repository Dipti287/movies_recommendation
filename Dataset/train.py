import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import NearestNeighbors

print("Loading dataset...")

# Load movie dataset
movies = pd.read_csv("movies_metadata.csv", low_memory=False)

# Keep required columns
movies = movies[["title", "overview"]].dropna()

# Remove duplicate movie titles
movies = movies.drop_duplicates(subset="title").reset_index(drop=True)

print("Movies available:", len(movies))

# Create TF-IDF vectorizer
print("Creating TF-IDF matrix...")

tfidf = TfidfVectorizer(
    stop_words="english",
    max_features=50000
)

tfidf_matrix = tfidf.fit_transform(movies["overview"])

print("TF-IDF matrix shape:", tfidf_matrix.shape)

# Create nearest-neighbor model
print("Training recommendation model...")

model = NearestNeighbors(
    metric="cosine",
    algorithm="brute",
    n_neighbors=11
)

model.fit(tfidf_matrix)

# Save everything needed for recommendation
joblib.dump(tfidf, "tfidf_vectorizer.pkl")
joblib.dump(tfidf_matrix, "tfidf_matrix.pkl")
joblib.dump(model, "recommendation_model.pkl")
movies.to_pickle("movies.pkl")

print("\nTraining completed successfully! ✅")
print("Saved files:")
print(" - tfidf_vectorizer.pkl")
print(" - tfidf_matrix.pkl")
print(" - recommendation_model.pkl")
print(" - movies.pkl")