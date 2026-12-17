from flask import Flask, jsonify, request
from recommender import df, find_similar, search_songs

app = Flask(__name__)
app.json.sort_keys = False

# Returns the first 10 songs
@app.get("/songs")
def get_songs():
    songs = df[["name", "artists"]].head(10)
    return jsonify(songs.to_dict("records"))

# Returns the 5 songs most similar to the song with the given id
@app.get("/recommend")
def recommend_song():
    song_id = request.args.get("id")

    if not song_id:
        return jsonify({"error": "You must provide a song id"}), 400

    similar_songs = find_similar(song_id)

    if similar_songs is None:
        return jsonify({"error": f"No song with the id {song_id}"}), 404

    return jsonify(similar_songs)

# Returns up to 10 songs whose name contains the search text
@app.get("/search")
def search():
    text = request.args.get("q")

    if not text:
        return jsonify({"error": "You must provide a search text"}), 400

    results = search_songs(text)
    return jsonify(results)


if __name__ == "__main__":
    app.run(host="0.0.0.0")