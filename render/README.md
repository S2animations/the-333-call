# Render — Episode 1

Two steps, both scriptable from this folder:

1. `python render/render.py` (Step 6, animation and captions)
   - Reads `shots/shotlist.json` (60 segments: still, start, end, push) and `audio/word_timings.json`.
   - Each still is opened at 2x and cropped per frame: slow push-in 100% → 106% for `push=in`, hold otherwise.
   - Captions are drawn with Pillow in Anton (uppercase, white, 10 px black outline, 105 px), 1–4 words per group, highlight words in yellow #F3BA2A or red #EE594C.
   - Every caption group pops 85% → 90% → 95% → 100% over 3 frames (0.1 s), centred at 64% of frame height. The script checks that no group enters the clear zone (bottom 18%, right 12%) before it renders.
   - Frames are piped as raw RGB (1080x1920, 30 fps, 1800 frames) into FFmpeg: libx264, crf 14, yuv420p → `render/build/video_silent.mp4`.
2. `python audio/mix.py` (Step 7, sound) → `audio/mix.wav`: voice + faint 50 Hz drone under lines 1–13 (off before line 14) + four FFmpeg-made SFX (ring 440+480 Hz, handset click, stair creak, door creak), normalised to −16 LUFS (two-pass loudnorm, linear).

Final mux (Step 8):

    ffmpeg -i render/build/video_silent.mp4 -i audio/mix.wav \
      -c:v copy -c:a aac -b:a 192k -ar 48000 -ac 2 -shortest -movflags +faststart \
      render/build/the_333_call_ep1.mp4

Result (ffprobe): H.264 1080x1920, 30 fps, yuv420p; AAC 48 kHz stereo; 60.000 s, 23.9 MB.

Checks done: ffprobe duration inside 58–63 s; a frame pulled from the middle of each of the 40 cuts was viewed; captions start on the frame nearest the word start from the Kokoro tokens (max error 17 ms, one frame).
