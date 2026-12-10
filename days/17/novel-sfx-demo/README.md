# Novel Foley

Paste a passage from a novel. It's read aloud by a free neural voice, with sound effects and ambience placed where the text says they are, then mixed into one mp3. Runs on your Mac; no AI model decides anything.

[中文说明](README.zh.md)

## First run

Double-click `start.command`. The first time, it creates a `.venv`, installs what it needs and opens http://localhost:8780.

You also need ffmpeg (`brew install ffmpeg`).

Sound effects come from Freesound (free):
1. Sign up at freesound.org and get an API key at https://freesound.org/apiv2/apply
2. Paste it into the “Freesound” button at the top right of the page. It is saved in a local `.env` file.

Or by hand:

```bash
cd novel-sfx-demo
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python app.py        # opens http://localhost:8780
```

## Using the page

1. **Text.** Paste a passage; a blank line starts a new scene. “Split and suggest sounds” splits it into sentences and suggests sound effects and an ambience from keywords (rain, footsteps, knocking, a door opening, a kettle, pouring…). English and Chinese text both work.
2. **Density.** Light keeps only the key actions. Medium (the default) lays an ambience under each scene, adds an occasional distant sound, and uses each sound once per scene. Full gives every keyword a sound.
3. **Sounds.** Check each line: change the English search words, the position (start / end / after the line / on a word) and the volume, or add and remove sounds.
4. **Voice.** Pick a narrator and speed, then press Generate. The result plays in the page; download the mp3, the separate tracks, and Audacity labels.
5. Without a Freesound key, the page lists which sounds are missing and which file names to drop into `sfx/`.
6. You can also paste a cue sheet in the JSON format below (for example one Claude wrote for you).

The interface switches between English and Chinese with the button at the top.

## Command line

```bash
python make_drama.py story.json             # Microsoft neural voices (needs internet)
python make_drama.py story.json --tts say   # built-in macOS voices (offline, more robotic)
```

Output goes to `out/<title>/`:

- `*_mix.mp3`: the finished mix
- `stems/`: narration, sfx and ambience tracks, for finishing in an editor
- `labels.txt`: in Audacity, File → Import → Labels shows where every line and sound sits
- `credits.txt`: the Freesound recordings used, and their authors and licences

## Adjusting

- Wrong sound: put your own file in `sfx/` under the name the page suggests (e.g. `sfx/old_wooden_door_creak_open.wav`), or set `"file": "sfx/xxx.wav"` on the cue.
- Another Freesound result: delete the matching file in `cache/freesound/` and change the `query` words.
- Too loud or too quiet: change `volume_db` (more negative is quieter), or the Background level slider.

## Cue sheet fields

| Field | Meaning |
|---|---|
| `ambience` | Sound under the whole scene: looped, faded in and out, ducked under the voice |
| `accent` | An occasional distant sound, e.g. `{"query": "thunder rumble distant", "every_s": [14, 22]}` |
| `sfx[].query` | English search words |
| `sfx[].at` | `start` / `end` of the line, `after` it with a pause, or `word` to land on a word (with `"word": "poured"`) |
| `max_len` | Longest the sound may run, in seconds |
| `hold_ms` | With `after`, how long to wait before the next line |
| `pause_ms` | Pause after this line |
| `rate` | Speed, e.g. `"-10%"` |

`story.json` is a Chinese example; the page's “Load an example” gives an English one.

The Usher passage on the demo page is a short retelling of a scene from Edgar Allan Poe's *The Fall of the House of Usher* (1839).
