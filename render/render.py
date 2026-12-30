"""Step 6 (v2): animate the Episode 1 stills and burn in the captions.

Smoother motion than v1:
- eased camera moves (push / pan with smoothstep easing, float crop box -> sub-pixel smooth)
- soft cross-dissolves between shots (xf frames), hard cuts only on the beat
- in-shot animated layers in still space: ringing phone (shake + waves), whisper arcs,
  ticking clock second hand, eye glints, drifting dust, the lifted rule card, light pulse
- fine film grain over the whole frame
- captions unchanged: Anton uppercase 105 px white with 10 px black outline, 1-4 words,
  yellow #F3BA2A / red #EE594C highlights, 85% -> 93% -> 100% pop over 3 frames,
  centre at 64% height, bottom 18% and right 12% clear.
"""
import json
import math
import os
import random
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS, DUR = 1080, 1920, 30, 60.0
N = int(round(DUR * FPS))
FONT = os.path.expanduser("~/Library/Fonts/Anton-Regular.ttf")
BUILD = os.path.join(ROOT, "render", "build")
CAP_SIZE = 105
CAP_CY = round(0.64 * H)          # 1229
MAX_RIGHT = W - round(0.12 * W)   # 950
MAX_BOTTOM = H - round(0.18 * H)  # 1574
COL = {"W": (255, 255, 255), "Y": (0xF3, 0xBA, 0x2A), "R": (0xEE, 0x59, 0x4C)}

GROUPS = {
    1: [(0, 2, {}), (3, 4, {4: "Y"}), (5, 7, {}), (8, 9, {}), (10, 11, {11: "Y"})],
    2: [(0, 0, {}), (1, 1, {}), (2, 3, {}), (4, 6, {}), (7, 9, {8: "Y"}), (10, 11, {})],
    3: [(0, 2, {}), (3, 4, {4: "Y"})],
    4: [(0, 1, {1: "Y"}), (2, 2, {}), (3, 6, {}), (7, 10, {}), (11, 13, {13: "Y"}), (14, 14, {})],
    5: [(0, 1, {}), (2, 4, {}), (5, 6, {6: "Y"})],
    6: [(0, 2, {}), (3, 4, {}), (5, 6, {5: "Y"}), (7, 8, {}), (9, 10, {}), (11, 12, {})],
    7: [(0, 2, {}), (3, 5, {}), (6, 7, {6: "R"}), (8, 9, {}), (10, 11, {})],
    8: [(0, 2, {}), (3, 4, {}), (5, 6, {6: "Y"}), (7, 8, {}), (9, 11, {10: "Y"})],
    9: [(0, 1, {}), (2, 2, {}), (3, 4, {}), (5, 5, {}), (6, 9, {}), (10, 10, {10: "R"})],
    10: [(0, 1, {}), (2, 4, {}), (5, 5, {}), (6, 8, {}), (9, 9, {}), (10, 11, {11: "Y"})],
    11: [(0, 1, {}), (2, 3, {3: "Y"}), (4, 5, {}), (6, 8, {}), (9, 11, {11: "Y"})],
    12: [(0, 1, {}), (2, 4, {}), (5, 7, {}), (8, 9, {}), (10, 11, {11: "R"}), (12, 12, {})],
    13: [(0, 2, {}), (3, 4, {}), (5, 7, {7: "R"})],
    14: [],
}
STRIP = ".,!?;:\"'\\u201c\\u201d\\u2018\\u2019()[]"
_fonts = {}


def font_at(px):
    if px not in _fonts:
        _fonts[px] = ImageFont.truetype(FONT, px)
    return _fonts[px]


def build_caps(wt):
    caps = []
    for ln in wt["lines"]:
        n = ln["line"]
        ws = ln["words"]
        words = [((w["word"], w["start"]) if isinstance(w, dict) else (w[0], w[1])) for w in ws]
        gs = GROUPS[n]
        if not gs:
            continue
        covered = sum(i1 - i0 + 1 for i0, i1, _ in gs)
        assert covered == len(words), f"line {n}: groups cover {covered} of {len(words)} words"
        for gi, (i0, i1, hl) in enumerate(gs):
            s = words[i0][1]
            e = words[gs[gi + 1][0]][1] if gi + 1 < len(gs) else min(ln["end"] + 0.35, DUR)
            toks = [(words[i][0].strip(STRIP).upper(), hl.get(i, "W")) for i in range(i0, i1 + 1)]
            assert 1 <= len(toks) <= 4, toks
            caps.append({"line": n, "start": s, "end": e, "toks": toks})
    caps.sort(key=lambda c: c["start"])
    for a, b in zip(caps, caps[1:]):
        assert b["start"] >= a["end"] - 1e-6, f"caption overlap: {a['toks']} / {b['toks']}"
    return caps


def cap_layer(cap, scale):
    fs = round(CAP_SIZE * scale)
    font = font_at(fs)
    sw = max(2, round(10 * scale))
    sp = font.getlength(" ")
    ws = [font.getlength(t) for t, _ in cap["toks"]]
    total = sum(ws) + sp * (len(ws) - 1)
    asc, desc = font.getmetrics()
    pad = sw + 8
    im = Image.new("RGBA", (int(round(total)) + 2 * pad, asc + desc + 2 * pad), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = pad
    for (t, c), w in zip(cap["toks"], ws):
        d.text((x, pad + asc), t, font=font, fill=COL[c] + (255,), stroke_width=sw,
               stroke_fill=(0, 0, 0, 255), anchor="ls")
        x += w + sp
    return im, total


def smooth(u):
    u = 0.0 if u < 0 else (1.0 if u > 1 else u)
    return u * u * (3.0 - 2.0 * u)


# ---------------------------------------------------------------------------
#  still-space fx
# ---------------------------------------------------------------------------

def fx_dust(draw, t, fx, W_=W, H_=H):
    rnd = random.Random(fx.get("seed", 1))
    n = fx.get("n", 20)
    for _ in range(n):
        x0 = rnd.uniform(0, W_)
        y0 = rnd.uniform(0, H_)
        vx = rnd.uniform(-9, 14)
        vy = rnd.uniform(-16, -4)
        ph = rnd.uniform(0, 6.28)
        r = rnd.uniform(1.4, 4.2)
        a = rnd.randint(22, 70)
        x = (x0 + vx * t + 16 * math.sin(t * 0.5 + ph)) % (W_ + 40) - 20
        y = (y0 + vy * t + 12 * math.cos(t * 0.4 + ph)) % (H_ + 40) - 20
        draw.ellipse((x - r, y - r, x + r, y + r), fill=(226, 240, 250, a))


def fx_ring(draw, t, fx, overlay_rot=None):
    cx, cy = fx.get("cx", 540), fx.get("cy", 880)
    s = fx.get("s", 2.45)
    amp = fx.get("amp", 1.0)
    col = (250, 216, 152)
    for side in (-1, 1):
        ox = cx + side * (150 * s + 42)
        for k in range(3):
            ph = (t * 3.0 + k / 3.0) % 1.0
            r = 26 + ph * 190
            a = int(min(255, 235 * (1 - ph) ** 1.1 * amp))
            w = max(3, int(17 * (1 - ph) + 3))
            if side < 0:
                st, en = 118, 242
            else:
                st, en = -62, 62
            draw.arc((ox - r, cy - r, ox + r, cy + r), st, en, fill=col + (a,), width=w)


def fx_whisper(draw, t, fx, lt):
    x, y = fx.get("x", 700), fx.get("y", 760)
    rot = fx.get("rot", -18)
    op = fx.get("op", 1.0)
    col = (222, 244, 255)
    for k in range(3):
        ph = (lt * 0.95 + k / 3.0) % 1.0
        r = 44 + ph * 175
        a = int(min(255, 210 * (1 - ph) ** 1.25 * op))
        w = max(3, int(13 * (1 - ph) + 2))
        draw.arc((x - r, y - r, x + r, y + r), rot - 62, rot + 34, fill=col + (a,), width=w)
    rnd = random.Random(77)
    for k in range(7):
        ph = (lt * 0.55 + rnd.random()) % 1.0
        ang = math.radians(rot + rnd.uniform(-40, 20))
        dist = 60 + ph * 200
        px = x + math.cos(ang) * dist + 10 * math.sin(lt * 2 + k)
        py = y + math.sin(ang) * dist - 14 * ph
        rr = rnd.uniform(1.6, 3.6)
        draw.ellipse((px - rr, py - rr, px + rr, py + rr), fill=col + (int(120 * (1 - ph) * op),))


def fx_glint(draw, t, fx, lt):
    x, y = fx["x"], fx["y"]
    t0, t1 = fx.get("t0", 0.0), fx.get("t1", 1.0)
    u = (lt - t0) / max(1e-3, (t1 - t0))
    if u <= 0 or u >= 1:
        return
    env = math.sin(math.pi * u) ** 1.4
    L = 26 + 88 * env
    a = int(235 * env)
    for rr, aa in [(L * 2.1, 16), (L * 1.35, 26), (L * 0.85, 44)]:
        draw.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(225, 245, 255, int(aa * env)))
    k = 0.14
    def star(l, rot=0.0, al=255, w=None):
        pts = []
        for i in range(8):
            ang = rot + i * math.pi / 4
            rad = l if i % 2 == 0 else l * k
            pts.append((x + math.cos(ang) * rad, y + math.sin(ang) * rad))
        draw.polygon(pts, fill=(255, 255, 255, al))
    star(L, 0.0, a)
    star(L * 0.42, math.pi / 4, int(a * 0.8))
    draw.ellipse((x - L * 0.12, y - L * 0.12, x + L * 0.12, y + L * 0.12), fill=(255, 255, 255, min(255, a + 20)))


def fx_clock(draw, t, fx, lt):
    cx, cy, R = fx.get("cx", 540), fx.get("cy", 936), fx.get("r", 152)
    # tick once per second with a tiny snap-in
    fr = t - math.floor(t)
    ang_deg = 6.0 * (math.floor(t) + smooth(min(1.0, fr / 0.16)))
    a = math.radians(ang_deg)
    x1, y1 = cx - math.sin(a) * 34, cy + math.cos(a) * 34
    x2, y2 = cx + math.sin(a) * R, cy - math.cos(a) * R
    col = (214, 70, 58, 255)
    draw.line((x1, y1, x2, y2), fill=col, width=5)
    draw.ellipse((x2 - 4, y2 - 4, x2 + 4, y2 + 4), fill=col)
    draw.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=(214, 70, 58, 255))


def fx_cardlift(base, t, fx, pad_cache):
    t0, t1 = fx["t0"], fx["t1"]
    u = smooth((t - t0) / max(1e-3, t1 - t0))
    p0, p1 = fx["p0"], fx["p1"]
    cx = p0[0] + (p1[0] - p0[0]) * u
    cy = p0[1] + (p1[1] - p0[1]) * u
    s = p0[2] + (p1[2] - p0[2]) * u
    rot = p0[3] + (p1[3] - p0[3]) * u
    tok, mag = pad_cache()
    # card token: 440x520 units at 2x -> display size 440*s x 520*s
    tw, th = max(2, int(round(440 * s))), max(2, int(round(520 * s)))
    tile = tok.resize((tw, th), Image.LANCZOS)
    tile = tile.rotate(rot, resample=Image.BICUBIC, expand=True)
    dx, dy = (-34 * s, -24 * s)  # card centre offset from token centre
    ar = math.radians(rot)
    ox = dx * math.cos(ar) - dy * math.sin(ar)
    oy = dx * math.sin(ar) + dy * math.cos(ar)
    px, py = int(round(cx - ox - tile.width / 2)), int(round(cy - oy - tile.height / 2))
    base.paste(tile, (px, py), tile)
    # red magnet stays over the card underneath
    ms = int(round(120 * 1.52))
    mt = mag.resize((ms, ms), Image.LANCZOS)
    base.paste(mt, (int(round(615.5 - ms / 2)), int(round(526.6 - ms / 2))), mt)


# ---------------------------------------------------------------------------
#  main
# ---------------------------------------------------------------------------

def main():
    sl = json.load(open(os.path.join(ROOT, "shots", "shotlist.json")))
    wt = json.load(open(os.path.join(ROOT, "audio", "word_timings.json")))
    caps = build_caps(wt)

    bad = 0
    for c in caps:
        im, total = cap_layer(c, 1.0)
        ox, oy = (W - im.width) // 2, CAP_CY - im.height // 2
        ok = ox >= 2 and ox + im.width <= MAX_RIGHT and oy + im.height <= MAX_BOTTOM
        if not ok:
            print("OUT OF SAFE BOX:", c["toks"], total)
        bad += 0 if ok else 1
    if bad:
        raise SystemExit(f"{bad} caption groups out of the safe box")

    segs = sl["segments"]
    assert segs[0]["f0"] == 0 and segs[-1]["f1"] == N, (segs[0]["f0"], segs[-1]["f1"])
    for a, b in zip(segs, segs[1:]):
        assert a["f1"] == b["f0"], (a["img"], b["img"])
    frame_seg = [0] * N
    si = 0
    for i in range(N):
        while si + 1 < len(segs) and i >= segs[si]["f1"]:
            si += 1
        frame_seg[i] = si
    blinks = sl.get("blinks", [])
    seg_name = {s["img"].split("/")[-1].replace(".png", ""): idx for idx, s in enumerate(segs)}

    caprng = []
    for k, c in enumerate(caps):
        f0, f1 = round(c["start"] * FPS), round(c["end"] * FPS)
        assert f1 > f0, c
        caprng.append((f0, f1, k))

    os.makedirs(BUILD, exist_ok=True)
    out = os.path.join(BUILD, "video_silent.mp4")
    log = open(os.path.join(BUILD, "ffmpeg_video.log"), "w")
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an",
           "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p",
           "-r", str(FPS), "-movflags", "+faststart", out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=log)

    src_cache = {}
    token_cache = {}

    def get_src(rel):
        if rel not in src_cache:
            if len(src_cache) >= 4:
                src_cache.pop(next(iter(src_cache)))
            im = Image.open(os.path.join(ROOT, rel)).convert("RGB")
            if im.size != (W, H):
                im = im.resize((W, H), Image.LANCZOS)
            src_cache[rel] = im.resize((2 * W, 2 * H), Image.LANCZOS)
        return src_cache[rel]

    def tokens():
        if not token_cache:
            token_cache["c1"] = Image.open(os.path.join(ROOT, "shots", "v2", "card1_token.png")).convert("RGBA")
            token_cache["mg"] = Image.open(os.path.join(ROOT, "shots", "v2", "magnet_token.png")).convert("RGBA")
        return token_cache["c1"], token_cache["mg"]

    def render_still(seg, idx, i):
        """Still-space frame (1080x1920 RGB) for segment idx at global frame i."""
        t = i / FPS
        lt = (i - seg["f0"]) / FPS
        rel = seg["img"]
        for b in blinks:
            if b["seg"] == seg["img"].split("/")[-1][:-4] and b["fa"] <= i < b["fb"]:
                rel = "shots/v2/%s.png" % b["img"]
        fxs = seg.get("fx") or []
        if not fxs:
            return get_src(rel).resize((W, H), Image.LANCZOS, box=(0, 0, 2 * W, 2 * H))
        base = get_src(rel).resize((W, H), Image.LANCZOS, box=(0, 0, 2 * W, 2 * H))
        overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)
        for fx in fxs:
            kind = fx["t"]
            if kind == "dust":
                fx_dust(draw, t, fx)
            elif kind == "ring":
                fx_ring(draw, t, fx)
            elif kind == "whisper":
                fx_whisper(draw, t, fx, lt)
            elif kind == "glint":
                fx_glint(draw, t, fx, lt)
            elif kind == "clock":
                fx_clock(draw, t, fx, lt)
            elif kind == "cardlift":
                fx_cardlift(base, t, fx, tokens)
            # pulse handled as gain
        base.paste(overlay, (0, 0), overlay)
        return base

    def compose(seg, i):
        still = render_still(seg, seg_name.get(seg["img"].split("/")[-1][:-4], 0), i)
        # ring shake (before camera so it stays registered with the phone)
        for fx in seg.get("fx") or []:
            if fx["t"] == "ring":
                ang = 0.75 * fx.get("amp", 1.0) * math.sin(2 * math.pi * 9.0 * (i / FPS))
                still = still.rotate(ang, resample=Image.BICUBIC, center=(fx.get("cx", 540), fx.get("cy", 880)),
                                     fillcolor=(10, 22, 27))
        f0, f1 = seg["f0"], seg["f1"]
        u = smooth((i - f0) / max(1, f1 - f0 - 1))
        z = seg["z"][0] + (seg["z"][1] - seg["z"][0]) * u
        cx = seg["cx"][0] + (seg["cx"][1] - seg["cx"][0]) * u
        cy = seg["cy"][0] + (seg["cy"][1] - seg["cy"][0]) * u
        if abs(z - 1.0) < 1e-4 and abs(cx - 0.5) < 1e-4 and abs(cy - 0.5) < 1e-4:
            return still
        cw, ch = W / z, H / z
        x0 = min(max(cx * W - cw / 2, 0.0), W - cw)
        y0 = min(max(cy * H - ch / 2, 0.0), H - ch)
        return still.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))

    # grain + gain LUTs
    rng = np.random.default_rng(7)
    grains = [rng.normal(0.0, 1.3, (H, W, 1)).astype(np.int16) for _ in range(6)]
    lut_cache = {}

    def gain_lut(g):
        key = round(g, 4)
        if key not in lut_cache:
            if len(lut_cache) > 32:
                lut_cache.clear()
            v = np.clip(np.arange(256) * g, 0, 255).astype(np.uint8)
            lut_cache[key] = v
        return lut_cache[key]

    capcache = {}
    final_cache = {}
    last_ci = 0
    for i in range(N):
        si = frame_seg[i]
        seg = segs[si]
        t = i / FPS
        fr = compose(seg, i)
        # cross-dissolve from the previous shot
        xf = seg.get("xf", 0)
        if si > 0 and xf > 0 and (i - seg["f0"]) < xf:
            if si - 1 not in final_cache:
                prev_seg = segs[si - 1]
                final_cache[si - 1] = compose(prev_seg, prev_seg["f1"] - 1)
            w = smooth((i - seg["f0"] + 1) / (xf + 1.0))
            a = np.asarray(final_cache[si - 1], dtype=np.float32)
            b = np.asarray(fr, dtype=np.float32)
            fr = Image.fromarray(np.clip(a * (1 - w) + b * w + 0.5, 0, 255).astype(np.uint8))
        elif si == 0 and i < 10:
            w = smooth((i + 1) / 11.0)
            arr = np.asarray(fr, dtype=np.float32) * w
            fr = Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8))

        arr = np.asarray(fr)
        # captions
        while last_ci < len(caprng) and i >= caprng[last_ci][1]:
            last_ci += 1
        if last_ci < len(caprng) and caprng[last_ci][0] <= i < caprng[last_ci][1]:
            cf0, cf1, k = caprng[last_ci]
            local = i - cf0
            sc = (0.85, 0.93, 1.0)[local] if local < 3 else 1.0
            key = (k, sc)
            if key not in capcache:
                if len(capcache) > 8:
                    capcache.clear()
                im, _ = cap_layer(caps[k], sc)
                capcache[key] = (im, (W - im.width) // 2, CAP_CY - im.height // 2)
            im, ox, oy = capcache[key]
            fr.paste(im, (ox, oy), im)
            arr = np.asarray(fr)
        # light gain (faint global flicker + per-shot pulse) and fine grain
        g = 1.0 + 0.008 * math.sin(2 * math.pi * 0.55 * t + 0.3) + 0.005 * math.sin(2 * math.pi * 1.3 * t + 1.1)
        for fx in seg.get("fx") or []:
            if fx["t"] == "pulse":
                g += fx.get("amp", 0.03) * math.sin(2 * math.pi * fx.get("hz", 1.0) * t + 0.6)
        if abs(g - 1.0) > 1e-4:
            arr = np.take(gain_lut(g), arr)
        arr = np.clip(arr.astype(np.int16) + grains[i % len(grains)], 0, 255).astype(np.uint8)
        proc.stdin.write(arr.tobytes())
        if i % 300 == 0:
            print(f"frame {i}/{N}", flush=True)
    proc.stdin.close()
    rc = proc.wait()
    log.close()
    if rc != 0:
        raise SystemExit(f"ffmpeg failed with exit code {rc}; see {BUILD}/ffmpeg_video.log")
    print(f"wrote {out}  ({os.path.getsize(out) / 1e6:.1f} MB), {N} frames, {len(segs)} segments, {len(caps)} captions")


if __name__ == "__main__":
    main()
