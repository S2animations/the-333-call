# Render — Episode 1 (v2 rebuild)

Steps:

1. `.venv/bin/python shots/make_shots_v2.py` (Step 5, shots) → `shots/v2/*.png`, `shots/v2/svg/*.svg`, `shots/shotlist.json`.
2. `.venv/bin/python render/render.py` (Step 6, animation and captions) → `render/build/video_silent.mp4`.
   - Reads `shots/shotlist.json` (51 segments) and `audio/word_timings.json`.
   - Eased cameras: zoom and focus point interpolate with smoothstep over each segment; the crop box is float and resampled with LANCZOS, so the move is smooth, not stepped.
   - Cross-dissolves: the first `xf` frames of a segment blend from the previous shot's final frame; hard cuts where `xf` = 0.
   - In-shot animated layers drawn in still space before the camera crop: ringing phone (shake + expanding ring waves), whisper arcs, ticking clock second hand, eye glints, drifting dust, light pulse, and the lifted rule card (the card token moves and rotates from 47.05 s to 48.32 s; the red magnet stays on the card underneath).
   - Blink variants: `sitter_call_closed` at 13.30–13.43 s, `sitter_eyes_closed` at 32.57–32.67 s, `s14_blink` at 57.73–57.90 s.
   - Captions (same spec as v1): Anton uppercase, white with 10 px black outline, 105 px, 1–4 words per group, highlight words yellow #F3BA2A or red #EE594C, pop 85% → 93% → 100% over 3 frames, centred at 64% of frame height. The script checks every group against the safe box (bottom 18% clear, right 12% clear) before rendering. Group starts are the word starts from the Kokoro tokens.
   - Line 14 has no burned caption: the choice card carries the words (cards A/B, VS, `YOUR CALL: COMMENT A OR B ▼` banner) and the sitter's eyes dart, then blink once.
   - Finishing: fine film grain (sigma 1.3) and a faint 0.55 Hz light flicker; frames are piped as raw RGB (1080x1920, 30 fps, 1800 frames) into FFmpeg libx264 crf 18, preset fast, yuv420p → `render/build/video_silent.mp4`.
3. `audio/mix.py` (Step 7, sound) is unchanged: voice + faint 50 Hz drone under lines 1–13 (off before line 14) + four FFmpeg-made SFX, normalised to −16.0 LUFS (two-pass loudnorm) → `audio/mix.wav`.
4. Final mux (Step 8):

       ffmpeg -y -i render/build/video_silent.mp4 -i audio/mix.wav \
         -c:v copy -c:a aac -b:a 192k -ar 48000 -ac 2 -shortest -movflags +faststart \
         render/build/the_333_call_ep1.mp4

Result (ffprobe): see the final report. Audio: −16.0 LUFS integrated, −1.4 dBFS true peak (unchanged mix).

Checks done: ffprobe container/streams/duration; sampled frames pulled from the final MP4 across all 14 lines (camera moves, FX, captions inside the safe box, same characters); caption safe-box check on all 64 groups; audio loudness measured with `ebur128`.

The v2 sources (`render/render.py`, `shots/make_shots_v2.py`, `art/v2/*.py`) live in the local working copy (payload limits); this repo keeps the docs and the shot list.
