# Cinema Cover Studio 🎞️

Put yourself on the cover of a film magazine, in the style of *Cahiers du cinéma*: a black-and-white portrait on a bold colour, with the masthead, the spine and your name.

This is a no-API rebuild of my [Cahiers du Cinéma Cover Generator](https://github.com/Lesley-Qing-Gu/Cahiers-du-Cinema-Cover-Generator). The original sent each photo to Google Gemini to remove the background. Here the background is removed in the browser instead, and the photo never leaves your device.

## What's different from the original

| | Original | This version |
|---|---|---|
| Background removal | Gemini API (needs a key, uploads the photo) | [MODNet](https://huggingface.co/Xenova/modnet) portrait matting running in the browser with Transformers.js (6.6 MB, downloads once) |
| Framing | Photo fills the cover | After the cut-out, the person is framed automatically, then you can drag, scroll or pinch to adjust |
| Rendering | DOM + html-to-image | Canvas, so the download matches the preview exactly (1650 × 2200 PNG) |
| Build | React + Vite | One HTML file, no build step |
| Extras | | Colour presets, paper grain, drag and drop, dark mode, mobile layout |

## Files

- `index.html`: the whole app
- `keaton.jpg`: sample photo (Buster Keaton, 1920, public domain, via Wikimedia Commons)

A fan-made tribute, not affiliated with *Cahiers du cinéma*.
