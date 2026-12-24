# 🎄 Shipmas

**A 24-day Christmas countdown design challenge.** One tiny product shipped every 2 days, from Nov 8 to Dec 24, all built end to end and shipped in public.

👉 **Live:** https://lesley-qing-gu.github.io/ChristmasChallenge/
🔗 **By:** [Lesley Qing Gu](https://www.linkedin.com/in/qing-gu-072167322)

![Shipmas calendar](docs/screenshots/home.png)

## The idea

I've always loved advent calendars, with a tiny surprise behind every door. Shipmas is one where every door is a real, working product. Each box unlocks on its date, and each one goes from idea to design, build and launch.

- **24** tiny products
- **1** every **2** days
- **Nov 8 → Dec 24** (47 days)

## What's behind the doors

| Day | Date | Project | Status |
| --- | --- | --- | --- |
| 01 | Nov 8 | [The Shipmas Plan](#day-01--the-shipmas-plan) | ✅ Shipped |
| 02 | Nov 10 | [Neck-Skiing Adventure](#day-02--neck-skiing-adventure) | ✅ Shipped |
| 03 | Nov 12 | [Cloud Climbing Gym](#day-03--cloud-climbing-gym) | ✅ Shipped |
| 04 | Nov 14 | [Lätt svenska 2026 in Review](#day-04--lätt-svenska-2026-in-review) | ✅ Shipped |
| 05 | Nov 16 | [MöleMe](#day-05--möleme) | ✅ Shipped |
| 06 | Nov 18 | [Read & Learn](#day-06--read--learn) | ✅ Shipped |
| 07 | Nov 20 | [Collie on the Wall](#day-07--collie-on-the-wall) | ✅ Shipped |
| 08 | Nov 22 | [Stockholm T Pendant](#day-08--stockholm-t-pendant) | ✅ Shipped |
| 09 | Nov 24 | [SmallTalk](#day-09--smalltalk) | ✅ Shipped |
| 10 | Nov 26 | [Podcast Desk](#day-10--podcast-desk) | ✅ Shipped |
| 11 | Nov 28 | [Cinema Cover Studio](#day-11--cinema-cover-studio) | ✅ Shipped |
| 12 | Nov 30 | [CineGlobe](#day-12--cineglobe) | ✅ Shipped |
| 13 | Dec 2 | [Cahiers Q&A](#day-13--cahiers-qa) | ✅ Shipped |
| 14 | Dec 4 | [Guobao Garden Packs](#day-14--guobao-garden-packs) | ✅ Shipped |
| 15 | Dec 6 | [2026 Rant Wrapped](#day-15--2026-rant-wrapped) | ✅ Shipped |
| 16 | Dec 8 | [Cinemateket Screening Archive](#day-16--cinemateket-screening-archive) | ✅ Shipped |
| 17 | Dec 10 | [Novel Foley](#day-17--novel-foley) | ✅ Shipped |
| 18 | Dec 12 | [Movie Night](#day-18--movie-night) | ✅ Shipped |
| 19 | Dec 14 | [Six Degrees of Cinema](#day-19--six-degrees-of-cinema) | ✅ Shipped |
| 20 | Dec 16 | [Subtitle Player](#day-20--subtitle-player) | ✅ Shipped |
| 21 | Dec 18 | [Letterboxd Ticket Machine](#day-21--letterboxd-ticket-machine) | ✅ Shipped |
| 22 | Dec 20 | [Tiny Table](#day-22--tiny-table) | ✅ Shipped |
| 23 | Dec 22 | [Play with Calico](#day-23--play-with-calico) | ✅ Shipped |
| 24 | Dec 24 | [Pick Your Favourite](#day-24--pick-your-favourite) | ✅ Shipped |

---

## Day 01 · The Shipmas Plan

**Shipped Nov 8** · [Live page](https://lesley-qing-gu.github.io/ChristmasChallenge/days/01/) · Source: [`days/01/`](days/01)

The calendar itself, and the plan behind it.

- **Design:** a red advent calendar with 24 boxes, each with its own flat Christmas illustration (inline SVG, no image files).
- **Interaction:** hover a box and it turns like a book page. Locked days only lift a corner. On touch screens the first tap turns the page and the second opens it.
- **Motion:** floating pearls that follow the mouse, slow falling snow, and pearls that pop when clicked. Respects `prefers-reduced-motion`.
- **System:** boxes unlock on their date automatically, so each release is one line of config and a push.
- **Stack:** plain HTML, CSS and JavaScript, with no framework and no build step. CSS 3D transforms for the page turn, inline SVG for all 24 illustrations, CSS keyframes plus a small mousemove parallax for the pearls, and Google Fonts (Unbounded, Inter). The box list lives in one JS file so the page also works when opened from disk, and boxes unlock by date in the browser. Hosted on GitHub Pages, set up with the GitHub CLI.

![Day 01](docs/screenshots/day-01.png)

## Day 02 · Neck-Skiing Adventure

**Shipped Nov 10** · [Play it](https://lesley-qing-gu.github.io/ChristmasChallenge/days/02/) · Source: [`days/02/`](days/02)

A pixel-art ski game you steer with your head, made to get desk workers moving their necks.

- **What it does:** tilt your head left or right to steer down a snowy slope, look up to jump fences, and collect gifts for bonus points. Every run counts your neck stretches, and the best scores go on a public leaderboard.
- **How it's built:** MediaPipe Face Landmarker runs in the browser and reads head roll and pitch from your webcam after a short calibration. The camera feed never leaves your device. The game draws on a 200×140 canvas scaled up pixel-perfect, with hand-made sprites, particle effects and a procedural snowy-mountain background. The leaderboard uses Firebase anonymous auth and Firestore: players just type a name, no account or email needed, and security rules check that every score is plausible.
- **What I learned:** head control needs per-player calibration and generous thresholds to feel fair, and a leaderboard can be privacy-light if the server rules do the validation.
- **Stack:** plain HTML, CSS and JavaScript. MediaPipe Face Landmarker (tasks-vision 0.10.14, WebAssembly, runs in the browser) for head tracking. Canvas 2D at 200×140 with pixel-perfect scaling, sprites drawn from character maps, and a procedural mountain background. Firebase 10.12.2 (anonymous Auth + Firestore with security rules) for the leaderboard. Press Start 2P and Pixelify Sans fonts. Hosted on GitHub Pages.

![Day 02](docs/screenshots/day-02.png)

## Day 03 · Cloud Climbing Gym

**Shipped Nov 12** · [Take a lap](https://lesley-qing-gu.github.io/ChristmasChallenge/days/03/) · Source: [`days/03/`](days/03)

Gyms close over Christmas, so here is a cloud climbing gym to walk around instead. A first-person 3D tour dressed up for the holidays, with the layout based on BLX. An unofficial fan project, not affiliated with BLX.

- **What it does:** walk around with WASD or a touch joystick and drag to look. Jump between 12 photo stops from the entrance to the roof terrace, follow the minimap, dress up your climber and see yourself, and bump into anyone else who is in the gym at the same time.
- **How it's built:** I gave Fable 5.2 a few photos and the floor map in one prompt, and it generated the whole 3D scene. Then I reworked the interface, fixed camera collisions and odd furniture, and added multiplayer. Everything is modelled in code, with posters and signs drawn on canvas textures, so the only assets are 12 photos. Collision uses wall segments plus floor zones, so stairs and the upper floor work. Multiplayer uses Firebase anonymous auth and Realtime Database: each visitor writes one small record (position, facing, outfit, name) that is removed automatically on disconnect, and the security rules only allow writes to your own record with values in range.
- **What I learned:** one prompt with a few photos and a floor map can produce a surprisingly complete 3D scene, but the details (camera collisions, odd furniture, stop framing) still need a human eye. A third-person camera needs its own wall collision, or it ends up outside the room.
- **Stack:** Three.js 0.160 (WebGL, loaded with an import map) with bloom, ACES tone mapping and soft shadows. Everything is modelled in code, with posters and signs drawn on canvas textures. Firebase (anonymous Auth + Realtime Database with security rules) for live multiplayer. Plain HTML, CSS and JavaScript on GitHub Pages, no build step.

![Day 03](docs/screenshots/day-03.png)

## Day 04 · Lätt svenska 2026 in Review

**Shipped Nov 14** · [Explore the year](https://lesley-qing-gu.github.io/ChristmasChallenge/days/04/) · Source: [`days/04/`](days/04)

I've listened to Radio Sweden på lätt svenska for a year while learning Swedish, and it felt like they talked about students all the time. So I analysed every 2026 episode to find out what they actually talked about most. An unofficial fan project, not affiliated with Sveriges Radio.

- **What it does:** a year-in-review page for 219 episodes (about 36 hours of audio): key findings, topics ranked by attention, topics by month, the top 100 words with search, frequent phrases and the most mentioned names. Plus a free Anki deck of the 1000 most frequent words (English or Chinese), each card with a real sentence from the show.
- **How it's built:** episode audio comes from the Sveriges Radio open API and was transcribed locally with Whisper large-v3-turbo on MLX. The transcripts were analysed in Python: topics are tagged sentence by sentence with keywords, and words are counted by lemma with simplemma plus manual fixes. The word list became Anki decks. The page itself is plain HTML, CSS and JavaScript, styled as a Swedish Christmas (julröd, an advent candle arch, dala horses and straw goats). The full transcripts stay offline, since they are Sveriges Radio content.
- **What I learned:** my hunch was half right. The election was by far the biggest topic, but school, children and young people came second, in 189 of 219 episodes. Whisper is good enough for word counts, but it still misspells names and needs a filter for hallucinated lines.
- **Stack:** Sveriges Radio open API, Whisper large-v3-turbo (MLX), Python with simplemma, Anki decks, and a plain HTML/CSS/JS page on GitHub Pages.

![Day 04](docs/screenshots/day-04.png)

## Day 05 · MöleMe

**Shipped Nov 16** · [Sit at the desk](https://lesley-qing-gu.github.io/ChristmasChallenge/days/05/) · Source: [`days/05/`](days/05)

Work hard, slack harder. A 3D desk by a window at blue hour, full of things to slack with, and behind the screen an English remake of my earlier Windows 98 "slacking terminal", [MoLeMe](https://github.com/Lesley-Qing-Gu/MoLeMe).

- **What it does:** play with the desk (tissues, bubble wrap, a snow globe, cinnamon buns, advent candles, drawers, a Dala horse, a julbock, readable books and a wordless flat-pack manual), then click the monitor to clock in: paid-slacking timer, wooden fish, rant bin, boss-panic report and a fake update stuck at 99%. A hidden four-letter puzzle across the desk unlocks a drawer and a certificate with your solve time.
- **How it's built:** Three.js with bloom, ACES tone mapping and soft shadows. Every object is modelled in code and every texture (sky, city, posters, book spines) is drawn on canvas, so there are no image or 3D files. Clicks use raycasting with per-object hotspots. The Win98 app was ported from React + Vite to plain JavaScript modules. Sounds are synthesised with the Web Audio API, and progress is kept in localStorage.
- **What I learned:** point clouds have a huge default pick radius in three.js, so the snow globe was quietly eating every click on the desk. And a puzzle is only fun if nothing on screen gives the answer away.
- **Stack:** Three.js 0.160 (import map, no build step), Web Audio API, plain HTML/CSS/JS on GitHub Pages.

![Day 05](docs/screenshots/day-05.png)

## Day 06 · Read & Learn

**Shipped Nov 18** · [Start reading](https://lesley-qing-gu.github.io/ChristmasChallenge/days/06/) · Source: [`days/06/`](days/06)

I learn Swedish by reading novels, but I kept looking up the same words and forgetting them. This is a reading tool that looks words up in context, explains them properly and brings them back until they stick.

- **What it does:** paste or upload a text, or take a photo of a page. Tap a word or drag across a phrase to see its base form, part of speech, inflected forms, meaning in context, a usage note and an example, and hear it pronounced. Meanings come in your own language plus up to two more of your choice (English by default). Save words to word books; saved words are underlined wherever they appear again. Review with spaced-repetition flashcards, delete the ones you know, and export to Anki. Translate the whole text sentence by sentence. Works for most languages that separate words with spaces, with the interface and explanations in your own language.
- **How it's built:** one HTML file with plain JavaScript and no server. The browser calls the Claude API or the OpenAI API directly with the visitor's own key (the key decides which), and the key is stored only in that browser. Sentence splitting handles abbreviations, and pasted text with hard line breaks is rejoined automatically. Interface languages other than English and Chinese are translated once by Claude and cached. Pronunciation uses the browser's built-in speech synthesis. Words and texts live in localStorage, with JSON backup and restore.
- **What I learned:** looking a word up is easy; remembering it is the hard part. Seeing a saved word underlined in the next chapter is a much better reminder than any review schedule.
- **Stack:** plain HTML/CSS/JS, Claude API (Haiku 5.5 by default, Sonnet for reading photos) or OpenAI API (GPT-6 Luna by default), localStorage, GitHub Pages.

![Day 06](docs/screenshots/day-06.png)

## Day 07 · Collie on the Wall

**Shipped Nov 20** · [Pick your favourite](https://lesley-qing-gu.github.io/ChristmasChallenge/days/07/) · Source: [`days/07/`](days/07)

Three videos of a border collie bouldering on a real wall. Two came from the same wall photo and the same one-line prompt ("Make a video of a border collie climbing here"). The third was made a different way. Pick the one you like best, and the page reveals how each was made.

- **What it does:** plays three vertical videos side by side (stacked on phones), lets you pick a favourite, then reveals the tool behind each one. Your pick is remembered in the browser.
- **How it's built:** one HTML file with plain CSS and JavaScript, with canvas snowfall and an SVG string of lights. The videos were re-encoded with ffmpeg to silent H.264 at 1280px tall with faststart, about 4 MB in total. Only videos on screen play, to save battery and data on phones.
- **What I learned:** a one-line prompt easily gets you a dog on a wall. Getting it to climb like a climber takes more than a prompt.
- **Stack:** Seedance, Kling, Claude, ffmpeg, plain HTML/CSS/JS on GitHub Pages.

![Day 07](docs/screenshots/day-07.png)

## Day 08 · Stockholm T Pendant

**Shipped Nov 22** · [See it and download the STL](https://lesley-qing-gu.github.io/ChristmasChallenge/days/08/) · Source: [`days/08/`](days/08)

Today's product is a physical one: a 3D-printed pendant, 39 mm tall, with a Stockholm metro T on three faces, so it shows a T from every side. Print it in green, red or blue for your line.

- **What it does:** a product film, a 3D model you can spin and zoom and preview in each line's colour, and a free STL to print your own.
- **How it's built:** the pendant was modelled as one solid and printed layer by layer. The page is one HTML file: three.js loads the STL straight into the viewer (only once it scrolls into view) and orbit controls handle drag and pinch. The film was compressed with ffmpeg from 48 MB to under 3 MB.
- **What I learned:** a T that reads from every angle is a geometry puzzle, not a decal. And a real object in your palm lands very differently from anything on a screen.
- **Stack:** 3D modelling and FDM printing, three.js 0.160 (STLLoader, OrbitControls), ffmpeg, plain HTML/CSS/JS on GitHub Pages.

A fan-made tribute, not affiliated with SL or Region Stockholm.

![Day 08](docs/screenshots/day-08.png)

## Day 09 · SmallTalk

**Shipped Nov 24** · [Start talking](https://lesley-qing-gu.github.io/ChristmasChallenge/days/09/) · Source: [`days/09/`](days/09)

I can read Swedish far better than I can speak it. SmallTalk is a pocket speaking coach: every day Moose goes somewhere new, and you practise the conversation you'd have there.

- **What it does:** each day on the calendar is a situation (a café, the doctor, a job interview, the neighbour, or anything you type). Pick a level and a conversation partner to get a natural dialogue with vocabulary, pronunciation tips and a cultural note, then keep talking or ask about it. In speaking practice you answer a question by typing or talking and get feedback on grammar and naturalness. Eight languages to learn, with translations and feedback in any of the eight; the interface is in English or Chinese. Installable as a PWA.
- **How it's built:** one HTML file with plain JavaScript and no server. The browser calls the Claude API or the OpenAI API directly with the visitor's own key (the key decides which), and every reply is structured JSON. Read aloud uses speechSynthesis and dictation uses the Web Speech API. A service worker caches the app shell. Opened as a claude.ai artifact, the same file uses Claude's built-in features instead.
- **What I learned:** the hardest part of speaking is not knowing the words but having them ready when someone is waiting. A partner who pushes back is much better practice than a polite one.
- **Stack:** plain HTML/CSS/JS, Claude API (Sonnet 5.5 by default) or OpenAI API, Web Speech API, service worker, localStorage, GitHub Pages.

![Day 09](docs/screenshots/day-09.png)

## Day 10 · Podcast Desk

**Shipped Nov 26** · [See the demo and download](https://lesley-qing-gu.github.io/ChristmasChallenge/days/10/) · Source: [`days/10/podcast-desk/`](days/10/podcast-desk)

Edit a podcast by editing its transcript. I built it to edit my own podcast and turned it into something anyone can run.

- **What it does:** upload a recording and it's transcribed, split by speaker and rough-cut automatically (ums, false starts, coughs, cross-talk, breaths, long gaps). Then delete or move words like tracked changes in Word and the audio follows; play back the edit with word highlighting; remove filler words in one go; even out pauses; change one speaker's speed; export a clean mp3 with optional loudness levelling and noise removal; optionally write show notes with Claude Code. English and Chinese interface.
- **How it's built:** a small Python web server on your own computer and a single-page editor in the browser. Whisper transcribes (MLX on Apple Silicon, faster-whisper elsewhere, CUDA when available), pyannote finds speakers and cross-talk, and numpy + ffmpeg handle silence detection, cutting with crossfades, tempo changes and loudness. Every word keeps its timestamps, so the edited text maps straight back to time ranges in the original audio.
- **What I learned:** Whisper's word timestamps often include the silence after a word, so before cutting I tighten each word to where the sound actually is. And Whisper quietly drops "um" unless the prompt shows it some.
- **Stack:** Python, numpy, ffmpeg, Whisper (mlx-whisper / faster-whisper), pyannote.audio, plain HTML/CSS/JS. No API key.

![Day 10](docs/screenshots/day-10.png)

## Day 11 · Cinema Cover Studio

**Shipped Nov 28** · [Make a cover](https://lesley-qing-gu.github.io/ChristmasChallenge/days/11/) · Source: [`days/11/`](days/11)

Put yourself on the cover of a film magazine, in the style of *Cahiers du cinéma*. A no-API rebuild of my [Cahiers du Cinéma Cover Generator](https://github.com/Lesley-Qing-Gu/Cahiers-du-Cinema-Cover-Generator), which used to send every photo to Gemini.

- **What it does:** upload a portrait, remove the background, and it becomes a high-contrast black-and-white cut-out on a bold cover colour, framed automatically, with the masthead, the spine and your name. Drag, scroll or pinch to adjust; change the text, sizes, colours (seven presets), brightness, contrast, blend mode and paper grain; download a 1650 × 2200 PNG.
- **How it's built:** one HTML file. The background is removed in the browser by MODNet portrait matting (6.6 MB, via Transformers.js), so the photo never leaves the device and no API key is needed. The whole cover is drawn on a canvas, so the download matches the preview exactly.
- **What I learned:** the AI call in the original was doing one small job, cutting out a person, and a 6.6 MB model on the device does it in about three seconds.
- **Stack:** plain HTML/CSS/JS, Canvas 2D, Transformers.js + MODNet (Apache-2.0), GitHub Pages. Sample photo: Buster Keaton, 1920, public domain.

A fan-made tribute, not affiliated with *Cahiers du cinéma*.

![Day 11](docs/screenshots/day-11.png)

## Day 12 · CineGlobe

**Shipped Nov 30** · [Spin the globe](https://lesley-qing-gu.github.io/ChristmasChallenge/days/12/) · Source: [`days/12/`](days/12)

What's opening in cinemas in every country, this week and next. A no-AI rebuild of my [CineGlobe](https://github.com/Lesley-Qing-Gu/CineGlobe), which used to ask Gemini to search the web on every click.

- **What it does:** spin a 3D globe where each country glows brighter the more films open there, click one for its release schedule (posters, ratings, genres, runtime, synopsis, links to TMDB and IMDb), or jump to the busiest cinema countries. Links like `#SE` open a country directly.
- **How it's built:** a small standard-library Python script asks TMDB which films open in each of 175 countries between Monday this week and Sunday next week, adds each film's local release date and details, and writes one static JSON file. A GitHub Action runs it every morning and commits the result, so visitors need no key. The globe is globe.gl with Natural Earth country shapes.
- **What I learned:** the AI call was standing in for a database that already exists. Swapping it for real data made the app faster, free to run, and right.
- **Stack:** globe.gl (three.js), plain HTML/CSS/JS, Python, TMDB API, GitHub Actions, GitHub Pages. This product uses the TMDB API but is not endorsed or certified by TMDB.

![Day 12](docs/screenshots/day-12.png)

## Day 13 · Cahiers Q&A

**Shipped Dec 2** · [See the design and demo](https://lesley-qing-gu.github.io/ChristmasChallenge/days/13/) · Page: [`days/13/`](days/13)

Ask ten scanned 2026 issues of *Cahiers du cinéma* questions in English, Chinese or French, and get answers with the issue and page for every claim. The magazine is copyrighted, so the working Q&A is private; this page shows the design, a demo and how it works. Message me for a link.

- **What it does:** you ask, for example, how *Cahiers* reviewed Hamaguchi's *Soudain*; Claude looks up the name, finds and reads the review, and answers with the critic, section, short French quotes with translations, and a citation for every claim.
- **How it's built:** ~1,000 scanned pages are OCR'd on the Mac with Apple Vision, put back into reading order column by column, every line is labelled (title, body, caption, credits, byline, ad…), and the issues are cut into 678 articles with their authors. 2,184 people and 609 films get Chinese names from Wikidata. 4,233 passages are searched in the browser with MiniSearch, and Claude answers by calling the page's own search tools.
- **What I learned:** the hard part of a RAG over a scanned magazine isn't the model, it's getting clean articles out of multi-column OCR. And deciding what not to publish matters as much as what to build.
- **Stack:** Python, Apple Vision (ocrmac), PyMuPDF, spaCy, Wikidata, MiniSearch, Claude, plain HTML/CSS/JS.

An unofficial personal reading tool, not affiliated with *Cahiers du cinéma*.

![Day 13](docs/screenshots/day-13.png)

## Day 14 · Guobao Garden Packs

**Shipped Dec 4** · [Open a pack](https://lesley-qing-gu.github.io/ChristmasChallenge/days/14/) · Source: [`days/14/`](days/14)

A pixel-art card pack made from our group chat's 2026: 47 friends, 47 award cards, five packs per browser.

- **What it does:** shake the pack, tear it open and flip a card: a pixel fruit, vegetable or flower with an award from the year's chat (Chatterbox of the Year, Chief Cinephile, Comeback King, Night Owl…), eight stat bars and a skill. Each browser gets 5 packs, one card each, no repeats, and keeps them in an album. English by default, with a 中文 switch.
- **How it's built:** one HTML file. The pack, card backs and all 47 sprites are 16×16 pixel grids drawn on canvas in code, with outlines and shading added programmatically. Cards are rendered from a JSON list of awards; draws use `crypto.getRandomValues` and are saved to localStorage before the animation, so reloading can't re-roll.
- **What I learned:** a year-in-review lands best when it's small and personal, and a five-pack limit turns it into something people compare.
- **Stack:** plain HTML/CSS/JS, Canvas 2D, Press Start 2P, localStorage, GitHub Pages.

![Day 14](docs/screenshots/day-14.png)

## Day 15 · 2026 Rant Wrapped

**Shipped Dec 6** · [Watch it](https://lesley-qing-gu.github.io/ChristmasChallenge/days/15/) · Page: [`days/15/`](days/15)

A year of my rants, wrapped up like a year-in-review: a 69-second vertical video with a catchphrase of the year, top rant genres, a top five, special awards, a rant personality and a 2027 wishlist.

- **What it is:** #JobHuntRage, #SwedishAdminDespair, #CannesTicketTears and #WixRepairPain, counted down from phone data to laundry-room bookings to Cannes tickets to recruiters, ending with "Thanks for ranting with us."
- **The page:** the video in a phone frame on its own neon palette, plain HTML/CSS on GitHub Pages.

![Day 15](docs/screenshots/day-15.png)

## Day 16 · Cinemateket Screening Archive

**Shipped Dec 8** · [Browse the archive](https://lesley-qing-gu.github.io/ChristmasChallenge/days/16/) · [中文版](https://lesley-qing-gu.github.io/ChristmasChallenge/days/16/zh/) · Source: [`days/16/`](days/16)

Six years of Cinemateket Stockholm's programme in one searchable archive: 2,420 screenings, 13 seasons, 75 countries, 1,149 directors, from February 2020 to December 2026.

- **What it does:** open any of the 13 season cards to see its programme, filter by country, decade or section, and jump from every film to IMDb and Letterboxd. An "Ask the archive" box answers plain questions like "Which Iranian films have been shown?" or "When was Tenet shown?", and can push its answer back into the schedule as a filter. English and Chinese versions.
- **How it's built:** one JSON file of screenings and a static page. The Q&A uses no AI: it parses the question for countries, decades, seasons, directors and titles, works out what's being asked (top directors, countries, films, counts, dates) and counts the answer straight from the data.
- **What I learned:** a lot of "ask anything" questions about a dataset are really filters in disguise, and answering them with rules means every number is exactly right.
- **Stack:** plain HTML/CSS/JS, JSON, GitHub Pages.

An unofficial personal project, not affiliated with Cinemateket or the Swedish Film Institute.

![Day 16](docs/screenshots/day-16.png)

## Day 17 · Novel Foley

**Shipped Dec 10** · [Listen](https://lesley-qing-gu.github.io/ChristmasChallenge/days/17/) · [Download for Mac](https://lesley-qing-gu.github.io/ChristmasChallenge/days/17/novel-foley.zip) · Source: [`days/17/novel-sfx-demo/`](days/17/novel-sfx-demo)

Paste a passage from a novel, and it's read aloud with the rain, the footsteps and the creaking door where the text says they are.

- **What it does:** a small local web page splits the passage into sentences and scenes, suggests sound effects and an ambience for each, lets you adjust every sound line by line, then generates one mixed mp3, the separate tracks and Audacity labels. Three densities: light, medium (an ambience per scene, the occasional distant sound, each sound once per scene) and full. English and Chinese text; English or Chinese interface.
- **How it's built:** about 30 keyword rules per language pick Freesound searches and place each sound at the start or end of a line, after it, or on a word; lines a narrator reads out of a book don't change the scene's setting. A Python script fetches and re-ranks Freesound results, reads the text with free Microsoft neural voices (edge-tts) or the offline macOS voices, ducks the background under the voice and levels the mix with ffmpeg. No AI model decides what a scene sounds like.
- **The page:** two passages (a short retelling of a scene from Poe's *The Fall of the House of Usher*, and a rainy night written for the demo) with a synced transcript, a voice-only / with-sound switch, and nine sounds drawn as patterns from their own loudness and spectrum.
- **Stack:** Python, pydub, ffmpeg, edge-tts, the Freesound API, plain HTML/CSS/JS.

Sounds from Freesound under CC0, CC BY and CC BY-NC licences, credited on the page.

![Day 17](docs/screenshots/day-17.png)

## Day 18 · Movie Night

**Shipped Dec 12** · [Take a seat](https://lesley-qing-gu.github.io/ChristmasChallenge/days/18/) · Page: [`days/18/`](days/18)

A 3D cinema hall in the browser, for watching a film with friends as if you'd actually gone out: velvet rows, curtains, sconces, a projector beam across the hall.

- **What it does:** pick a seat, and you see the screen from that seat's angle and hear it from that side. Dress up your avatar first (top, pants, shoes, hair, popcorn or a soda). Choose a film from your own computer; when the film starts, the house lights dim and the screen's colours spill into the room.
- **Watching together:** in its Claude artifact version, friends appear in their seats with their names, and everyone's playback follows the projectionist. Each person plays their own copy of the film, so nothing is uploaded. On this site you have the hall to yourself.
- **How it's built:** one HTML file with three.js: a procedurally built hall (canvas textures for carpet, velvet and panels), positional audio from the screen, and the screen sampled a few times a second to tint the light.
- **Stack:** plain HTML/JS, three.js, Web Audio, GitHub Pages.

![Day 18](docs/screenshots/day-18.png)

## Day 19 · Six Degrees of Cinema

**Shipped Dec 14** · [Play](https://lesley-qing-gu.github.io/ChristmasChallenge/days/19/) · Source: [`days/19/`](days/19)

A film chain game for your phone: link two directors through the films and people between them, drawn as a metro map. Each film is a coloured line, each person a station, and the end is a star. Fewer films is better.

- **How to play:** you get a start and an end, say Hou Hsiao-hsien and Hong Sang-soo. Name a film the first person worked on, then someone else in it, then another of their films, until you reach the end. Eight puzzles, one a day, each with its own colours; undo, hints along a shortest route, and the answer if you give up.
- **The data:** 308 films and 2,303 people from TMDB: the full features of 20 directors, from Truffaut and Haneke to Hou Hsiao-hsien, Tsai Ming-liang, Hong Sang-soo and Bong Joon Ho, each with its director, first ten billed actors, writers and cinematographer. Documentaries and anthology films are left out, since they link directors who never worked together. Original titles work too.
- **How it's built:** a Python script ([`tools/build_library.py`](days/19/tools/build_library.py)) pulls the credits from TMDB into one JSON file; the page reads it and finds shortest routes with a breadth-first search in the browser. No API key in the page.
- **Stack:** plain HTML/CSS/JS, Python, the TMDB API, GitHub Pages.

This product uses the TMDB API but is not endorsed or certified by TMDB.

![Day 19](docs/screenshots/day-19.png)

## Day 20 · Subtitle Player

**Shipped Dec 16** · [Open the player](https://lesley-qing-gu.github.io/ChristmasChallenge/days/20/) · Page: [`days/20/`](days/20) · Original repo: [Lesley-Qing-Gu/subtitle-player](https://github.com/Lesley-Qing-Gu/subtitle-player)

Your own subtitles, on your phone, in sync with the big screen. In Sweden most foreign films at the cinema only come with Swedish subtitles; load the `.srt` file in your own language, press play when the film starts, and each line appears on a black screen in dim blue at its timecode. It works just as well for studying a film line by line or for subtitle-based artwork.

- **What it does:** play and pause (or tap the text), jump a second back or forward to stay in sync with the film, a timeline to scrub, 2× speed, and bigger or smaller text. Chinese subtitle files in GBK as well as UTF-8.
- **On your phone:** add it to the home screen and it opens full screen like an app, and keeps working offline, even with no signal in the cinema.
- **Stack:** one HTML file, a web app manifest and a service worker. No backend, no dependencies.

![Day 20](docs/screenshots/day-20.png)

## Day 21 · Letterboxd Ticket Machine

**Shipped Dec 18** · [Print your ticket](https://lesley-qing-gu.github.io/ChristmasChallenge/days/21/) · Page: [`days/21/`](days/21)

A red vintage cinema ticket machine that prints your year on Letterboxd as one long paper ticket. It opens on my own 2026: 355 films on 212 days.

- **What it prints:** a seat map with one seat for every day of the year, shaded by how many films you watched; your busiest month and busiest day, average rating, first and last film, longest streak; bar charts of months, ratings and decades; your five-star films and the oldest film you saw; a tear-off stub with a barcode.
- **Your own year:** export your data from Letterboxd (Settings → Data), drop the `.zip` on the machine and press Print. It reads `diary.csv` in your browser; nothing is uploaded. Tap a seat to see what you watched that day, and switch between years.
- **Stack:** one HTML file, JSZip, plain CSS and JS, GitHub Pages.

![Day 21](docs/screenshots/day-21.png)

## Day 22 · Tiny Table

**Shipped Dec 20** · [Open the kitchen](https://lesley-qing-gu.github.io/ChristmasChallenge/days/22/) · Page: [`days/22/`](days/22)

A phone-first diary for home cooking, in a sticker-journal look. Snap a dish, and the background is cut away on your phone so it becomes a sticker on your kitchen shelf.

- **Kitchen:** every dish you've cooked as a cut-out plate, with how many times you've made it, categories, favourites and search. Cooked it again? One tap.
- **Diary:** a big date card with the day's dishes stuck around it, and a calendar where each day shows what you cooked.
- **What to eat:** a random pick that favours dishes you haven't made in a while, plus "Not in a while" and "Most cooked" rows.
- **On-device cutout:** an ISNet background-removal model runs in a Web Worker with onnxruntime-web; if it can't, you crop the photo to a round plate instead. Photos and dishes are saved in your browser (IndexedDB) and never leave your phone.
- **Stack:** one HTML file, onnxruntime-web (MIT), the IMG.LY ISNet model (AGPL-3.0), GitHub Pages.

![Day 22](docs/screenshots/day-22.png)

## Day 23 · Play with Calico

**Shipped Dec 22** · [Play with her](https://lesley-qing-gu.github.io/ChristmasChallenge/days/23/) · Page: [`days/23/`](days/23)

A calico cat lives in a 3D copy of my room. Throw her a ball, feed her, call her over, or just watch her nap on the armchair.

- **Play:** throw a ball and she chases it, fill her bowl and she eats, call her and she comes to beg. Tap the floor to send her walking, tap a piece of furniture and she jumps up on it, tap her to pet her.
- **Eight moods:** idle, groom, stretch, walk, run, beg, eat and sleep, each on a little hand-drawn calico sticker button.
- **Photo mode:** the 3D room swaps for a real photo of the same corner, with the camera matched to the phone that took it, so the cat walks around the real desk and chair.
- **Stack:** three.js r170 (MIT), a Meshy-generated cat model with 7 animations, a room built in code, Fredoka font (OFL), GitHub Pages. Everything is bundled; no CDN.

![Day 23](docs/screenshots/day-23.png)

## Day 24 · Pick Your Favourite

**Shipped Dec 24** · [Cast your vote](https://lesley-qing-gu.github.io/ChristmasChallenge/days/24/) · Page: [`days/24/`](days/24)

The last door: all 23 products on one page, each with a screenshot, a one-line description and a link to try it. Pick up to three favourites and send them.

- **Anonymous:** no sign-in and no names. Each browser gets a random anonymous Firebase id and keeps one vote, which you can change later.
- **Secret:** the Firestore rules let you write and read only your own vote; nobody can list or read anyone else's. There is no public results board.
- **Stack:** one HTML file, Firebase anonymous auth and Firestore (rules in [`firestore.rules`](firestore.rules)), GitHub Pages.

![Day 24](docs/screenshots/day-24.png)
