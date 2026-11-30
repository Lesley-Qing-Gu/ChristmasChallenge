#!/usr/bin/env python3
"""
Build releases.json for CineGlobe: what opens in cinemas in every country, this week and next.

Data comes from TMDB (themoviedb.org). Needs a free TMDB "API Read Access Token" in the TMDB_TOKEN
environment variable (or a v3 API key in TMDB_API_KEY). Standard library only.

    TMDB_TOKEN=eyJ... python3 days/12/fetch.py

A GitHub Action runs this every day, so visitors never need a key.
"""
import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOKEN, KEY = os.environ.get("TMDB_TOKEN"), os.environ.get("TMDB_API_KEY")
PER_COUNTRY = 20          # most popular openings kept per country
THEATRICAL = (2, 3)       # TMDB release types: 2 limited theatrical, 3 theatrical


def get(path, **params):
    if KEY and not TOKEN:
        params["api_key"] = KEY
    url = f"https://api.themoviedb.org/3{path}?{urllib.parse.urlencode(params)}"
    headers = {"Accept": "application/json", "User-Agent": "CineGlobe/1.0"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 429 or e.code >= 500:
                time.sleep(1.5 * (attempt + 1))
                continue
            raise
        except urllib.error.URLError:
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"giving up on {path}")


def main():
    if not (TOKEN or KEY):
        sys.exit("Set TMDB_TOKEN (API Read Access Token) or TMDB_API_KEY first.")
    today = dt.date.today()
    start = today - dt.timedelta(days=today.weekday())        # Monday of this week
    end = start + dt.timedelta(days=13)                      # Sunday of next week
    countries = json.load(open(HERE / "countries.geojson"))["features"]
    isos = sorted({c["properties"]["iso"] for c in countries})
    genres = {g["id"]: g["name"] for g in get("/genre/movie/list", language="en")["genres"]}

    def discover(iso):
        r = get("/discover/movie", region=iso, with_release_type="2|3", sort_by="popularity.desc",
                **{"release_date.gte": start.isoformat(), "release_date.lte": end.isoformat()},
                include_adult="false", language="en-US", page=1)
        return iso, ([m["id"] for m in r.get("results", [])[:PER_COUNTRY]], r.get("total_results", 0))

    with ThreadPoolExecutor(8) as ex:
        found = dict(ex.map(discover, isos))
    by_country = {iso: v[0] for iso, v in found.items()}
    totals = {iso: v[1] for iso, v in found.items() if v[1]}
    ids = sorted({i for v in by_country.values() for i in v})
    print(f"{len(isos)} countries, {sum(map(len, by_country.values()))} listings, {len(ids)} films", flush=True)

    def detail(mid):
        return mid, get(f"/movie/{mid}", language="en-US", append_to_response="release_dates,external_ids")

    with ThreadPoolExecutor(8) as ex:
        details = dict(ex.map(detail, ids))

    movies, out = {}, {}
    for iso, mids in by_country.items():
        rows = []
        for mid in mids:
            m = details[mid]
            local = [r["release_date"][:10] for c in m.get("release_dates", {}).get("results", []) if c["iso_3166_1"] == iso
                     for r in c["release_dates"] if r.get("type") in THEATRICAL]
            local = [d for d in local if start.isoformat() <= d <= end.isoformat()]
            if not local:
                continue
            rows.append({"id": mid, "date": min(local)})
            movies[mid] = {
                "title": m.get("title"), "original": m.get("original_title"), "lang": m.get("original_language"),
                "year": (m.get("release_date") or "")[:4], "rating": round(m.get("vote_average") or 0, 1),
                "votes": m.get("vote_count") or 0, "runtime": m.get("runtime") or 0,
                "genres": [g["name"] for g in m.get("genres", [])][:3] or [genres.get(g) for g in m.get("genre_ids", [])][:3],
                "overview": (m.get("overview") or "").strip(), "poster": m.get("poster_path"),
                "imdb": (m.get("external_ids") or {}).get("imdb_id") or m.get("imdb_id"),
                "origin": m.get("origin_country") or [c["iso_3166_1"] for c in m.get("production_countries", [])],
            }
        if rows:
            out[iso] = sorted(rows, key=lambda r: (r["date"], -movies[r["id"]]["votes"]))

    data = {"generated": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
            "from": start.isoformat(), "to": end.isoformat(), "countries": out,
            "totals": {iso: max(totals.get(iso, 0), len(rows)) for iso, rows in out.items()},
            "movies": {str(k): v for k, v in movies.items()}}
    path = HERE / "releases.json"
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{len(out)} countries with openings, {len(movies)} films -> {path} ({path.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
