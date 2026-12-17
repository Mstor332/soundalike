# Soundalike

Find songs that sound like your favourite song.

Type in a song, and Soundalike recommends 5 songs with a similar sound,
based on Spotify audio features like tempo, energy and danceability.

## How it works

- Each song is turned into a vector of 11 audio features, scaled to 0-1
- Cosine similarity measures how similar two songs are (1 = very similar)
- The 5 songs with the highest score are recommended

The data is the [160k Spotify songs dataset](https://www.kaggle.com/datasets/fcpercival/160k-spotify-songs-sorted) from Kaggle.

## Project structure

```
recommender.py   Loads the data and finds similar songs
song_api.py      Flask API
song_app.py      Streamlit frontend
data.csv         The song dataset
```

## Getting started

Requires [uv](https://docs.astral.sh/uv/).

```
uv sync
```

Run the API and the frontend in two terminals:

```
uv run song_api.py                  # terminal 1
uv run streamlit run song_app.py    # terminal 2
```

Open http://localhost:8501 in your browser.

## API

| Method | Endpoint | Description |
|---|---|---|
| GET | `/songs` | Returns the first 10 songs |
| GET | `/search?q=<text>` | Returns up to 10 songs where every word is in the name or artist |
| GET | `/recommend?id=<song id>` | Returns the chosen song and 5 similar songs |

Errors: `400` if `q` or `id` is missing, `404` if no song has the given id.

More features coming soon...