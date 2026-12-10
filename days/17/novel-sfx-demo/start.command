#!/bin/zsh
# 双击打开「小说背景音」：第一次会建好 .venv 并安装依赖
cd "$(dirname "$0")"
command -v ffmpeg >/dev/null || { echo "需要 ffmpeg：brew install ffmpeg"; read; exit 1; }
if [ ! -x .venv/bin/python ]; then
  echo "第一次运行：正在安装依赖…"
  python3 -m venv .venv && .venv/bin/pip install -q -r requirements.txt || { echo "安装失败"; read; exit 1; }
fi
exec .venv/bin/python app.py
