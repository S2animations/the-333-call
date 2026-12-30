"""Step 4: Generate all 14 lines with af_heart, save WAVs and word timings.

Outputs:
  audio/lines/line01.wav ... line14.wav   (24 kHz mono, Kokoro speed 1.1)
  audio/voice_full.wav                    (all lines placed on the episode timeline)
  audio/timings.json                      (line starts, word + token timings on the timeline)

Rules: word timings come from the Kokoro tokens (start_ts, end_ts), offset to
where the line starts. There is exactly 1.0 s of total silence before line 14.
"""
import json
import os
import re
import shutil
import warnings

warnings.filterwarnings("ignore")

import numpy as np
import soundfile as sf

from tts_common import make_pipeline

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "audio", "lines")
BACKUP = "/tmp/the333_backup"
os.makedirs(OUT, exist_ok=True)
os.makedirs(BACKUP, exist_ok=True)

VOICE = "af_heart"
SPEED = 1.1
SR = 24000

LINES = [
    "The family left one rule on the fridge. Never answer the landline.",
    "You're house-sitting this week. The hall phone was cut off years ago.",
    "At 3:33 AM, it rings.",
    "You shouldn't answer. But it rings again, and a soft voice says your real name.",
    "The name nobody in this house knows.",
    "You check the hall photo. Five kids are smiling. The family has four.",
    "The fifth girl's face has been scratched out. All except one eye.",
    "The old phone's caller ID is glowing. It shows your own number.",
    'The voice whispers, "Don\'t turn around. I can hear you breathing."',
    "Behind you, the attic stairs creak. In the hall mirror, they're empty.",
    '"My name is June," it says. "I\'ve been waiting in the attic."',
    "You lift the rule card. Underneath is a second rule, in your handwriting.",
    'Rule two says: "Answer it. Let her out."',
    "Your call. Comment A or B!",
]

LEAD_IN = 0.20        # s before line 1 (frame 1 already shows the hook)
GAP = 0.45            # s between lines 1..13
PRE14_SILENCE = 1.00  # s of total silence before line 14
TARGET_TOTAL = 60.0   # s; tail after line 14 is solved from this


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def synth_line(pipe, text):
    chunks, tokens = [], []
    for res in pipe(text, voice=VOICE, speed=SPEED, split_pattern=r"\n+"):
        a = res.audio.detach().cpu().numpy().reshape(-1)
        off = sum(len(c) for c in chunks) / SR
        chunks.append(a)
        for t in (res.tokens or []):
            st, en = t.start_ts, t.end_ts
            tokens.append({
                "text": t.text,
                "whitespace": bool(t.whitespace),
                "start": None if st is None else round(st + off, 4),
                "end": None if en is None else round(en + off, 4),
            })
    return np.concatenate(chunks).astype(np.float32), tokens


def align_words(text, tokens):
    """Map the original words to token timings. Returns (words, leftovers)."""
    orig = text.split()
    words = []
    ti = 0
    for w in orig:
        target = norm(w)
        if not target:
            words.append({"word": w, "start": None, "end": None})
            continue
        acc, start, end = "", None, None
        while ti < len(tokens):
            t = tokens[ti]
            tn = norm(t["text"] or "")
            if tn == "" and start is None:
                ti += 1
                continue
            if start is None:
                start = t["start"]
            end = t["end"]
            acc += tn
            ti += 1
            if acc == target:
                break
            if not target.startswith(acc):
                raise RuntimeError(f"alignment mismatch at word {w!r}: acc={acc!r}, token={t['text']!r}")
        if acc != target:
            raise RuntimeError(f"alignment failed at word {w!r}: got {acc!r}, want {target!r}")
        words.append({"word": w, "start": start, "end": end})
    leftovers = tokens[ti:]
    return words, leftovers


def fill_empty_timings(words):
    for i, w in enumerate(words):
        if w["start"] is not None:
            continue
        prev = next((x for x in reversed(words[:i]) if x["end"] is not None), None)
        nxt = next((x for x in words[i + 1:] if x["start"] is not None), None)
        if prev and nxt:
            mid = (prev["end"] + nxt["start"]) / 2
            w["start"] = w["end"] = round(mid, 4)
        elif prev:
            w["start"] = w["end"] = prev["end"]
        elif nxt:
            w["start"] = w["end"] = nxt["start"]


def main():
    pipe = make_pipeline("a")
    raw = []
    for i, text in enumerate(LINES, 1):
        y, tokens = synth_line(pipe, text)
        dur = len(y) / SR
        missing = [t for t in tokens if t["start"] is None or t["end"] is None]
        if missing:
            raise RuntimeError(f"line {i}: {len(missing)} tokens without timings")
        words, leftovers = align_words(text, tokens)
        fill_empty_timings(words)
        raw.append({"line": i, "text": text, "audio": y, "dur": dur, "tokens": tokens,
                    "words": words, "leftovers": [t["text"] for t in leftovers]})
        print(f"line {i:2d}  dur={dur:5.2f}s  words={len(words):2d}  tokens={len(tokens):2d}  "
              f"leftover={[t['text'] for t in leftovers]}", flush=True)

    speech = sum(r["dur"] for r in raw)
    tail = TARGET_TOTAL - (LEAD_IN + speech + GAP * 12 + PRE14_SILENCE)
    tail = round(min(4.2, max(2.2, tail)), 2)
    total = round(LEAD_IN + speech + GAP * 12 + PRE14_SILENCE + tail, 3)

    t = LEAD_IN
    lines_out = []
    full = np.zeros(int(round(total * SR)), dtype=np.float32)
    for r in raw:
        start = round(t, 3)
        dur = r["dur"]
        s0 = int(round(start * SR))
        full[s0:s0 + len(r["audio"])] += r["audio"]
        words = [{"word": w["word"], "start": round(start + w["start"], 3),
                  "end": round(start + w["end"], 3)} for w in r["words"]]
        tokens = [{"text": tk["text"], "start": round(start + tk["start"], 3),
                   "end": round(start + tk["end"], 3)} for tk in r["tokens"]]
        lines_out.append({
            "line": r["line"], "text": r["text"], "start": start, "end": round(start + dur, 3),
            "dur": round(dur, 3), "file": f"audio/lines/line{r['line']:02d}.wav",
            "words": words, "tokens": tokens,
        })
        sf.write(os.path.join(OUT, f"line{r['line']:02d}.wav"), r["audio"], SR)
        t = start + dur + (PRE14_SILENCE if r["line"] == 13 else GAP)

    sf.write(os.path.join(ROOT, "audio", "voice_full.wav"), full, SR)
    data = {
        "voice": VOICE, "speed": SPEED, "sr": SR, "lead_in": LEAD_IN, "gap": GAP,
        "pre14_silence": PRE14_SILENCE, "tail": tail, "total": total,
        "speech_total": round(speech, 3), "words_total": sum(len(l["words"]) for l in lines_out),
        "wpm_overall": round(sum(len(l["words"]) for l in lines_out) / speech * 60, 1),
        "timing_source": "kokoro tokens start_ts/end_ts",
        "note": "All times are seconds on the 60 s episode timeline. 1.000 s of total silence before line 14.",
        "lines": lines_out,
    }
    with open(os.path.join(ROOT, "audio", "timings.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1)
    # two small files for the rest of the pipeline: word timings and token timings
    words_doc = {k: v for k, v in data.items() if k != "lines"}
    words_doc["lines"] = [{k: v for k, v in l.items() if k != "tokens"} for l in data["lines"]]
    tokens_doc = {"note": data["note"], "lines": [{"line": l["line"], "start": l["start"], "tokens": l["tokens"]} for l in data["lines"]]}
    for name, obj in (("word_timings.json", words_doc), ("token_timings.json", tokens_doc)):
        with open(os.path.join(ROOT, "audio", name), "w", encoding="utf-8") as f:
            json.dump(obj, f, separators=(",", ":"))
        shutil.copy(os.path.join(ROOT, "audio", name), os.path.join(BACKUP, name))

    # backup outside the project (local repo resets have wiped untracked files before)
    shutil.copy(os.path.join(ROOT, "audio", "timings.json"), os.path.join(BACKUP, "timings.json"))
    shutil.copy(os.path.join(ROOT, "audio", "voice_full.wav"), os.path.join(BACKUP, "voice_full.wav"))
    for i in range(1, 15):
        shutil.copy(os.path.join(OUT, f"line{i:02d}.wav"), os.path.join(BACKUP, f"line{i:02d}.wav"))

    print(f"\nspeech={speech:.2f}s  tail={tail:.2f}s  total={total:.2f}s  "
          f"wpm_overall={data['wpm_overall']}", flush=True)
    for l in lines_out:
        print(f"line {l['line']:2d}  {l['start']:6.2f} -> {l['end']:6.2f}  ({l['dur']:.2f}s)", flush=True)
    l13, l14 = lines_out[12], lines_out[13]
    print(f"silence before line 14: {l14['start'] - l13['end']:.3f}s", flush=True)
    print("wrote audio/timings.json, word_timings.json, token_timings.json, audio/voice_full.wav, audio/lines/line01..14.wav (+ /tmp backup)")


if __name__ == "__main__":
    main()
