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

## Step 2 — Art style

Flat 2D vector cartoon drawn as layered SVG, rasterised to 1080 × 1920 PNG
with `rsvg-convert`. Ink `#0C0E14`, 6 px at 1080 wide. Flat fills, one darker
shadow shape per form, gradients only for light glows.

Committed art sources (Python, draws layered SVG):

- `art/lib.py` — SVG helpers, palette, `rsvg-convert` wrapper.
- `art/sitter.py` — the sitter: layered eyes, mouth and brows; dark braid;
  rust-orange cardigan; back view with phone; profile with handset; front
  full-body view with dark jeans, turned-up cuffs, ankle boots and phone.
- `art/hall.py` — the hall set: teal diamond wallpaper, wainscoting, kitchen
  doorway with fridge and rule card, wall clock at 3:33, Hollis family photo
  (four smiling kids plus the fifth girl scratched out except one eye), wall
  phone with CALLER ID window and cut coiled cord, arched hall mirror, bare
  bulb, attic stairs and ajar attic door, runner rug, plank floor.
- `art/make_sitter_sheet.py` — builds `art/sitter_sheet.svg` and
  `art/sitter_sheet.png` (6 expression tiles, back view, profile, full-body
  front view).
- `art/make_hall.py` — builds `art/hall.svg` and `art/hall.png`.
- `art/README.md` — art notes, palette, rebuild commands.

### Generated PNG and SVG files

The generated art files are **not committed** to Git:

- `art/sitter_sheet.svg` and `art/sitter_sheet.png` (1080 × 1920)
- `art/hall.svg` and `art/hall.png` (1080 × 1920)

They are rebuilt from the committed scripts. The scripts write them into
`art/`, and `.gitignore` excludes them, so a clean checkout contains source
code and docs only. Rebuild:

```bash
source .venv/bin/activate
python art/make_sitter_sheet.py
python art/make_hall.py
```

The scripts also write half-size previews to `art/_preview/` (local only,
ignored by Git).

## Stops

- Step 2: art style — sitter sheet + hall → **STOP for review**
- Step 4: voice auditions → **STOP for pick**
- Step 8: render + GitHub release `ep1`
- Step 9: series story and next episodes
