#!/usr/bin/env python3
"""Build days/19/library.json for Six Degrees of Cinema from TMDB.

The token is read from $TMDB_TOKEN or ~/.tmdb_token and never written anywhere.
Seed: the hand-picked films in seed.txt (Title|Year per line). Every director of a seed
film gets their whole feature filmography pulled in. Each film keeps its director(s),
the first CAST_N billed actors, screenplay writers and director(s) of photography.

    python3 days/19/tools/build_library.py
"""
import json, os, re, sys, time, urllib.parse, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "library.json"
CAST_N = 10
MIN_RUNTIME = 40
TOKEN = os.environ.get("TMDB_TOKEN") or Path("~/.tmdb_token").expanduser().read_text().strip()
H = {"Authorization": "Bearer " + TOKEN, "accept": "application/json"}

def get(path, **q):
    url = "https://api.themoviedb.org/3" + path + ("?" + urllib.parse.urlencode(q) if q else "")
    for attempt in range(5):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=30))
        except urllib.error.HTTPError as e:
            if e.code == 429: time.sleep(2 + attempt * 2); continue
            raise
        except Exception:
            time.sleep(1 + attempt)
    raise RuntimeError("TMDB request failed: " + path)

def year(d): return int(d[:4]) if d and d[:4].isdigit() else None

# 1. seed films -> TMDB ids -> their directors
seed_ids, directors = [], {}
for line in (HERE / "seed.txt").read_text().splitlines():
    if not line.strip(): continue
    t, y = line.rsplit("|", 1); y = int(y)
    r = get("/search/movie", query=t, year=y)["results"] or get("/search/movie", query=t)["results"]
    r = [m for m in r if year(m.get("release_date")) and abs(year(m["release_date"]) - y) <= 1] or r
    if not r: print("  ! not found:", t, y); continue
    seed_ids.append(r[0]["id"])
    for c in get(f"/movie/{r[0]['id']}/credits")["crew"]:
        if c["job"] == "Director": directors[c["id"]] = c["name"]
print(f"{len(seed_ids)} seed films, {len(directors)} directors")

# 2. every feature each director directed
ids = set(seed_ids)
for pid, name in directors.items():
    for c in get(f"/person/{pid}/movie_credits")["crew"]:
        if c["job"] == "Director" and c.get("release_date"): ids.add(c["id"])
print(f"{len(ids)} candidate films")

# 3. details + credits for each film
films, people = [], {}
for n, mid in enumerate(sorted(ids)):
    m = get(f"/movie/{mid}", append_to_response="credits")
    y = year(m.get("release_date"))
    if not y or (m.get("runtime") or 0) < MIN_RUNTIME and mid not in seed_ids: continue
    if m.get("status") != "Released" and mid not in seed_ids: continue
    cr = {}
    def add(p, role):
        people.setdefault(p["id"], p["name"])
        cr.setdefault(p["id"], [])
        if role not in cr[p["id"]]: cr[p["id"]].append(role)
    for c in m["credits"]["crew"]:
        if c["job"] == "Director": add(c, "director")
    for c in sorted(m["credits"]["cast"], key=lambda c: c.get("order", 99))[:CAST_N]: add(c, "actor")
    for c in m["credits"]["crew"]:
        if c["job"] in ("Screenplay", "Writer"): add(c, "writer")
        elif c["job"] == "Director of Photography": add(c, "cinematographer")
    if len(cr) < 2: continue
    # anthology films (one segment per director) would link several directors in a single step
    if sum("director" in r for r in cr.values()) > 2: continue
    # documentaries list directors "as themselves" in each other's films: a shortcut, not a collaboration
    if any(g["id"] == 99 for g in m.get("genres", [])) and mid not in seed_ids: continue
    films.append({"id": mid, "t": m["title"], "o": m.get("original_title") if m.get("original_title") != m["title"] else None, "y": y, "cr": cr})
    if n % 50 == 0: print(f"  {n}/{len(ids)}")

# 4. unique display names: two different people with one name get the TMDB id's year-free suffix
byname = {}
for pid, nm in people.items(): byname.setdefault(nm, []).append(pid)
label = {}
for nm, pids in byname.items():
    for k, pid in enumerate(sorted(pids)): label[pid] = nm if k == 0 else f"{nm} ({k + 1})"
# films with the same title get the year added
tcount = {}
for f in films: tcount[f["t"]] = tcount.get(f["t"], 0) + 1
films.sort(key=lambda f: (f["y"], f["t"]))
out = {"source": "TMDB", "built": time.strftime("%Y-%m-%d"), "cast_per_film": CAST_N,
       "films": [[f["t"] if tcount[f["t"]] == 1 else f"{f['t']} ({f['y']})", f["y"], f["o"],
                  [[label[pid], "&".join(r)] for pid, r in f["cr"].items()]] for f in films]}
OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")))
print(f"wrote {OUT.name}: {len(films)} films, {len({p for f in films for p in f['cr']})} people, {OUT.stat().st_size // 1024} KB")
