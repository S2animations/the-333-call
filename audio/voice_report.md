# Step 4 — Full voice (picked: `af_heart`)

Kokoro 0.9.4, `lang_code="a"`, voice `af_heart`, speed 1.1, 24 kHz mono.

- All 14 lines use the exact words from `series/episode-01-script.md` (150 words).
- Word timings: all from the Kokoro tokens (`start_ts`, `end_ts`, from `pred_dur`).
  The faster-whisper fallback was not needed.
  `audio/timings.json` stores `start_ts`/`end_ts` (from the start of the line) and
  `start`/`end` (offset to where the line starts on the episode timeline) for every token and word.
  `audio/word_timings.json` and `audio/token_timings.json` hold the same data split by kind.
- Line 14 is slightly brighter: high shelf +2.5 dB above 2500 Hz
  (mean spectral centroid 3435 Hz -> 3706 Hz).
- Layout: 0.20 s lead-in, 0.45 s between lines, **1.0 s total silence
  before line 14**, 2.25 s tail. Total voice track: **60.00 s** (video target 58-63 s).
- Speech time 51.15 s, overall rate 176 wpm.
  Median pitch per line: librosa.pyin (70-450 Hz, frame 2048, hop 256).

| Line | Starts | Ends | Duration | Words | Rate | Median pitch |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 0.20 s | 4.38 s | 4.17 s | 12 | 172 wpm | 200.3 Hz |
| 2 | 4.83 s | 8.68 s | 3.85 s | 12 | 187 wpm | 202.6 Hz |
| 3 | 9.12 s | 11.80 s | 2.67 s | 5 | 112 wpm | 200.3 Hz |
| 4 | 12.25 s | 16.82 s | 4.58 s | 15 | 197 wpm | 201.5 Hz |
| 5 | 17.27 s | 19.62 s | 2.35 s | 7 | 179 wpm | 207.4 Hz |
| 6 | 20.07 s | 24.52 s | 4.45 s | 13 | 175 wpm | 202.0 Hz |
| 7 | 24.98 s | 28.88 s | 3.90 s | 12 | 185 wpm | 205.0 Hz |
| 8 | 29.32 s | 33.35 s | 4.03 s | 12 | 179 wpm | 211.0 Hz |
| 9 | 33.80 s | 37.62 s | 3.83 s | 11 | 172 wpm | 209.8 Hz |
| 10 | 38.08 s | 42.20 s | 4.12 s | 12 | 174 wpm | 205.0 Hz |
| 11 | 42.65 s | 46.35 s | 3.70 s | 12 | 195 wpm | 212.2 Hz |
| 12 | 46.80 s | 51.30 s | 4.50 s | 13 | 173 wpm | 215.9 Hz |
| 13 | 51.75 s | 54.58 s | 2.83 s | 8 | 170 wpm | 201.5 Hz |
| 14 | 55.58 s | 57.75 s | 2.17 s | 6 | 166 wpm | 211.6 Hz |

Audio: `audio/voice_full.wav` (all 14 lines), `audio/lines/line01.wav` ... `line14.wav` (local, ignored).
Timings: `audio/timings.json`.
Checks: peak -1.6 dBFS, RMS -27.0 dBFS; every WAV length matches
its timing entry; each line WAV sits at its `start` time in `voice_full.wav`.

Rebuild: `source .venv/bin/activate && python audio/generate.py`.

Status: **Step 4 complete** (voice: `af_heart`). Next: Step 5 shots.
