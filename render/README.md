# Render — Episode 1

Two steps, both scriptable from this folder:

1. `python render/render.py` (Step 6, animation and captions)
   - Reads `shots/shotlist.json` (64 segments in 40 cuts: still, start, end, cut) and `audio/word_timings.json`.
   - Each still is opened at 2x and cropped per frame: slow push-in 100% → 106% over the whole cut when the cut `push` is `in` (a cut flag from `make_shots.py`), hold otherwise. Blink beats and tag pops inside a cut keep the same smooth move.
   - Captions are drawn with Pillow in Anton (uppercase, white, 10 px black outline, 105 px), 1–4 words per group, trailing punctuation stripped, highlight words in yellow #F3BA2A or red #EE594C.
   - Every caption group pops 85% → 93% → 100% over 3 frames (0.1 s), centred at 64% of frame height. The script checks that no group enters the clear zone (bottom 18%, right 12%) before it renders; all 64 groups pass.
   - Group starts are the word starts from the Kokoro tokens, so each caption lands on its word (nearest frame, max error 17 ms).
   - Line 14 has no burned caption: the choice card carries the words (cards A/B, VS, `YOUR CALL: COMMENT A OR B` banner) and the sitter's eyes dart, then blink once.
   - Frames are piped as raw RGB (1080x1920, 30 fps, 1800 frames) into FFmpeg: libx264, crf 14, yuv420p → `render/build/video_silent.mp4` (23.5 MB).
2. `python audio/mix.py` (Step 7, sound) → `audio/mix.wav`: voice + faint 50 Hz drone under lines 1–13 (off before line 14) + four FFmpeg-made SFX (ring 440+480 Hz, handset click, stair creak, door creak), normalised to −16.0 LUFS (two-pass loudnorm).

Final mux (Step 8):

    ffmpeg -y -i render/build/video_silent.mp4 -i audio/mix.wav \
      -c:v copy -c:a aac -b:a 192k -ar 48000 -ac 2 -shortest -movflags +faststart \
      render/build/the_333_call_ep1.mp4

Result (ffprobe): H.264 1080x1920, 30 fps, yuv420p; AAC 48 kHz stereo; 60.000 s; 24.9 MB. Audio measured: −16.0 LUFS integrated, −1.4 dBFS true peak.

Checks done: ffprobe duration inside 58–63 s; a frame pulled from the middle of each of the 40 cuts was viewed (captions on the spoken words, inside the safe box, no cut-off, same sitter and June in every shot); caption timing check (max one frame); caption safe-box check on all 64 groups; audio loudness measured with `ebur128`.
