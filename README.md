# Soundalike

Search for a song or artist, pick the right song, and Soundalike recommends
5 songs with a similar sound, based on Spotify audio features like tempo,
energy and danceability.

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
git clone https://github.com/Mstor332/soundalike.git
cd soundalike
uv sync
```

Run the API and the frontend in two terminals:

```
uv run song_api.py                  # terminal 1
uv run streamlit run song_app.py    # terminal 2
```

The API takes a few seconds to load the dataset. Wait until it says
"Running on http://127.0.0.1:5000" before searching.

Open http://localhost:8501 in your browser.

## API

| Method | Endpoint | Description |
|---|---|---|
| GET | `/songs` | Returns the first 10 songs |
| GET | `/search?q=<text>` | Returns up to 10 songs where every word is in the name or artist |
| GET | `/recommend?id=<song id>` | Returns the chosen song and 5 similar songs |

Errors: `400` if `q` or `id` is missing, `404` if no song has the given id.