# DBL Design: Phase Two

Client work for DBL Design (Automate2Scale).

- `dbl-phase-two-combined-script.md`: the 17-scene Phase Two customer journey script.
- `phase2/`: the Phase Two animated film. `python3 build.py` writes `film.html`; `node capture.js` renders `DBL Phase Two.mp4` with the narration.
- `build-and-price/`: the Build & Price walkthrough video and its script (`film/` holds the captures, audio and build files).
- `proto/`: local copy of the Build & Price prototype used for screen captures (serve with `python3 -m http.server 8765`).

Narration is voiced with ElevenLabs via `voice.py <keyfile>`. The API key is never stored in this repo.
