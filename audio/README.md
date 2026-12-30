# Audio — Episode 1

- `tts_common.py` — Kokoro pipeline setup (`lang_code="a"`, repo `hexgrad/Kokoro-82M`), with the espeak-ng data path patch for this machine.
- `audition.py` — Step 4 auditions (`af_heart`, `af_bella`, `af_heart,af_sky`) on lines 1–2; report in `auditions/report.md`. Pick: `af_heart`.
- `generate.py` — all 14 lines with `af_heart`, speed 1.1, 24 kHz mono. Saves `audio/lines/line01..14.wav`, `audio/voice_full.wav` (60.00 s: 0.20 s lead-in, 0.45 s gaps, exactly 1.000 s of silence before line 14, 2.25 s tail) and the timings from the Kokoro tokens (`start_ts`, `end_ts`).
- `word_timings.json` — word start and end times on the episode timeline (in the repo: 150 words, 14 lines). `timings.json` and `token_timings.json` (full token tables) are written by `generate.py` and ignored by Git.
- `mix.py` — Step 7 sound: voice only, one faint 50 Hz drone under lines 1–13 (off before line 14 and for the choice card), and four SFX made with FFmpeg (no downloads):
  - phone ring, 440 Hz + 480 Hz in two bursts, at 10.44 s (line 3);
  - handset click at 13.76 s (line 4);
  - stair creak at 39.56 s (line 10);
  - door creak at 42.80 s (line 11).
  Normalised to −16.0 LUFS (two-pass loudnorm, linear when it reaches the target) into `audio/mix.wav` (48 kHz stereo, 60.00 s). Measured: −16.0 LUFS integrated, −1.4 dBFS true peak.
