"""Cover photo for THE 3:33 CALL — Episode 1: One Rule (1080 x 1920).

Uses the same v2 art as the episode: sitter on the phone, teal hall wall,
glowing handset. Adds the series title, the 3:33 AM badge, the episode pill
and the one-rule hook.

Run: .venv/bin/python art/v2/cover.py
Outputs (in cover/):
  ep1_cover.png        1080 x 1920
  ep1_cover.jpg        1080 x 1920
  ep1_cover_3x4.jpg    1080 x 1440 (centre crop for profile grids)
"""
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import numpy as np  # noqa: E402
from PIL import Image, ImageDraw, ImageFilter, ImageFont  # noqa: E402

from vlib import (W, H, defs, grad_lin, halo, damask, vignette, rect, text, g,  # noqa: E402,F401
                  write_svg, render_svg, CREAM, YELLOW, GLOW, GLOW_HI, AMBER, AMBER_L)
from chars import sitter_bust  # noqa: E402

OUT = os.path.join(ROOT, "cover")
SVG = os.path.join(OUT, "svg")
FONT = os.path.expanduser("~/Library/Fonts/Anton-Regular.ttf")

CAP_W = (255, 255, 255)
CREAM_RGB = (0xF5, 0xEA, 0xD7)
YELLOW_RGB = (0xF3, 0xBA, 0x2A)
RED_RGB = (0xEE, 0x59, 0x4C)

# sitter placement on the cover
CX, CY, S = 536, 990, 1.76
HX, HY = CX + 150 * S, CY + 6 * S   # glowing earpiece
PILL_TXT = "EPISODE 1 · ONE RULE"
PILL_SIZE, PILL_LS = 38, 2.0


def _pill_metrics():
    f = ImageFont.truetype(FONT, PILL_SIZE)
    tw = f.getlength(PILL_TXT) + PILL_LS * (len(PILL_TXT) - 1)
    return tw, int(round(tw + 86))


def scene_svg():
    uid = "cv"
    tw, pw = _pill_metrics()
    d = [grad_lin(uid + "-b", [(0, "#1B464E"), (0.5, "#102F37"), (1, "#07151C")]),
         grad_lin(uid + "-top", [(0, "#03060B", 0.66), (0.72, "#03060B", 0.30), (1, "#03060B", 0)]),
         grad_lin(uid + "-bot", [(0, "#04070C", 0), (0.5, "#04070C", 0.62), (1, "#04070C", 0.93)]),
         grad_lin(uid + "-red", [(0, "#D54B3E"), (1, "#A72923")])]
    o = [defs(*d), rect(0, 0, W, H, "url(#%s-b)" % uid, stroke=None, sw=None), damask(uid, 0.10)]
    o.append(rect(0, 0, W, 680, "url(#%s-top)" % uid, stroke=None, sw=None))
    o.append(halo(uid + "-warm", 30, 420, 500, AMBER, 0.26))
    o.append(halo(uid + "-warm2", 1040, 1660, 420, AMBER, 0.10))
    # soft bokeh in the dark wall
    for cx, cy, r, a in [(120, 1290, 60, 0.05), (940, 560, 40, 0.06), (930, 1400, 90, 0.04)]:
        o.append('<circle cx="%s" cy="%s" r="%s" fill="%s" opacity="%s"/>' % (cx, cy, r, GLOW, a))
    # light from the handset
    o.append(halo(uid + "-gh", HX, HY, 580, GLOW, 0.30))
    # sitter bust, wide-eyed, handset at ear
    o.append(g(sitter_bust(eyes="wide", brows="worried", mouth="parted", uid=uid + "-sb", call=True),
               transform="translate(%s,%s) scale(%s)" % (CX, CY, S)))
    # pale ring arcs from the earpiece (upper right)
    for r, w, op in [(104, 8, 0.62), (146, 7, 0.44), (188, 6, 0.28)]:
        a0, a1 = math.radians(-78), math.radians(-20)
        x0, y0 = HX - 14 + r * math.cos(a0), HY - 26 + r * math.sin(a0)
        x1, y1 = HX - 14 + r * math.cos(a1), HY - 26 + r * math.sin(a1)
        o.append('<path d="M %.1f,%.1f A %s %s 0 0 1 %.1f,%.1f" fill="none" stroke="%s" '
                 'stroke-width="%s" stroke-linecap="round" opacity="%s"/>'
                 % (x0, y0, r, r, x1, y1, GLOW_HI, w, op))
    # dark base for the hook text
    o.append(rect(0, 1200, W, 720, "url(#%s-bot)" % uid, stroke=None, sw=None))
    o.append(vignette(uid, 0.62, 0.46, 0.86))
    # 3:33 AM badge (same style as the episode tag)
    o.append(rect(411, 254, 258, 64, "#000000", rx=32, stroke=None, sw=None, opacity=0.35))
    o.append(rect(407, 250, 258, 64, "#17111C", rx=32, stroke=YELLOW, sw=4.5))
    o.append(text(536, 296, "3:33 AM", size=39, fill=YELLOW, font="Anton", ls=2.4))
    # episode pill
    px = round(540 - pw / 2.0)
    o.append(rect(px + 4, 498, pw, 72, "#000000", rx=36, stroke=None, sw=None, opacity=0.35))
    o.append(rect(px, 494, pw, 72, "url(#%s-red)" % uid, rx=36, stroke=None, sw=None))
    o.append(rect(px + 4, 498, pw - 8, 64, "none", rx=32, stroke="#FFFFFF", sw=2.4, opacity=0.24))
    o.append(text(540 - PILL_LS / 2.0, 494 + 36 + 0.35 * PILL_SIZE, PILL_TXT, size=PILL_SIZE, fill=CREAM,
                  font="Anton", ls=PILL_LS))
    return "".join(o)


def fit_title(parts, size, max_w):
    while size > 40:
        f = ImageFont.truetype(FONT, size)
        sp = f.getlength(" ")
        total = sum(f.getlength(t) for t, _ in parts) + sp * (len(parts) - 1)
        if total <= max_w:
            return f, total
        size -= 2
    raise SystemExit("title does not fit")


def draw_line(draw, parts, baseline, font, stroke_w, x_center=540):
    """Draw centred uppercase Anton text made of coloured parts with a black outline."""
    sp = font.getlength(" ")
    widths = [font.getlength(t) for t, _ in parts]
    total = sum(widths) + sp * (len(parts) - 1)
    x = x_center - total / 2.0
    for (t, c), w in zip(parts, widths):
        draw.text((x, baseline), t, font=font, fill=c, stroke_width=stroke_w,
                  stroke_fill=(0, 0, 0, 255), anchor="ls")
        x += w + sp
    return total


def add_shadow(im, parts_lines, blur, dy, alpha):
    """Blurred black shadow layer for all text lines. parts_lines = [(parts, baseline, font, stroke_w)]."""
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(sh)
    for parts, baseline, font, stroke_w in parts_lines:
        sp = font.getlength(" ")
        total = sum(font.getlength(t) for t, _ in parts) + sp * (len(parts) - 1)
        x = 540 - total / 2.0
        for t, _ in parts:
            d.text((x, baseline + dy), t, font=font, fill=(0, 0, 0, alpha), stroke_width=stroke_w + 2,
                   stroke_fill=(0, 0, 0, alpha), anchor="ls")
            x += font.getlength(t) + sp
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    return Image.alpha_composite(im.convert("RGBA"), sh).convert("RGB")


def main():
    os.makedirs(SVG, exist_ok=True)
    svg = os.path.join(SVG, "ep1_cover.svg")
    art = os.path.join(OUT, "_art.png")
    write_svg(svg, scene_svg(), W, H)
    render_svg(svg, art)

    im = Image.open(art).convert("RGB")

    # ---- title ----
    title = [("THE", CREAM_RGB), ("3:33", YELLOW_RGB), ("CALL", CREAM_RGB)]
    tf, _tw = fit_title(title, 156, 930)
    tsize = tf.size
    t_base = 474
    t_sw = max(8, round(tsize * 0.085))
    # ---- hook ----
    hk = [("NEVER", RED_RGB), ("ANSWER", CAP_W)]
    hk2 = [("THE LANDLINE.", CAP_W)]
    hsize = 96
    hf = ImageFont.truetype(FONT, hsize)
    h_sw = 10
    h_b1, h_b2 = 1552, 1656
    # badge top 250, hook baseline 1656 + 10 px outline: both stay inside the 3:4 crop (y 240..1680)
    assert 250 - 240 >= 10 and 1680 - (h_b2 + h_sw) >= 10  # Anton caps have no descender

    lines = [(title, t_base, tf, t_sw), (hk, h_b1, hf, h_sw), (hk2, h_b2, hf, h_sw)]
    im = add_shadow(im, lines, 10, 10, 170)
    d = ImageDraw.Draw(im)
    for parts, baseline, font, sw in lines:
        w = draw_line(d, parts, baseline, font, sw)
        print("line", [p[0] for p in parts], "width", round(w), "px")

    # fine film grain, same feel as the render
    rng = np.random.default_rng(11)
    arr = np.asarray(im, dtype=np.int16) + rng.normal(0.0, 1.6, (H, W, 1)).astype(np.int16)
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))

    png = os.path.join(OUT, "ep1_cover.png")
    jpg = os.path.join(OUT, "ep1_cover.jpg")
    grid = os.path.join(OUT, "ep1_cover_3x4.jpg")
    im.save(png, optimize=True)
    im.save(jpg, quality=92, optimize=True, subsampling=0)
    im.crop((0, (H - 1440) // 2, W, (H + 1440) // 2)).save(grid, quality=92, optimize=True, subsampling=0)
    os.remove(art)
    for p in (png, jpg, grid):
        print("wrote", os.path.relpath(p, ROOT), os.path.getsize(p), "bytes")


if __name__ == "__main__":
    main()
