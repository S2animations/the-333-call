# THE 3:33 CALL

A 3-part vertical horror motion comic series for Reels and TikTok.
Format: 1080 × 1920, 30 fps, 58–63 s per episode. Free tools only.
Flat 2D layered SVG art, Kokoro voice, FFmpeg sound and FFmpeg render.

## Step 1 — Set up

| Tool | Status | Version |
| --- | --- | --- |
| Node.js | found | v22.24.0 |
| Python | system 3.9.6; project venv 3.12.16 | 3.12.16 |
| FFmpeg | found | 6.0 |
| Git | found | 2.54.0 |
| librsvg (`rsvg-convert`) | installed via Homebrew | 2.63.5 |
| espeak-ng | found (preinstalled) | 1.52.0 |
| PyTorch (CPU) | installed in `.venv` | 2.16.0 |
| Kokoro | installed in `.venv` | 0.9.4 |
| soundfile | installed in `.venv` | 0.14.0 |
| librosa | installed in `.venv` | 1.0.1 |
| Anton | installed in `~/Library/Fonts` | Anton-Regular.ttf |
| Inter | installed in `~/Library/Fonts` | Inter-Variable.ttf |

- `fc-cache -f` was run. `fc-match Anton` and `fc-match Inter` both resolve.
- Project folders: `art/`, `audio/`, `shots/`, `render/`, `series/`.
- Python environment: `the-333-call/.venv/bin/python` (not committed).
- Kokoro model: `hexgrad/Kokoro-82M` in the local Hugging Face cache.
- Full setup notes: `SETUP.md`.

## Stops

- Step 2: art style — sitter sheet + hall → **STOP for review**
- Step 4: voice auditions → **STOP for pick**
- Step 8: render + GitHub release `ep1`
- Step 9: series story and next episodes
