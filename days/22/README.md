# Tiny Table

A phone-first home-cooking diary: snap a dish, cut it out on-device, plate it, see what you cooked each day, and get a pick for what to cook next.

## Files
- `index.html` — the whole app (UI, styles, logic)
- `bg/worker.js` — background-removal worker (runs the model off the main thread)
- `bg/ort.js`, `bg/ort-glue.js`, `bg/ort-wasm-simd-threaded.wasm` — onnxruntime-web 1.21.0 (MIT)
- `bg/m1.zip`, `bg/m2.zip` — ISNet (quint8) cutout model from @imgly/background-removal-data, split in two

## Run locally
Serve the folder over HTTP (module workers don't load from file://):

    python3 -m http.server 8000
    # open http://localhost:8000

## Storage
Inside Claude the app saves to the artifact's database (`db`) and photo store (`assets`).
Anywhere else (like this Shipmas page) it saves dishes and photos to the browser's
IndexedDB, so everything stays on your device. In a private window it falls back to
memory and entries are lost on reload.

## Licences
onnxruntime-web: MIT. The background-removal model comes from IMG.LY's
@imgly/background-removal-data, which is AGPL-3.0 — check that licence before
shipping it in a commercial product.
