"""Style + SVG helpers for THE 3:33 CALL v2.

Look: cinematic flat illustration. Soft gradients, layered light, thin line work.
No heavy comic outlines.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
if ART not in sys.path:
    sys.path.insert(0, ART)

from lib import (W, H, esc, g, path, rect, circle, ellipse, line, polygon, polyline, text,  # noqa: E402,F401
                 lg, rg, write_svg, render_svg, tag, _fmt)

# ---- palette --------------------------------------------------------------
NIGHT = "#070B12"
INK = "#0B1018"
TEAL_D = "#0D262C"
TEAL = "#1D4B51"
TEAL_L = "#4E8A8A"
TEAL_HI = "#9CC7C2"
CREAM = "#F5EAD7"
AMBER = "#F0B25A"
AMBER_L = "#FFD9A0"
GLOW = "#CFEAF8"
GLOW_HI = "#F2FBFF"
YELLOW = "#F3BA2A"
RED = "#C2382F"
RED_D = "#8E2420"
ORANGE = "#E27329"
BLUE = "#4A6AD0"


def defs(*parts):
    return "<defs>" + "".join(parts) + "</defs>"


def col(c, a):
    return ' stop-color="%s" stop-opacity="%s"' % (c, a)


def grad_lin(uid, stops, x1=0, y1=0, x2=0, y2=1):
    s = ""
    for st in stops:
        o, c = st[0], st[1]
        a = st[2] if len(st) > 2 else 1
        s += '<stop offset="%s" stop-color="%s" stop-opacity="%s"/>' % (o, c, a)
    return ('<linearGradient id="%s" x1="%s" y1="%s" x2="%s" y2="%s">%s</linearGradient>'
            % (uid, x1, y1, x2, y2, s))


def grad_rad(uid, stops, cx=0.5, cy=0.5, r=0.5):
    s = ""
    for st in stops:
        o, c = st[0], st[1]
        a = st[2] if len(st) > 2 else 1
        s += '<stop offset="%s" stop-color="%s" stop-opacity="%s"/>' % (o, c, a)
    return '<radialGradient id="%s" cx="%s" cy="%s" r="%s">%s</radialGradient>' % (uid, cx, cy, r, s)


def halo(uid, cx, cy, r, colr=GLOW, op=0.45, mid=0.4):
    """Soft radial light. Returns defs + circle (defs may appear anywhere in the SVG)."""
    return (defs(grad_rad(uid + "-halo", [(0, colr, op), (mid, colr, op * 0.34), (1, colr, 0)])) +
            circle(cx, cy, r, "url(#%s-halo)" % uid, None, 0))


def vgrad(uid, stops, y0, y1, x0=0, x1=0, y0b=0, y1b=1):
    """Full-width vertical gradient overlay rect (user space)."""
    return (defs('<linearGradient id="%s" gradientUnits="userSpaceOnUse" x1="%s" y1="%s" x2="%s" y2="%s">%s</linearGradient>'
                 % (uid, x0, y0, x1, y1,
                    "".join('<stop offset="%s" stop-color="%s" stop-opacity="%s"/>' % (s[0], s[1], s[2] if len(s) > 2 else 1) for s in stops))) +
            rect(0, 0, W, H, "url(#%s)" % uid, stroke=None, sw=None))


def vignette(uid="v", op=0.62, cy=0.46, r=0.82, colr="#04070C"):
    grad = '<radialGradient id="%s-vg" cx="0.5" cy="%s" r="%s">' \
           '<stop offset="0.5" stop-color="%s" stop-opacity="0"/>' \
           '<stop offset="0.82" stop-color="%s" stop-opacity="%s"/>' \
           '<stop offset="1" stop-color="%s" stop-opacity="%s"/></radialGradient>' \
           % (uid, cy, r, colr, colr, round(op * 0.5, 3), colr, op)
    return "<defs>" + grad + "</defs>" + rect(0, 0, W, H, "url(#%s-vg)" % uid, stroke=None, sw=None)


def tag_top(rules=1, time_badge=False, uid="tag", scale=1.0):
    """Top centre tag: red HOUSE RULES header + cream 1 RULE / 2 RULES. Badge 3:33 AM on line 3."""
    o = [rect(300, 70, 488, 158, "#000000", rx=28, opacity=0.30),
         rect(296, 60, 488, 158, "#0B111A", rx=28, opacity=0.95),
         rect(298.5, 62.5, 483, 153, "none", rx=26, stroke=CREAM, sw=2.2, opacity=0.16),
         rect(334, 76, 412, 52, "url(#%s-red)" % uid, rx=14, stroke=None, sw=None),
         text(540, 113, "HOUSE RULES", size=33, fill=CREAM, font="Anton", ls=1.8),
         text(540, 195, "1 RULE" if rules == 1 else "2 RULES", size=58, fill=CREAM, font="Anton", ls=2.2)]
    if time_badge:
        o += [rect(402, 242, 284, 76, "#000000", rx=38, opacity=0.35),
              rect(398, 234, 284, 76, "#17111C", rx=38, stroke=YELLOW, sw=4.5),
              text(540, 287, "3:33 AM", size=44, fill=YELLOW, font="Anton", ls=2.2)]
    body = defs(grad_lin(uid + "-red", [(0, "#D54B3E"), (1, "#A72923")])) + "".join(o)
    if scale != 1.0:
        body = g(body, transform="translate(540,140) scale(%s) translate(-540,-140)" % scale)
    return g(body, id=uid + "-tag")


def damask(uid, op=0.12, y0=0, y1=H):
    """Subtle tone-on-tone damask wallpaper pattern over the teal wall."""
    tile = ('<pattern id="%s-pat" width="132" height="168" patternUnits="userSpaceOnUse">'
            '<g fill="none" stroke="%s" stroke-width="3" stroke-linejoin="round" stroke-linecap="round">'
            '<path d="M 66,28 C 82,50 78,72 66,86 C 54,72 50,50 66,28 Z"/>'
            '<path d="M 66,86 C 86,82 104,92 114,112 C 92,116 76,106 66,96 C 56,106 40,116 18,112 C 28,92 46,82 66,86 Z"/>'
            '<path d="M 66,96 L 66,128 M 66,108 C 58,112 54,118 52,126 M 66,108 C 74,112 78,118 80,126"/>'
            '<circle cx="66" cy="18" r="4" fill="%s" stroke="none"/></g></pattern>' % (uid, TEAL_HI, TEAL_HI))
    return (defs(tile) +
            g(rect(0, y0, W, y1 - y0, "url(#%s-pat)" % uid, stroke=None, sw=None),
              opacity=op, clip_path="url(#%s-pclip)" % uid) if False else
            defs(tile) + rect(0, y0, W, y1 - y0, "url(#%s-pat)" % uid, stroke=None, sw=None, opacity=op))


def teal_wall(uid="w", pat_op=0.13, wainscot=None, dark_top=0.45):
    """Teal damask hallway wall. wainscot = y where the rail starts (panel + floor below)."""
    d = [grad_lin(uid + "-tw", [(0, "#23565D"), (0.5, "#184148"), (1, "#0E2A31")]),
         grad_lin(uid + "-top", [(0, "#04070C", dark_top), (1, "#04070C", 0)]),
         grad_lin(uid + "-rail", [(0, "#2C6268"), (1, "#173D43")]),
         grad_lin(uid + "-pan", [(0, "#123238"), (1, "#0A1F25")]),
         grad_lin(uid + "-flr", [(0, "#0B1A22"), (1, "#050B11")])]
    o = [defs(*d), rect(0, 0, 1080, 1920, "url(#%s-tw)" % uid, stroke=None, sw=None),
         damask(uid, pat_op),
         rect(0, 0, 1080, 360, "url(#%s-top)" % uid, stroke=None, sw=None)]
    if wainscot:
        wy = wainscot
        o += [rect(0, wy, 1080, 34, "url(#%s-rail)" % uid, stroke=None, sw=None),
              rect(0, wy, 1080, 3, "#6FA9A8", stroke=None, sw=None, opacity=0.35),
              rect(0, wy + 36, 1080, 30, "#04070C", stroke=None, sw=None, opacity=0.30),
              rect(0, wy + 20, 1080, 2, "#04070C", stroke=None, sw=None, opacity=0.45),
              rect(0, wy + 66, 1080, 250, "url(#%s-pan)" % uid, stroke=None, sw=None),
              rect(0, wy + 316, 1080, 16, "#0A1B22", stroke=None, sw=None),
              rect(0, wy + 332, 1080, 1920 - wy - 332, "url(#%s-flr)" % uid, stroke=None, sw=None)]
    return "".join(o)


def pill(cx, cy, label, fill, colr, s=1.0, size=44, rot=0.0, dark=None):
    """Rounded UI pill label with soft shadow. Returns SVG group."""
    if not s or s <= 0:
        return ""
    w = int(len(label) * size * 0.60 + 76)
    h = int(size * 1.9)
    d = dark or "#1A0F08"
    body = [rect(-w / 2 + 4, -h / 2 + 8, w, h, "#000000", rx=h / 2, stroke=None, sw=None, opacity=0.35),
            rect(-w / 2, -h / 2, w, h, fill, rx=h / 2, stroke=None, sw=None),
            rect(-w / 2 + 4, -h / 2 + 4, w - 8, h - 8, "none", rx=h / 2 - 4, stroke="#FFFFFF", sw=3, opacity=0.28),
            text(0, size * 0.36, label, size=size, fill=colr, font="Anton", ls=1.6)]
    return g("".join(body), transform="translate(%s,%s) rotate(%s) scale(%s)" % (cx, cy, rot, s))


def would(d, fill=INK, sw=0, **kw):
    """Path with no stroke unless sw > 0 (convenience for filled shapes)."""
    return path(d, fill, None if sw == 0 else INK, sw, **kw) if sw == 0 else path(d, fill, INK, sw, **kw)


def card_shadow(x, y, w, h, rx=14, op=0.42, dx=14, dy=18):
    """Layered soft drop shadow (no filters needed)."""
    o = []
    for i, (grow, a) in enumerate([(30, 0.14), (18, 0.2), (8, 0.3), (0, 0.42)]):
        o.append(rect(x - grow / 2 + dx, y - grow / 2 + dy, w + grow, h + grow, "#02050A", rx=rx + grow / 2,
                      stroke=None, sw=None, opacity=a * op / 0.42))
    return "".join(o)
