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
| PyTorch (CPU) | installed in `.venv` (CPU wheel 2.6.0, see Step 4) | 2.6.0 |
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

## Step 3 — Script

`series/episode-01-script.md` holds the 14 lines of Episode 1 with the exact
words from the brief. 150 spoken words. At 165 words per minute that is about
54.5 s of speech, plus short pauses and 1 s of total silence before line 14.

## Step 4 — Voice

Kokoro 0.9.4, `lang_code="a"`, speed 1.1, 24 kHz mono. Audition lines 1 and 2
with `af_heart`, `af_bella` and the blend `af_heart,af_sky`. Pitch is the
median of voiced frames (librosa.pyin, 70–450 Hz, frame 2048, hop 256).
Target: about 225 Hz, about 165 wpm.

| Voice | Line | Duration | Median pitch | Rate |
| --- | --- | ---: | ---: | ---: |
| af_heart | 1 | 4.17 s | 200.3 Hz | 172 wpm |
| af_heart | 2 | 3.85 s | 202.6 Hz | 187 wpm |
| **af_heart** | **1 + 2** | **8.03 s** | **201.5 Hz** | — |
| af_bella | 1 | 4.50 s | 201.5 Hz | 160 wpm |
| af_bella | 2 | 4.12 s | 209.8 Hz | 174 wpm |
| **af_bella** | **1 + 2** | **8.62 s** | **205.0 Hz** | — |
| af_heart,af_sky | 1 | 4.22 s | 175.4 Hz | 170 wpm |
| af_heart,af_sky | 2 | 3.90 s | 179.5 Hz | 185 wpm |
| **af_heart,af_sky** | **1 + 2** | **8.12 s** | **177.4 Hz** | — |

Sources: `audio/audition.py`, `audio/tts_common.py`,
`audio/auditions/report.md`, `audio/auditions/auditions.json`.
Generated WAV and MP3 files are local only and ignored by Git. Rebuild:

```bash
source .venv/bin/activate
python audio/audition.py
```

Listening file (local): `audio/auditions/ep1_audition.mp3`.

**Pick: `af_heart`.** The full 14-line voice pass uses `audio/generate.py` and
`audio/voice_report.md`: 150 words, speech 51.15 s, overall 176 wpm, per-line
median pitch 200–216 Hz. Every word and token has its Kokoro timing
(`start_ts`, `end_ts`), offset to where its line starts on the 60.0 s episode
timeline. `audio/word_timings.json` is in the repo; `audio/timings.json` and
`audio/token_timings.json` (full token tables) are generated next to it and
ignored by Git. The faster-whisper fallback was not needed.
Layout: 0.2 s lead-in, 0.45 s between lines, **1.0 s total silence before
line 14**, 2.25 s tail. Line 14 has a +2.5 dB high shelf above 2.5 kHz
(slightly brighter). Generated audio (`audio/lines/*.wav`,
`audio/voice_full.wav`) is local only and ignored by Git. Rebuild:

```bash
source .venv/bin/activate
python audio/generate.py
```

## Steps 5–8 — Shots, animation, sound, render

- **Step 5 — Shots.** `art/scenes.py`, `art/scenes_hall.py`, `art/scenes_hall2.py` and `art/scenes_june.py` build the inner SVG for each shot; `shots/make_shots.py` writes `shots/png/*.png` (59 stills: 55 shots + 4 blink variants, 1080 × 1920, `rsvg-convert`), checks the timeline is continuous 0 → 60.00 s and writes `shots/shotlist.json` (40 hard cuts, 64 segments, 60.00 s; generated, ignored by Git). Shot list with descriptions: `shots/shotlist.md`. Details: `shots/README.md`.
- **Step 6 — Animation and captions.** `render/render.py` pipes 1800 frames to FFmpeg: hard cuts on words, cut-level push-ins 100% → 106%, caption groups on the word starts (Anton, uppercase, white, 10 px black outline, 1–4 words, highlights yellow #F3BA2A or red #EE594C, pop 85% → 100% in 3 frames, centred at 64% height, bottom 18% and right 12% clear). The choice card (line 14) carries its own text; no burned caption there.
- **Step 7 — Sound.** `audio/mix.py` mixes the voice, a faint 50 Hz drone under lines 1–13 only, and four FFmpeg-made SFX (ring line 3, handset click line 4, stair creak line 10, door creak line 11). No music. Normalised to −16.0 LUFS, true peak −1.4 dBFS → `audio/mix.wav` (local, ignored). Details: `audio/README.md`.
- **Step 8 — Render and check.** Mux to H.264 1080 × 1920 30 fps yuv420p + AAC 48 kHz stereo, 60.000 s, 24.9 MB → `render/build/the_333_call_ep1.mp4` (local, ignored). Release: https://github.com/S2animations/the-333-call/releases/tag/ep1. Details: `render/README.md`.

## Stops

- Step 2: art style — sitter sheet + hall → **STOP for review** (done)
- Step 4: voice auditions → **STOP for pick** → picked `af_heart` (full voice done)
- Step 8: render + GitHub release `ep1` → **STOP: release link + post caption** (done, waiting for votes)
- Step 9: series story and next episodes (after the votes)
