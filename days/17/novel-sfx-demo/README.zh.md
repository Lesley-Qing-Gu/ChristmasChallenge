# 小说背景音（Novel Foley）

[English](README.md)

流程：把小说段落发给 Claude，让它写成 cue 表 `story.json`，然后在本地运行脚本，生成旁白、音效、环境声，最后自动混音。

## 第一次安装

```bash
brew install ffmpeg
cd novel-sfx-demo
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Freesound 音效（免费）：
1. 注册 freesound.org，到 https://freesound.org/apiv2/apply 申请 API key
2. 在本文件夹新建 `.env`，内容写一行：`FREESOUND_KEY=你的key`

## 网页界面（推荐）

双击 `start.command`（第一次会自动建好 `.venv` 并安装依赖），或者：

```bash
python app.py        # 打开 http://localhost:8780
```

1. 贴一段小说（空一行 = 新场景），点"拆句并自动配音效"：按句号拆句，按关键词（雨、脚步、敲门、开门、水壶、倒水……）自动建议音效和环境声，不用 AI
2. 逐句调整：改英文搜索词、位置（句首 / 句尾 / 句后 / 对齐到某个词）、音量，加或删音效
3. 选旁白声音和语速，点"生成音频"，结果直接在网页里播放，可以下载成品、分轨和 Audacity 标签
4. 右上角可以填 Freesound key（存进本地 `.env`）；没有 key 时会列出缺了哪些音效、应该放成什么文件名
5. 也可以直接贴按下面格式写好的 cue 表 JSON

## 运行（命令行）

```bash
python make_drama.py story.json             # 微软免费神经语音（需联网）
python make_drama.py story.json --tts say   # macOS 自带语音（离线，较机械）
```

输出在 `out/<文件名>/`：

- `*_mix.mp3`：成品
- `stems/`：narration / sfx / ambience 三条分轨，可以拖进剪辑软件精修
- `labels.txt`：Audacity 里 文件 → 导入 → 标签，能看到每句话和每个音效的位置
- `credits.txt`：用到的 Freesound 素材和作者

## 调整

- 音效不对：把自己的音效文件放进 `sfx/`，文件名用报错里提示的名字（如 `sfx/old_wooden_door_creak_open.wav`）；或者在 cue 里写 `"file": "sfx/xxx.wav"`
- 换一个 Freesound 结果：删掉 `cache/freesound/` 里对应的文件，再改一下 `query` 的关键词
- 太吵或太轻：改 `volume_db`（越负越小）

## cue 表字段

| 字段 | 说明 |
|---|---|
| `ambience` | 整个场景的环境声，自动循环、淡入淡出，旁白出现时自动压低 |
| `sfx[].query` | 英文搜索词 |
| `sfx[].at` | `start` 句首 / `end` 句尾 / `after` 句后留空白播放 / `word` 对齐到某个词（配合 `"word": "倒了"`） |
| `max_len` | 音效最长几秒 |
| `hold_ms` | `after` 模式下停顿多久再接下一句 |
| `pause_ms` | 这句之后的停顿 |
| `rate` | 语速，如 `"-10%"` |
