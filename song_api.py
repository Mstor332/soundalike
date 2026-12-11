from flask import Flask, jsonify, request
from recommender import df, find_similar

app = Flask(__name__)
app.json.sort_keys = False

# Returns the first 10 songs
@app.get("/songs")
def get_songs():
    songs = df[["name", "artists"]].head(10)
    return jsonify(songs.to_dict("records"))

# Returns 5 similar songs to the inputted song
@app.get("/recommend")
def recommend_song():
    song_name = request.args.get("song")

    if not song_name:
        return jsonify({"error": "You must provide a song"}), 400
    
    similar_songs = find_similar(song_name)

    if similar_songs is None:
        return jsonify({"error": f"No song with the name {song_name}"}), 404

    return jsonify(similar_songs)


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)