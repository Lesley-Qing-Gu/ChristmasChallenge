#!/usr/bin/env python3
"""
小说背景音 demo：读取 cue 表（story.json）→ 逐句 TTS → 找音效 → 混音。

用法：
  python make_drama.py story.json                 # 默认 edge-tts 旁白
  python make_drama.py story.json --tts say       # 用 macOS 自带 say（离线）
  python make_drama.py story.json --no-freesound  # 只用 sfx/ 文件夹里的本地音效

Freesound API key 放在环境变量 FREESOUND_KEY，或同目录 .env 文件里：
  FREESOUND_KEY=xxxx
"""
import random, argparse, asyncio, hashlib, json, os, re, shutil, subprocess, sys
from pathlib import Path

import requests
from pydub import AudioSegment

HERE = Path(__file__).resolve().parent
CACHE = HERE / "cache"
LOCAL_SFX = HERE / "sfx"
AUDIO_EXT = (".wav", ".mp3", ".aif", ".aiff", ".flac", ".m4a", ".ogg")


# ---------- 工具 ----------
def slug(s):
    s = re.sub(r"[^a-zA-Z0-9]+", "_", s.lower()).strip("_")
    return s[:60] or hashlib.md5(s.encode()).hexdigest()[:8]


def load_key():
    if os.environ.get("FREESOUND_KEY"):
        return os.environ["FREESOUND_KEY"]
    env = HERE / ".env"
    if env.exists():
        for line in env.read_text().splitlines():
            if line.startswith("FREESOUND_KEY="):
                return line.split("=", 1)[1].strip()
    return None


# ---------- 旁白 TTS ----------
def tts_edge(text, voice, rate, out):
    import edge_tts
    async def run():
        await edge_tts.Communicate(text, voice, rate=rate).save(str(out))
    asyncio.run(run())


def tts_say(text, voice, rate, out):
    aiff = out.with_suffix(".aiff")
    m = re.match(r"([+-]?\d+)%", rate or "")
    wpm = str(round(175 * (1 + int(m.group(1)) / 100))) if m else "175"   # say 默认约每分钟 175 词
    subprocess.run(["say", "-v", voice, "-r", wpm, "-o", str(aiff), text], check=True)
    AudioSegment.from_file(aiff).export(out, format="mp3")
    aiff.unlink()


def narrate(text, cfg, engine):
    voice = cfg.get("say_voice", "Tingting") if engine == "say" else cfg.get("voice", "zh-CN-YunjianNeural")
    rate = cfg.get("rate", "+0%")
    key = hashlib.md5(f"{engine}|{voice}|{rate}|{text}".encode()).hexdigest()[:16]
    out = CACHE / "tts" / f"{key}.mp3"
    if not out.exists():
        out.parent.mkdir(parents=True, exist_ok=True)
        try:
            (tts_say if engine == "say" else tts_edge)(text, voice, rate, out)
        except Exception as e:
            out.unlink(missing_ok=True)
            sys.exit(f"旁白生成失败（{engine}）：{e}\n可以改用离线的 macOS 语音：--tts say")
    return AudioSegment.from_file(out)


# ---------- 音效 ----------
CREDITS = {}
MISSING = []


def find_local(query, file=None):
    if file:
        p = (HERE / file) if not Path(file).is_absolute() else Path(file)
        if p.exists():
            return p
        sys.exit(f"找不到指定的音效文件：{file}")
    for ext in AUDIO_EXT:
        p = LOCAL_SFX / f"{slug(query)}{ext}"
        if p.exists():
            return p
    return None


def freesound(query, key, ambience=False):
    out = CACHE / "freesound" / f"{'amb_' if ambience else ''}{slug(query)}.mp3"
    meta = out.with_suffix(".json")
    if out.exists():
        if meta.exists():
            CREDITS[query] = json.loads(meta.read_text())
        return out
    dur = "[20 TO 600]" if ambience else "[0.3 TO 12]"
    # a long, specific query often finds nothing: drop words from the end until something turns up
    words = query.split()
    results = []
    for n in range(len(words), 1, -1):
        r = requests.get(
            "https://freesound.org/apiv2/search/text/",
            params={"query": " ".join(words[:n]), "filter": f"duration:{dur}", "sort": "score",
                    "fields": "id,name,username,license,previews,duration,tags", "page_size": 8,
                    "token": key},
            timeout=30,
        )
        r.raise_for_status()
        results = r.json().get("results", [])
        if results:
            if n < len(words):
                print(f"  · 「{query}」没有结果，改用「{' '.join(words[:n])}」")
            break
    if not results:
        return None
    # Freesound's first hit can be off ("bike helmet hit with pipe, window rattle"): among the top results,
    # prefer the one whose name and tags contain the most query words (ties keep Freesound's order)
    want = [w[:5] for w in query.lower().split() if len(w) > 2]
    def score(h):
        name = re.findall(r"[a-z]+", h["name"].lower())
        tags = re.findall(r"[a-z]+", " ".join(h.get("tags", [])).lower())
        # a word in the name counts double: names describe the sound, tags are often generic
        return sum(2 * any(b.startswith(w) for b in name) + any(b.startswith(w) for b in tags) for w in want)
    hit = max(results, key=score)
    out.parent.mkdir(parents=True, exist_ok=True)
    audio = requests.get(hit["previews"]["preview-hq-mp3"], timeout=60)
    audio.raise_for_status()
    out.write_bytes(audio.content)
    info = {k: hit[k] for k in ("id", "name", "username", "license")}
    info["url"] = f"https://freesound.org/s/{hit['id']}/"
    meta.write_text(json.dumps(info, ensure_ascii=False, indent=2))
    CREDITS[query] = info
    return out


def get_sound(spec, key, use_freesound, ambience=False):
    query = spec.get("query", "")
    path = find_local(query, spec.get("file"))
    if path is None and use_freesound and key:
        try:
            path = freesound(query, key, ambience)
        except Exception as e:
            print(f"  ! Freesound 出错（{query}）：{e}")
    if path is None:
        print(f"  ! 没找到音效：{query}（可以把文件放到 sfx/{slug(query)}.wav）")
        MISSING.append({"query": query, "file": f"sfx/{slug(query)}.wav"})
        return None
    snd = AudioSegment.from_file(path).set_channels(2).set_frame_rate(44100)
    return snd


def shape(snd, spec, default_db):
    if spec.get("trim_ms"):
        snd = snd[spec["trim_ms"]:]
    if spec.get("max_len"):
        snd = snd[: int(spec["max_len"] * 1000)]
    fade = min(spec.get("fade_ms", 150), len(snd) // 3)
    if fade > 0:
        snd = snd.fade_in(min(30, fade)).fade_out(fade)
    # 把音效的平均响度调到 volume_db，保证不同来源的素材音量接近；
    # 但脚步、关门这类短促的声音峰值很高，增益不能让峰值超过 -1 dBFS，否则会削波爆音
    if snd.dBFS == float("-inf"):
        return snd
    gain = spec.get("volume_db", default_db) - snd.dBFS
    gain = min(gain, -1.0 - snd.max_dBFS)
    return snd.apply_gain(gain)


def loop_to(snd, length):
    if len(snd) == 0:
        return AudioSegment.silent(length)
    out = snd
    while len(out) < length:
        out = out.append(snd, crossfade=min(1500, len(snd) // 4))
    return out[:length]


# ---------- 主流程 ----------
def build(story, engine, use_freesound, outdir):
    CREDITS.clear()
    MISSING.clear()
    key = load_key()
    if use_freesound and not key:
        print("提示：没有 FREESOUND_KEY，只会使用 sfx/ 里的本地音效。")

    cfg = story.get("settings", {})
    gap = cfg.get("line_gap_ms", 350)
    scene_gap = cfg.get("scene_gap_ms", 1500)
    lead = cfg.get("lead_in_ms", 1500)

    narr_clips, sfx_clips, amb_spans, labels, accent_spans = [], [], [], [], []
    t = lead
    for si, scene in enumerate(story["scenes"]):
        print(f"场景 {si + 1}")
        scene_start = t
        for li, line in enumerate(scene["lines"]):
            voice = narrate(line["text"], {**cfg, **line}, engine)
            n_start = t
            t_after = t + len(voice)
            narr_clips.append((n_start, voice))
            labels.append((n_start, t_after, line["text"][:30]))
            extra = 0
            for spec in line.get("sfx", []):
                snd = get_sound(spec, key, use_freesound)
                if snd is None:
                    continue
                snd = shape(snd, spec, cfg.get("sfx_db", -10))
                at = spec.get("at", "after")
                off = spec.get("offset_ms", 0)
                if at == "start":
                    pos = n_start + off
                elif at == "end":
                    pos = t_after - 200 + off
                elif at == "word" and spec.get("word") in line["text"]:
                    # 按字符比例估算这个词在句子里的时间点
                    frac = line["text"].index(spec["word"]) / max(1, len(line["text"]))
                    pos = n_start + int(frac * len(voice)) + off
                else:  # after：在句后留出空白播放音效
                    pos = t_after + 150 + off
                    extra = max(extra, 150 + off + min(len(snd), spec.get("hold_ms", len(snd))))
                pos = max(0, pos)
                sfx_clips.append((pos, snd))
                labels.append((pos, pos + len(snd), "SFX: " + spec.get("query", spec.get("file", ""))))
                print(f"  + {spec.get('query', spec.get('file'))} @ {pos / 1000:.1f}s")
            t = t_after + extra + line.get("pause_ms", gap)
        amb = scene.get("ambience")
        if amb:
            amb_spans.append((scene_start - 800, t + 600, amb))
        if scene.get("accent"):
            accent_spans.append((si, scene_start, t, scene["accent"]))
        t += scene_gap
    total = t + 1000

    # 拼三条轨
    def track(clips):
        tr = AudioSegment.silent(total, frame_rate=44100).set_channels(2)
        for pos, c in clips:
            tr = tr.overlay(c.set_channels(2).set_frame_rate(44100), position=pos)
        return tr

    # accents: an occasional setting sound (distant thunder, a dog far off) every few seconds,
    # never starting on top of a sentence sound effect
    busy = [(p, p + len(c)) for p, c in sfx_clips]
    for si, a, b, spec in accent_spans:
        snd = get_sound(spec, key, use_freesound)
        if snd is None:
            continue
        snd = shape(snd, {"max_len": 6, "fade_ms": 800, **spec}, -16)
        lo, hi = spec.get("every_s", [14, 22])
        rng = random.Random(f"{si}|{spec.get('query')}")
        pos = a + int(rng.uniform(2, 5) * 1000)
        while pos + 1000 < b:
            if not any(s0 - 1500 < pos < s1 + 500 for s0, s1 in busy):   # don't start while another sound plays; a long tail may overlap
                sfx_clips.append((pos, snd))
                busy.append((pos, pos + len(snd)))
                labels.append((pos, pos + len(snd), "ACCENT: " + spec.get("query", "")))
                print(f"  ~ {spec.get('query')} @ {pos / 1000:.1f}s")
                pos += int(rng.uniform(lo, hi) * 1000)
            else:
                pos += 2000          # something else is playing; try a little later
    narration = track(narr_clips)
    sfx = track(sfx_clips)
    # the same ambience in back-to-back scenes plays as one continuous bed, not fade out / fade in
    merged = []
    for a, b, spec in amb_spans:
        if merged and merged[-1][2].get("query") == spec.get("query") and a - merged[-1][1] < scene_gap + 2000:
            merged[-1] = (merged[-1][0], b, merged[-1][2])
        else:
            merged.append((a, b, spec))
    amb_spans = merged
    amb_clips = []
    for a, b, spec in amb_spans:
        a = max(0, a)
        snd = get_sound(spec, key, use_freesound, ambience=True)
        if snd is None:
            continue
        snd = shape(loop_to(snd, b - a), {**spec, "fade_ms": 0}, cfg.get("ambience_db", -22))
        amb_clips.append((a, snd.fade_in(1500).fade_out(1500)))
        labels.append((a, b, "AMB: " + spec.get("query", "")))
    ambience = track(amb_clips)

    stems = outdir / "stems"
    stems.mkdir(parents=True, exist_ok=True)
    for name, tr in (("narration", narration), ("sfx", sfx), ("ambience", ambience)):
        tr.export(stems / f"{name}.wav", format="wav")

    # 最终混音：旁白出现时自动压低环境声（sidechain ducking），再统一响度
    title = slug(story.get("title", "demo")) or "demo"
    mix = outdir / f"{title}_mix.mp3"
    # bg_db turns sound effects and ambience down together, relative to the voice (more negative = quieter background)
    bg = float(cfg.get("bg_db", -8))
    fc = (
        "[2:a]asplit=2[narr][key];"
        f"[0:a]volume={bg}dB[amb];[1:a]volume={bg}dB[fx];"
        "[amb][key]sidechaincompress=threshold=0.02:ratio=6:attack=80:release=600[ambd];"
        "[ambd][fx][narr]amix=inputs=3:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[out]"
    )
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error",
         "-i", stems / "ambience.wav", "-i", stems / "sfx.wav", "-i", stems / "narration.wav",
         "-filter_complex", fc, "-map", "[out]", "-ar", "44100", "-b:a", "192k", mix],
        check=True,
    )

    # Audacity 标签文件：导入后能在时间轴上看到每句话和每个音效
    with open(outdir / "labels.txt", "w") as f:
        for a, b, text in sorted(labels):
            f.write(f"{a / 1000:.3f}\t{b / 1000:.3f}\t{text}\n")
    if CREDITS:
        with open(outdir / "credits.txt", "w") as f:
            for q, c in CREDITS.items():
                f.write(f"{q}: \"{c['name']}\" by {c['username']} — {c['license']} — {c['url']}\n")
    print(f"\n完成：{mix}（{total / 1000:.0f} 秒）\n分轨：{stems}\n标签：{outdir / 'labels.txt'}")
    return {"mix": mix, "stems": stems, "seconds": round(total / 1000), "missing": list(MISSING), "credits": dict(CREDITS)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("story", help="cue 表 JSON")
    ap.add_argument("--tts", choices=["edge", "say"], default="edge")
    ap.add_argument("--no-freesound", action="store_true")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    if not shutil.which("ffmpeg"):
        sys.exit("需要 ffmpeg：brew install ffmpeg")
    story = json.loads(Path(args.story).read_text(encoding="utf-8"))
    out = Path(args.out) if args.out else HERE / "out" / Path(args.story).stem
    build(story, args.tts, not args.no_freesound, out)


if __name__ == "__main__":
    main()
