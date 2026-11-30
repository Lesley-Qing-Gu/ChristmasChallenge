# CineGlobe 🌍🎬

Spin the globe and see what opens in cinemas in every country, this week and next.

This is a no-AI rebuild of my [CineGlobe](https://github.com/Lesley-Qing-Gu/CineGlobe). The original asked Google Gemini, with search grounding, to look up each country's releases every time you clicked: it was slow, needed an API key, and the AI sometimes made films up. This version reads real release data from [TMDB](https://www.themoviedb.org/) instead.

## How it works

- `fetch.py` asks TMDB, for every country on the globe, which films open in cinemas there between Monday of this week and Sunday of next week. It keeps the 20 most popular, with their local release date, rating, genres, runtime, poster, overview and IMDb ID, and writes `releases.json`. It uses only the Python standard library.
- A GitHub Action (`.github/workflows/cineglobe.yml`) runs it every day and commits the new data, so visitors never need a key.
- `index.html` draws the globe with [globe.gl](https://github.com/vasturiano/globe.gl). Countries glow brighter the more films open there; click one for its release schedule. Links like `#SE` open a country directly.

To run the fetch yourself, get a free TMDB "API Read Access Token" and run:

```
TMDB_TOKEN=eyJ... python3 days/12/fetch.py
```

## Files

- `index.html`: the globe and the release panel
- `fetch.py`: builds `releases.json` from TMDB
- `releases.json`: the data (refreshed daily)
- `countries.geojson`: country shapes (Natural Earth 1:110m, via the globe.gl examples)

This product uses the TMDB API but is not endorsed or certified by TMDB.
