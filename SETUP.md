# THE 3:33 CALL — Setup

## Step 1: Set up (2026-12-30)

| Tool | Found | Action |
| --- | --- | --- |
| Node | v22.24.0 (npm 10.9.9) | OK (22+) |
| FFmpeg | 6.0 (preinstalled) | OK |
| Python | 3.9.6 system | Too old for Kokoro 0.9.4. Created a Python 3.12.16 venv in `.venv/` with `uv`. |
| librsvg (`rsvg-convert`) | Not installed | Installed `librsvg 2.63.5` with Homebrew. |
| espeak-ng | 1.52.0 (preinstalled) | OK |
| PyTorch | Not installed | `torch 2.16.0` CPU wheel from `https://download.pytorch.org/whl/cpu` into `.venv/`. |
| Kokoro | Not installed | `kokoro 0.9.4`, `soundfile 0.14.0`, `librosa 1.0.1` into `.venv/`. |
| Fonts | Not installed | `Anton-Regular.ttf` and `Inter-Variable.ttf` from `google/fonts` (OFL) in `~/Library/Fonts`, then `fc-cache -f`. |
| GitHub repo | `S2animations/the-333-call` did not exist | Created (public) and cloned to `the-333-call/`. |

Folders: `art/`, `audio/`, `shots/`, `render/`, `series/`.

Notes:
- Activate the Python env with `source .venv/bin/activate` (Python 3.12.16).
- The macOS terminal has no GitHub credentials, so commits go to GitHub through the connected GitHub app tools.

Step 4 environment fixes:
- `torch` in `.venv` was changed from 2.16.0 to 2.6.0 (CPU wheel from `https://download.pytorch.org/whl/cpu`). Kokoro's phonemizer imports `spacy-curated-transformers`, which needs `torch.jit.script`; torch 2.16.0 does not export it. `audio/tts_common.py` also re-attaches `torch.jit.script` and `torch.jit.trace` if a torch build lacks them.
- `espeakng-loader 0.2.4` points at a missing `phontab` on this Mac and exits 1. `audio/tts_common.py` patches its data path to `/opt/homebrew/share/espeak-ng-data` before Kokoro loads.
- Audition pitch: librosa.pyin, 70-450 Hz, frame 2048, hop 256, at 24 kHz; median of voiced frames.

Step 4 full voice (pick: `af_heart`):
- `audio/generate.py` runs Kokoro per line (speed 1.1) and reads token timings from `res.tokens[].start_ts/end_ts` (Kokoro fills these from `pred_dur` when `return_output=True`).
- Fallback `faster-whisper` is coded but was not needed (it is not installed in `.venv`).
- Line 14 brightness: scipy RBJ high shelf, +2.5 dB at 2500 Hz, same length and timing.
- Layout: 0.2 s lead-in, 0.45 s between lines, 1.0 s total silence before line 14, 2.25 s tail = 60.0 s.
