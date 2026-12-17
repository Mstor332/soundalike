import ast

import numpy as np
import pandas as pd


# Turns "['Ciara', 'Justin Timberlake']" into "Ciara, Justin Timberlake"
def clean_artists(text):
    artist_list = ast.literal_eval(text)
    return ", ".join(artist_list)


# Load data, remove duplicates and clean up artist names
df = pd.read_csv("data.csv")
df = df.drop_duplicates(subset=["name", "artists"]).reset_index(drop=True)
df["artists"] = df["artists"].apply(clean_artists)

features = [
    "tempo", "energy", "loudness", "speechiness", "key", "danceability",
    "instrumentalness", "mode", "acousticness", "valence", "liveness",
]

# Remove rows with missing values and silent tracks / bad data
df = df.dropna(subset=features).reset_index(drop=True)
df = df[df["tempo"] > 0].reset_index(drop=True)

# Build the vector space and scale all features to 0-1
vector_space = df[features].to_numpy()

min_val = vector_space.min(axis=0)
max_val = vector_space.max(axis=0)
range_val = np.where(max_val - min_val == 0, 1, max_val - min_val)

vector_space_scaled = (vector_space - min_val) / range_val


# Calculates cosine similarity between two vectors
def cosine_similarity(a, b):
    length = np.linalg.norm(a) * np.linalg.norm(b)
    if length == 0:
        return 0
    return np.dot(a, b) / length

# Returns the 10 most popular songs where every search word is in the name or artist
def search_songs(text):
    matches = df

    for word in text.split():
        combined = matches["name"] + " " + matches["artists"]
        matches = matches[combined.str.contains(word, case=False, regex=False)]

    top10 = matches.sort_values(by="popularity", ascending=False).head(10)

    return top10[["id", "name", "artists"]].to_dict("records")

# Finds the 5 songs most similar to the song with song_id
def find_similar(song_id):
    matches = df[df["id"] == song_id]

    if len(matches) == 0:
        return None

    chosen_index = matches.index[0]
    searched_song = df.loc[chosen_index, ["name", "artists"]].to_dict()
    song_vector = vector_space_scaled[chosen_index]

    similarities = []
    for v in vector_space_scaled:
        similarities.append(cosine_similarity(song_vector, v))

    scored = df.assign(similarity_score=similarities)
    top5 = scored.sort_values(by="similarity_score", ascending=False).iloc[1:6]

    recommendations = top5[["name", "artists", "similarity_score"]].to_dict("records")
    return {"searched": searched_song, "recommendations": recommendations}