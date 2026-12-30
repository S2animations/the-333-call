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
