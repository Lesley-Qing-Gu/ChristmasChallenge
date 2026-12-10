#!/usr/bin/env python3
"""
小说背景音 · 本地网页界面：python app.py，然后打开 http://localhost:8780
贴一段小说 → 自动拆句、按关键词建议音效 → 调整 → 生成，结果直接在网页里播放。
"""
import contextlib, io, json, re, sys, threading, time, traceback, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, unquote

import make_drama

HERE = Path(__file__).resolve().parent
PORT = 8780
JOB = {"state": "idle", "log": "", "result": None}
LOCK = threading.Lock()


class Tee(io.StringIO):
    """Collect what build() prints, so the page can show progress"""
    def write(self, s):
        JOB["log"] += s
        return len(s)


def run(story, engine, use_freesound):
    JOB.update(state="running", log="", result=None, started=time.time())
    name = re.sub(r"[^\w-]+", "_", story.get("title") or "story").strip("_")[:40] or "story"
    out = HERE / "out" / f"{name}_{time.strftime('%H%M%S')}"
    try:
        with contextlib.redirect_stdout(Tee()):
            res = make_drama.build(story, engine, use_freesound, out)
        rel = lambda p: "/" + str(Path(p).relative_to(HERE)).replace("\\", "/")
        JOB["result"] = {"mix": rel(res["mix"]), "seconds": res["seconds"], "missing": res["missing"],
                         "credits": res["credits"], "stems": [rel(res["stems"] / f"{k}.wav") for k in ("narration", "sfx", "ambience")],
                         "labels": rel(out / "labels.txt")}
        JOB["state"] = "done"
    except SystemExit as e:          # make_drama exits with a readable message on TTS errors
        JOB["log"] += f"\n{e}\n"
        JOB["state"] = "error"
    except Exception:
        JOB["log"] += "\n" + traceback.format_exc()
        JOB["state"] = "error"


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send(self, code, body, ctype="application/json; charset=utf-8"):
        if isinstance(body, (dict, list)):
            body = json.dumps(body, ensure_ascii=False).encode()
        elif isinstance(body, str):
            body = body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = unquote(urlparse(self.path).path)
        if path == "/":
            return self.send(200, (HERE / "ui.html").read_bytes(), "text/html; charset=utf-8")
        if path == "/api/status":
            sfx = sorted(p.name for p in make_drama.LOCAL_SFX.glob("*") if p.suffix.lower() in make_drama.AUDIO_EXT)
            example = json.loads((HERE / "story.json").read_text(encoding="utf-8")) if (HERE / "story.json").exists() else None
            return self.send(200, {"freesound": bool(make_drama.load_key()), "sfx": sfx, "example": example})
        if path == "/api/job":
            return self.send(200, {k: JOB.get(k) for k in ("state", "log", "result")})
        if path.startswith("/out/") or path.startswith("/sfx/"):
            f = (HERE / path.lstrip("/")).resolve()
            if HERE in f.parents and f.is_file():
                types = {".mp3": "audio/mpeg", ".wav": "audio/wav", ".txt": "text/plain; charset=utf-8"}
                return self.send(200, f.read_bytes(), types.get(f.suffix, "application/octet-stream"))
        self.send(404, {"error": "not found"})

    def do_POST(self):
        path = urlparse(self.path).path
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        if path == "/api/key":
            key = re.sub(r"\s+", "", body.get("key", ""))
            env = HERE / ".env"
            lines = [l for l in (env.read_text().splitlines() if env.exists() else []) if not l.startswith("FREESOUND_KEY=")]
            if key:
                lines.append(f"FREESOUND_KEY={key}")
            env.write_text("\n".join(lines) + ("\n" if lines else ""))
            return self.send(200, {"freesound": bool(make_drama.load_key())})
        if path == "/api/generate":
            with LOCK:
                if JOB["state"] == "running":
                    return self.send(409, {"error": "上一个还在生成中"})
                JOB["state"] = "running"
            story = body["story"]
            threading.Thread(target=run, args=(story, body.get("engine", "edge"), body.get("freesound", True)), daemon=True).start()
            return self.send(200, {"ok": True})
        self.send(404, {"error": "not found"})


if __name__ == "__main__":
    url = f"http://localhost:{PORT}"
    print(f"小说背景音已启动：{url}（Ctrl+C 退出）", flush=True)
    if "--no-browser" not in sys.argv:
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
    except KeyboardInterrupt:
        pass
