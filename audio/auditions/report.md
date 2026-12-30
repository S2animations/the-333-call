# Step 4 — Voice audition

Kokoro 0.9.4, `lang_code="a"`, speed 1.1, 24 kHz mono.
Pitch = median of voiced frames, librosa.pyin (70–450 Hz, frame 2048, hop 256).
Target: young woman, conversational, hushed urgency. Median pitch near 225 Hz, about 165 wpm.

Lines used:

1. The family left one rule on the fridge. Never answer the landline.
2. You're house-sitting this week. The hall phone was cut off years ago.

| Voice | Line | Duration | Median pitch | p90 pitch | Rate |
| --- | --- | ---: | ---: | ---: | ---: |
| af_heart | 1 | 4.17 s | 200.3 Hz | 275.2 Hz | 172 wpm |
| af_heart | 2 | 3.85 s | 202.6 Hz | 256.8 Hz | 187 wpm |
| **af_heart** | **1 + 2** | **8.03 s** | **201.5 Hz** | **264.3 Hz** | — |
| af_bella | 1 | 4.50 s | 201.5 Hz | 249.0 Hz | 160 wpm |
| af_bella | 2 | 4.12 s | 209.8 Hz | 258.2 Hz | 174 wpm |
| **af_bella** | **1 + 2** | **8.62 s** | **205.0 Hz** | **255.3 Hz** | — |
| af_heart,af_sky (blend) | 1 | 4.22 s | 175.4 Hz | 253.8 Hz | 170 wpm |
| af_heart,af_sky (blend) | 2 | 3.90 s | 179.5 Hz | 234.4 Hz | 185 wpm |
| **af_heart,af_sky (blend)** | **1 + 2** | **8.12 s** | **177.4 Hz** | **241.7 Hz** | — |

Listening file: `audio/auditions/ep1_audition.mp3` (Heart → Bella → Heart + Sky; each voice reads line 1, then line 2).
WAV files: `audio/auditions/<voice>_<line>.wav`.
Rebuild: `source .venv/bin/activate && python audio/audition.py`.

Status: audition record from Step 4. The pick is `af_heart`; the full 14-line voice is in
`audio/voice_report.md` and `audio/timings.json` (built by `audio/generate.py`).
