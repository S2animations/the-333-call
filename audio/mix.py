"""Step 7: sound mix for Episode 1 - voice, one faint 50 Hz drone, four FFmpeg-made SFX.

- Voice: audio/voice_full.wav (af_heart, 60.00 s).
- One faint low drone (50 Hz, very quiet) under lines 1 to 13 only. It is off before
  line 14 starts (55.58 s) and stays off for the whole choice card. No music.
- Sound effects, all made with FFmpeg (lavfi sine / noise / aevalsrc), not downloaded:
    phone ring   440 Hz + 480 Hz in two bursts   at 10.44 s  (line 3, the phone bell)
    handset click                               at 13.76 s  (line 4, handset picked up)
    stair creak                                 at 39.56 s  (line 10, "the attic stairs creak")
    door creak                                  at 42.80 s  (line 11, June at the attic door)
- Mix, then normalise the final mix to about -16 LUFS (two-pass loudnorm, linear)
  -> audio/mix.wav (48 kHz stereo, 60.00 s).
"""
import json
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "audio", "build")
os.makedirs(B, exist_ok=True)
F = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"]
FQ = ["ffmpeg", "-y", "-hide_banner", "-nostats"]  # info log, for loudnorm JSON

# absolute start times of the SFX in the episode (seconds)
RING_T, CLICK_T, STAIR_T, DOOR_T = 10.44, 13.76, 39.56, 42.80


def run(args, capture=True):
    p = subprocess.run(args, capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit("command failed:\n  " + " ".join(args) + "\n" + p.stderr[-1500:])
    return p.stderr


def make_sfx():
    # phone ring: 440 + 480 Hz, two bursts of 0.42 s, 0.14 s apart, slight bell rasp
    run(F + ["-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000:duration=0.42",
             "-f", "lavfi", "-i", "sine=frequency=480:sample_rate=48000:duration=0.42",
             "-filter_complex",
             "[0:a][1:a]amix=inputs=2:normalize=0,volume=0.8,tremolo=f=19:d=0.35,"
             "afade=t=in:st=0:d=0.012,afade=t=out:st=0.39:d=0.03,asplit=2[a][b];"
             "[b]adelay=560:all=1[bd];[a][bd]amix=inputs=2:normalize=0,volume=0.55",
             os.path.join(B, "sfx_ring.wav")])
    # handset click: short noise tick + low thunk
    run(F + ["-f", "lavfi", "-i", "anoisesrc=color=white:duration=0.035:amplitude=0.9:sample_rate=48000",
             "-f", "lavfi", "-i", "sine=frequency=170:sample_rate=48000:duration=0.13",
             "-filter_complex",
             "[0:a]highpass=f=900,afade=t=out:st=0.004:d=0.03,volume=0.7[n];"
             "[1:a]afade=t=out:st=0:d=0.11,volume=0.55[s];[n][s]amix=inputs=2:normalize=0,volume=0.8",
             os.path.join(B, "sfx_click.wav")])
    # stair creak: slow stick-slip groan
    run(F + ["-f", "lavfi", "-i",
             "aevalsrc=0.55*sin(2*PI*(135+38*sin(2*PI*1.5*t))*t)*(0.55+0.45*sin(2*PI*26*t))"
             "*exp(-2.3*t)*min(1\\,t/0.05):duration=0.85:sample_rate=48000",
             "-af", "lowpass=f=900,volume=0.55", os.path.join(B, "sfx_stair.wav")])
    # door creak: longer, higher squeal with a slow wobble
    run(F + ["-f", "lavfi", "-i",
             "aevalsrc=0.32*sin(2*PI*(430+95*sin(2*PI*0.8*t))*t)*(0.55+0.45*sin(2*PI*13*t))"
             "*exp(-1.05*t)*min(1\\,t/0.18):duration=1.15:sample_rate=48000",
             "-af", "bandpass=f=750:w=600,volume=0.6", os.path.join(B, "sfx_door.wav")])
    # drone: 50 Hz + a little 100/150 Hz, very quiet, fades in and out before line 14
    run(F + ["-f", "lavfi", "-i",
             "aevalsrc=0.5*sin(2*PI*50*t)+0.16*sin(2*PI*100*t)+0.08*sin(2*PI*150*t)"
             ":duration=55.3:sample_rate=48000",
             "-af", "afade=t=in:st=0:d=0.6,afade=t=out:st=54.8:d=0.5,volume=0.075",
             os.path.join(B, "drone.wav")])


def mix():
    def ms(t):
        return str(int(round(t * 1000)))
    raw = os.path.join(B, "mix_raw.wav")
    fc = (
        "[0:a]aresample=48000,aformat=channel_layouts=stereo[v];"
        f"[1:a]aformat=channel_layouts=stereo,adelay=150:all=1[dr];"
        f"[2:a]aformat=channel_layouts=stereo,adelay={ms(RING_T)}:all=1[ring];"
        f"[3:a]aformat=channel_layouts=stereo,adelay={ms(CLICK_T)}:all=1[click];"
        f"[4:a]aformat=channel_layouts=stereo,adelay={ms(STAIR_T)}:all=1[stair];"
        f"[5:a]aformat=channel_layouts=stereo,adelay={ms(DOOR_T)}:all=1[door];"
        "[v][dr][ring][click][stair][door]amix=inputs=6:normalize=0:duration=first,"
        "atrim=0:60,asetpts=N/SR/TB[pre]"
    )
    run(F + ["-i", os.path.join(ROOT, "audio", "voice_full.wav"),
             "-i", os.path.join(B, "drone.wav"), "-i", os.path.join(B, "sfx_ring.wav"),
             "-i", os.path.join(B, "sfx_click.wav"), "-i", os.path.join(B, "sfx_stair.wav"),
             "-i", os.path.join(B, "sfx_door.wav"),
             "-filter_complex", fc, "-map", "[pre]", "-ar", "48000", "-c:a", "pcm_f32le", raw])

    # pass 1: measure
    p = subprocess.run(FQ + ["-i", raw, "-af",
                             "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.search(r"\{[^{}]+\}", p.stderr[p.stderr.rfind("{"):], re.S)
    info = json.loads(m.group(0))
    print("pass 1 measure:", {k: info[k] for k in ("input_i", "input_tp", "input_lra", "input_thresh", "target_offset")})
    # pass 2: apply linear gain so the mix lands at -16 LUFS
    out = os.path.join(ROOT, "audio", "mix.wav")
    ln = ("loudnorm=I=-16:TP=-1.5:LRA=11:linear=true:print_format=json"
          f":measured_I={info['input_i']}:measured_TP={info['input_tp']}"
          f":measured_LRA={info['input_lra']}:measured_thresh={info['input_thresh']}"
          f":offset={info['target_offset']}")
    pp = subprocess.run(FQ + ["-i", raw, "-af", ln, "-ar", "48000", "-c:a", "pcm_s16le", out],
                        capture_output=True, text=True)
    if pp.returncode != 0:
        raise SystemExit("pass 2 failed:\n" + pp.stderr[-1500:])
    err = pp.stderr
    m2 = re.search(r"\{[^{}]+\}", err[err.rfind("{"):], re.S)
    if m2:
        o = json.loads(m2.group(0))
        print("pass 2 result:", {k: o.get(k) for k in ("output_i", "output_tp", "output_lra", "normalization_type")})
    return out


def verify(path):
    p = subprocess.run(F + ["-hide_banner", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True)
    txt = p.stderr
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", txt)
    tp = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", txt)
    print("ebur128: integrated", i[-1] if i else "?", "LUFS, true peak", tp[-1] if tp else "?", "dBFS")
    d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "default=nw=1:nk=1", path], capture_output=True, text=True)
    print("duration:", d.stdout.strip(), "s")


if __name__ == "__main__":
    make_sfx()
    out = mix()
    verify(out)
