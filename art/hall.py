"""The hall set + props for THE 3:33 CALL.

Layout (1080x1920):
  ceiling 0..236 | wall 236..1432 | floor 1432..1920
  kitchen doorway x 18..262 | clock (340,430) | small frame (560,430)
  hall photo (510,700) | wall phone (764,720) | mirror (440,1016)
  attic stairs x 836..1080 y 680..1432 | attic door x 866..1066 y 366..680
  bare bulb (800,384)
"""
import math
from lib import *

WOOD = "#5C3B27"
WOOD_D = "#3A2418"
WOOD_HI = "#7A5238"
WALL = TEAL
WALL_DARK = "#1E2230"
UK_NUMBER = "07700 900 123"
PHOTO_SKIN = ["#E9C29E", "#D9A47E", "#E3B590", "#C98F6A"]


def hall_defs(uid="hall"):
    d = []
    d.append(
        f'<pattern id="{uid}-diamond" width="96" height="120" patternUnits="userSpaceOnUse">'
        f'<path d="M 48,0 L 96,60 L 48,120 L 0,60 Z" fill="none" stroke="{TEAL_L}" stroke-width="4"/>'
        f'<path d="M 48,42 L 66,60 L 48,78 L 30,60 Z" fill="{TEAL_L}" opacity="0.55"/>'
        f'<circle cx="48" cy="60" r="4" fill="{WALL}" opacity="0.9"/>'
        f'<circle cx="48" cy="0" r="5" fill="{TEAL_L}" opacity="0.7"/>'
        f'<circle cx="0" cy="60" r="5" fill="{TEAL_L}" opacity="0.7"/>'
        f'<circle cx="96" cy="60" r="5" fill="{TEAL_L}" opacity="0.7"/>'
        f'</pattern>')
    d.append(lg(f"{uid}-door-glow", [(0, "#F8D998"), (0.45, AMBER), (1, "#A85B28")], x1=0.1, y1=1, x2=0.6, y2=0))
    d.append(lg(f"{uid}-floor-light", [(0, "#F6D08A", 0.62), (0.5, AMBER, 0.34), (1, AMBER, 0.0)],
                x1=0.05, y1=0.0, x2=0.9, y2=0.85))
    d.append(rg(f"{uid}-bulb-glow", [(0, AMBER_L, 0.8), (0.32, AMBER, 0.4), (1, AMBER, 0.0)], r=0.5))
    d.append(rg(f"{uid}-door-wash", [(0, AMBER, 0.46), (0.55, AMBER, 0.17), (1, AMBER, 0.0)], r=0.5))
    d.append(rg(f"{uid}-gap-glow", [(0, PHONE, 0.5), (0.6, PHONE, 0.18), (1, PHONE, 0.0)], r=0.5))
    d.append(lg(f"{uid}-mirror-glass", [(0, "#2C4A52"), (0.55, "#1D333C"), (1, "#12202A")], x1=0, y1=0, x2=0.35, y2=1))
    d.append(lg(f"{uid}-photo-bg", [(0, "#E1D1B0"), (1, "#C2AC86")], x1=0, y1=0, x2=0.2, y2=1))
    d.append(rg(f"{uid}-vignette", [(0.58, NIGHT0, 0.0), (1, NIGHT0, 0.62)], cx=0.5, cy=0.46, r=0.74))
    return f"<defs>{''.join(d)}</defs>"


def wall_clock(cx=340, cy=430, r=78, hour=3, minute=33, uid="clock", tag=None):
    out = []
    out.append(circle(cx, cy - r - 9, 10, NIGHT3, OUTLINE, 5))
    out.append(circle(cx, cy, r, NIGHT3, OUTLINE, 6))
    out.append(circle(cx, cy, r - 12, "#EADABE", OUTLINE, 5))
    for i in range(60):
        a = math.radians(i * 6)
        if i % 5 == 0:
            r1, r2, sw, col = r - 27, r - 16, 5, OUTLINE
        else:
            r1, r2, sw, col = r - 23, r - 18, 2.4, "#8E7E68"
        out.append(line(cx + r1 * math.sin(a), cy - r1 * math.cos(a),
                        cx + r2 * math.sin(a), cy - r2 * math.cos(a), col, sw, cap="butt"))
    for num, ang in [(12, 0), (3, 90), (6, 180), (9, 270)]:
        a = math.radians(ang)
        rr = r - 36
        out.append(text(cx + rr * math.sin(a), cy - rr * math.cos(a) + 7, str(num), size=21,
                        fill="#3A2A22", weight=800))
    ah = math.radians((hour % 12 + minute / 60.0) * 30)
    am = math.radians(minute * 6)
    out.append(line(cx, cy, cx + (r - 30) * math.sin(ah), cy - (r - 30) * math.cos(ah), OUTLINE, 11))
    out.append(line(cx, cy, cx + (r - 18) * math.sin(am), cy - (r - 18) * math.cos(am), OUTLINE, 7))
    out.append(circle(cx, cy, 7.5, RED, OUTLINE, 4))
    out.append(path(f"M {cx - r * 0.58},{cy - r * 0.52} A {r - 14} {r - 14} 0 0 1 {cx - r * 0.12},{cy - r + 15}",
                    "none", CREAM, 4.5, opacity=0.55))
    return g("".join(out), id=f"{uid}-wall-clock")


def small_frame(cx=560, cy=430, w=128, h=152, uid="sf1", tilt=2.5, variant=0):
    x, y = cx - w / 2, cy - h / 2
    o = []
    o.append(circle(cx, y - 12, 5, NIGHT3, OUTLINE, 4))
    o.append(line(cx, y - 8, cx - w * 0.22, y + 8, OUTLINE, 3.5))
    o.append(line(cx, y - 8, cx + w * 0.22, y + 8, OUTLINE, 3.5))
    o.append(rect(x, y, w, h, WOOD, rx=6, stroke=OUTLINE, sw=6))
    o.append(rect(x + 7, y + 7, w - 14, h - 14, "none", rx=3, stroke=WOOD_HI, sw=3.5))
    px, py, pw, ph = x + 16, y + 16, w - 32, h - 32
    o.append(rect(px, py, pw, ph, CREAM, rx=2, stroke=OUTLINE, sw=4))
    ix, iy, iw, ih = px + 7, py + 7, pw - 14, ph - 14
    o.append(rect(ix, iy, iw, ih, NIGHT2, rx=1, stroke=None, sw=None))
    cid = f"{uid}-clip"
    o.append(f'<defs><clipPath id="{cid}"><rect x="{ix}" y="{iy}" width="{iw}" height="{ih}"/></clipPath></defs>')
    land = circle(ix + iw * 0.72, iy + ih * 0.26, iw * 0.11, CREAM, None, 0)
    land += path(f"M {ix},{iy + ih * 0.68} Q {ix + iw * 0.3},{iy + ih * 0.5} {ix + iw * 0.55},{iy + ih * 0.68} "
                 f"T {ix + iw},{iy + ih * 0.62} L {ix + iw},{iy + ih} L {ix},{iy + ih} Z", TEAL, None, 0)
    land += path(f"M {ix},{iy + ih * 0.84} Q {ix + iw * 0.4},{iy + ih * 0.72} {ix + iw},{iy + ih * 0.86} "
                 f"L {ix + iw},{iy + ih} L {ix},{iy + ih} Z", "#2E5557", None, 0)
    hx, hy = ix + iw * 0.24, iy + ih * 0.66
    land += rect(hx, hy, iw * 0.26, ih * 0.2, "#3B2B22", stroke=OUTLINE, sw=3)
    land += polygon([(hx - 4, hy), (hx + iw * 0.13, hy - ih * 0.13), (hx + iw * 0.26 + 4, hy)], "#6B3F2A", OUTLINE, 3)
    land += rect(hx + iw * 0.09, hy + ih * 0.07, iw * 0.08, ih * 0.09, YELLOW, stroke=None, sw=None)
    o.append(g(land, clip_path=f"url(#{cid})"))
    return g("".join(o), id=f"{uid}-small-frame", transform=f"rotate({tilt} {cx} {cy})" if tilt else None)


def hall_mirror(cx=440, cy=1016, w=270, h=318, uid="mirror", mood="hall"):
    x0, x1 = cx - w / 2, cx + w / 2
    yb, yt = cy + h / 2, cy - h / 2
    r = w / 2.0
    ay = yt + r
    outer = f"M {x0},{yb} L {x0},{ay} A {r} {r} 0 0 1 {x1},{ay} L {x1},{yb} Z"
    ins = 22
    r2 = r - ins
    glass = (f"M {x0 + ins},{yb - ins} L {x0 + ins},{ay} A {r2} {r2} 0 0 1 {x1 - ins},{ay} "
             f"L {x1 - ins},{yb - ins} Z")
    cid = f"{uid}-glass-clip"
    o = []
    o.append(f'<defs><clipPath id="{cid}"><path d="{glass}"/></clipPath></defs>')
    o.append(path(outer, WOOD, OUTLINE, 6))
    o.append(path(glass, f"url(#hall-mirror-glass)", OUTLINE, 5))
    gx0, gx1, gyb, gyt = x0 + ins, x1 - ins, yb - ins, yt + ins
    refl = []
    if mood == "hall":
        refl.append(polygon([(gx0 + 6, gyb), (gx0 + 80, gyt + 30), (gx0 + 108, gyt + 30), (gx0 + 34, gyb)],
                            PHONE, None, 0, opacity=0.10))
        refl.append(polygon([(gx0 + 56, gyb), (gx0 + 128, gyt + 40), (gx0 + 140, gyt + 40), (gx0 + 68, gyb)],
                            PHONE, None, 0, opacity=0.07))
        refl.append(path(f"M {gx0 + 14},{gyb - 8} L {gx0 + 14},{gyt + 150} Q {gx0 + 30},{gyt + 128} {gx0 + 46},{gyt + 150} "
                         f"L {gx0 + 46},{gyb - 8} Z", AMBER, None, 0, opacity=0.62))
        refl.append(circle(gx1 - 38, gyt + 116, 16, f"url(#hall-bulb-glow)", None, 0))
        refl.append(circle(gx1 - 38, gyt + 116, 6, AMBER_L, None, 0))
        zig = [(gx1 - 74, gyb - 6), (gx1 - 58, gyb - 6), (gx1 - 58, gyb - 30), (gx1 - 42, gyb - 30),
               (gx1 - 42, gyb - 54), (gx1 - 26, gyb - 54), (gx1 - 26, gyb - 78), (gx1 - 10, gyb - 78)]
        refl.append(polyline(zig, PHONE, 4, opacity=0.30))
    else:
        refl.append(polygon([(gx0 + 6, gyb), (gx0 + 80, gyt + 30), (gx0 + 108, gyt + 30), (gx0 + 34, gyb)],
                            PHONE, None, 0, opacity=0.09))
    o.append(g("".join(refl), clip_path=f"url(#{cid})"))
    gpath = f"M {x0 + 9},{yb - 9} L {x0 + 9},{ay} A {r - 9} {r - 9} 0 0 1 {x1 - 9},{ay} L {x1 - 9},{yb - 9}"
    o.append(path(gpath, "none", AMBER, 4))
    o.append(circle(cx, yt - 8, 12, AMBER, OUTLINE, 5))
    o.append(circle(cx - 26, yt + 2, 6, AMBER, OUTLINE, 4))
    o.append(circle(cx + 26, yt + 2, 6, AMBER, OUTLINE, 4))
    return g("".join(o), id=f"{uid}-hall-mirror")


def _kid(x, hy, r, skin, top, hair_style, hair_col, uid):
    o = []
    o.append(path(f"M {x - 11.5},52 L {x - 9.5},{hy + r * 0.85} Q {x},{hy + r * 0.6} {x + 9.5},{hy + r * 0.85} L {x + 11.5},52 Z",
                  top, OUTLINE, 2.2))
    o.append(path(f"M {x - 3.4},{hy + r - 1} L {x - 3.4},{hy + r + 3.4} L {x + 3.4},{hy + r + 3.4} L {x + 3.4},{hy + r - 1} Z",
                  skin, OUTLINE, 2.0))
    if hair_style == "pigtails":
        o.append(circle(x - r * 1.02, hy + r * 0.2, r * 0.3, hair_col, OUTLINE, 2.0))
        o.append(circle(x + r * 1.02, hy + r * 0.2, r * 0.3, hair_col, OUTLINE, 2.0))
    if hair_style == "curls":
        for dx, dy in [(-0.72, -0.62), (-0.36, -0.9), (0, -1.02), (0.36, -0.9), (0.72, -0.62)]:
            o.append(circle(x + dx * r, hy + dy * r, r * 0.36, hair_col, OUTLINE, 2.0))
    o.append(ellipse(x, hy, r * 0.94, r, skin, OUTLINE, 2.2))
    if hair_style == "bowl":
        o.append(path(f"M {x - r * 0.98},{hy - r * 0.08} C {x - r * 1.0},{hy - r * 1.1} {x + r * 1.0},{hy - r * 1.1} {x + r * 0.98},{hy - r * 0.08} "
                      f"C {x + r * 0.5},{hy - r * 0.52} {x - r * 0.5},{hy - r * 0.52} {x - r * 0.98},{hy - r * 0.08} Z", hair_col, OUTLINE, 2.0))
    elif hair_style == "pigtails":
        o.append(path(f"M {x - r * 0.96},{hy - r * 0.12} C {x - r * 1.02},{hy - r * 1.12} {x + r * 1.02},{hy - r * 1.12} {x + r * 0.96},{hy - r * 0.12} "
                      f"C {x + r * 0.6},{hy - r * 0.62} {x - r * 0.6},{hy - r * 0.62} {x - r * 0.96},{hy - r * 0.12} Z", hair_col, OUTLINE, 2.0))
    elif hair_style == "short":
        o.append(path(f"M {x - r * 0.95},{hy - r * 0.2} C {x - r * 0.98},{hy - r * 1.08} {x + r * 0.98},{hy - r * 1.08} {x + r * 0.95},{hy - r * 0.2} "
                      f"C {x + r * 0.74},{hy - r * 0.2} {x + r * 0.6},{hy - r * 0.56} {x + r * 0.3},{hy - r * 0.6} "
                      f"C {x - r * 0.1},{hy - r * 0.56} {x - r * 0.5},{hy - r * 0.64} {x - r * 0.95},{hy - r * 0.2} Z", hair_col, OUTLINE, 2.0))
    else:
        o.append(path(f"M {x - r * 0.8},{hy - r * 0.52} C {x - r * 0.4},{hy - r * 0.82} {x + r * 0.4},{hy - r * 0.82} {x + r * 0.8},{hy - r * 0.52} "
                      f"C {x + r * 0.3},{hy - r * 0.6} {x - r * 0.3},{hy - r * 0.6} {x - r * 0.8},{hy - r * 0.52} Z", hair_col, OUTLINE, 2.0))
    o.append(ellipse(x - r * 0.34, hy - r * 0.02, r * 0.12, r * 0.17, OUTLINE, None, 0))
    o.append(ellipse(x + r * 0.34, hy - r * 0.02, r * 0.12, r * 0.17, OUTLINE, None, 0))
    o.append(circle(x - r * 0.30, hy - r * 0.08, r * 0.05, CREAM, None, 0))
    o.append(circle(x + r * 0.38, hy - r * 0.08, r * 0.05, CREAM, None, 0))
    o.append(path(f"M {x - r * 0.42},{hy + r * 0.34} Q {x},{hy + r * 0.86} {x + r * 0.42},{hy + r * 0.34} Z", "#7A2A2C", OUTLINE, 1.8))
    o.append(path(f"M {x - r * 0.24},{hy + r * 0.52} Q {x},{hy + r * 0.66} {x + r * 0.24},{hy + r * 0.52} Z", CREAM, None, 0))
    return "".join(o)


def hall_photo(cx=510, cy=700, w=300, h=236, uid="photo", scratched=True, tilt=0.0):
    x, y = cx - w / 2, cy - h / 2
    o = []
    o.append(circle(cx, y - 13, 6, NIGHT3, OUTLINE, 4))
    o.append(line(cx, y - 9, cx - w * 0.24, y + 8, "#0C0E14", 4))
    o.append(line(cx, y - 9, cx + w * 0.24, y + 8, "#0C0E14", 4))
    o.append(rect(x, y, w, h, WOOD, rx=8, stroke=OUTLINE, sw=6))
    o.append(rect(x + 8, y + 8, w - 16, h - 16, "none", rx=5, stroke=WOOD_HI, sw=4))
    o.append(rect(x + 16, y + 16, w - 32, h - 32, "none", rx=3, stroke=AMBER, sw=4))
    px, py, pw, ph = x + 24, y + 24, w - 48, h - 48
    cid = f"{uid}-pic-clip"
    o.append(f'<defs><clipPath id="{cid}"><rect x="-50" y="-50" width="100" height="100" rx="0.8"/></clipPath></defs>')
    s = []
    s.append(rect(-50, -50, 100, 100, "#D4C19B", stroke=None, sw=None))
    s.append(rect(-50, -50, 100, 58, "#DFCEAC", stroke=None, sw=None))
    s.append(rect(-50, 8, 100, 42, "#9C886A", stroke=None, sw=None))
    s.append(line(-50, 8, 50, 8, "#7C6A50", 1.0))
    jh = "#221D2B"
    j = []
    j.append(path("M -10.5,18 C -14,30 -16.5,40 -18,50 L -11,50 L -10,26 Z", "#E7DFCF", OUTLINE, 2.0))
    j.append(path("M 10.5,18 C 14,30 16.5,40 18,50 L 11,50 L 10,26 Z", "#E7DFCF", OUTLINE, 2.0))
    j.append(path("M -11,18 L 11,18 L 16,62 L -16,62 Z", "#F2ECDE", OUTLINE, 2.2))
    j.append(path("M -11,18 L -1.5,25 L 0,34 L -14.5,26 Z", "#DCD3C0", OUTLINE, 1.5, opacity=0.8))
    j.append(rect(-3.2, 8, 6.4, 12, "#EAD5C0", OUTLINE, 2.0))
    j.append(path("M 0,-26 C 7.5,-26 12.5,-20 12.5,-10 C 12.5,2 14,16 17.5,36 L -17.5,36 C -14,16 -12.5,2 -12.5,-10 C -12.5,-20 -7.5,-26 0,-26 Z",
                  jh, OUTLINE, 2.2))
    j.append(ellipse(0, -5, 8.2, 10.0, "#ECD8C6", OUTLINE, 2.0))
    j.append(path("M -7.4,-7.4 C -6.8,-16 -1,-19 3.4,-18.2 C 7,-17.4 9.4,-14 9.8,-9.6 C 7.2,-13.6 2.8,-14.6 -0.8,-13.2 "
                  "C -3.6,-12.4 -5.8,-10.2 -7.4,-7.4 Z", jh, OUTLINE, 1.8))
    j.append(path("M -7.8,-10.8 C -10.4,-2 -10.4,8 -9,19 L -14.6,19 C -14.6,6 -13.6,-3 -11.8,-12.6 Z", jh, OUTLINE, 1.8))
    j.append(path("M 9.4,-10.8 C 11.4,-2 11.2,8 10,19 L 15.4,19 C 15.4,6 14.4,-3 12.6,-12.6 Z", jh, OUTLINE, 1.8))
    def june_eye(cx=-2.8, cy=-5.6, sc=0.95):
        e = path(f"M {cx - 4.1 * sc},{cy - 0.2 * sc} Q {cx - 1.0 * sc},{cy - 4.0 * sc} {cx + 3.0 * sc},{cy - 0.5 * sc} "
                 f"Q {cx - 0.8 * sc},{cy + 3.3 * sc} {cx - 4.1 * sc},{cy - 0.2 * sc} Z", "#FBF3E4", OUTLINE, 1.5 * sc)
        e += circle(cx - 0.5 * sc, cy - 0.3 * sc, 2.4 * sc, "#2B1A17", OUTLINE, 1.0 * sc)
        e += circle(cx - 1.1 * sc, cy - 1.0 * sc, 0.9 * sc, CREAM, None, 0)
        e += path(f"M {cx - 4.6 * sc},{cy - 0.6 * sc} Q {cx - 1.0 * sc},{cy - 4.8 * sc} {cx + 3.4 * sc},{cy - 0.8 * sc}",
                  "none", OUTLINE, 1.9 * sc)
        return e
    j.append(june_eye())
    j.append(path("M -6.9,-10.4 Q -3.8,-12.2 -0.6,-10.2", "none", jh, 1.3))
    s.append("".join(j))
    kids = [
        (-34.5, 9.5, 8.2, PHOTO_SKIN[0], "#3F7C7A", "bowl", "#2A2320"),
        (-15.0, 13.0, 7.6, PHOTO_SKIN[1], "#C96A3A", "pigtails", "#3B2A22"),
        (17.0, 12.0, 7.8, PHOTO_SKIN[2], "#D9A441", "short", "#B98A55"),
        (35.5, 10.0, 8.0, PHOTO_SKIN[3], "#55689E", "curls", "#211C22"),
    ]
    for i, (kx, khy, kr, ks, ktop, kst, khc) in enumerate(kids):
        s.append(_kid(kx, khy, kr, ks, ktop, kst, khc, f"kid{i}"))
    if scratched:
        sc = []
        cream = "#F6EEDC"
        dark = "#1B1621"
        lines = [
            ((0.8, -12.4), (8.2, 2.4), 1.8, 1.0), ((7.8, -11.2), (0.6, 3.2), 1.5, 1.1), ((2.6, -9.6), (5.8, 2.0), 1.4, 0.9),
            ((8.8, -4.2), (1.2, 5.6), 1.7, 1.0), ((-0.6, 1.4), (9.2, 7.4), 1.6, 1.2), ((0.4, 5.4), (7.6, -3.2), 1.4, 1.0),
            ((3.6, -3.4), (-1.6, 7.8), 1.5, 0.9), ((10.0, -8.4), (5.2, 5.8), 1.6, 1.0), ((2.2, -14.8), (8.4, -1.4), 1.5, 1.1),
            ((9.4, -12.8), (2.8, 9.4), 1.3, 1.1), ((11.2, -1.8), (3.8, 9.8), 1.2, 1.0), ((1.2, -13.4), (-1.0, 1.2), 1.1, 0.8),
        ]
        for (x1, y1), (x2, y2), swd, op in lines:
            sc.append(line(x1 + 0.5, y1 + 0.6, x2 + 0.5, y2 + 0.6, dark, swd * 0.9, opacity=0.8))
            sc.append(line(x1, y1, x2, y2, cream, swd, opacity=op))
        s.append("".join(sc))
        s.append(june_eye())
        s.append(path("M -6.9,-10.4 Q -3.8,-12.2 -0.6,-10.2", "none", jh, 1.3))
    s.append(rect(-50, -50, 100, 100, "none", stroke="#3A2A1A", sw=1.6, opacity=0.35))
    s.append(path("M -50,-50 H 50 V -41 Q 0,-46 -50,-41 Z", "#3A2A1A", None, 0, opacity=0.28))
    s.append(polygon([(-50, 30), (-26, -50), (-10, -50), (-50, 52)], CREAM, None, 0, opacity=0.07))
    tf = f"translate({px + pw / 2},{py + ph / 2}) scale({pw / 100.0},{ph / 100.0})"
    o.append(g(g("".join(s), clip_path=f"url(#{cid})"), id=f"{uid}-picture", transform=tf))
    o.append(rect(px, py, pw, ph, "none", rx=2, stroke=OUTLINE, sw=5))
    outer = g("".join(o), id=f"{uid}-hall-photo")
    if tilt:
        return g(outer, transform=f"rotate({tilt} {cx} {cy})")
    return outer


def coiled_cord(x0, y0, n=12, step=13, dx_total=8, uid="cord"):
    out = []
    spine = (f"M {x0},{y0} C {x0 - 10},{y0 + 40} {x0 + dx_total + 6},{y0 + n * step * 0.6} "
             f"{x0 + dx_total},{y0 + n * step + 2}")
    out.append(path(spine, "none", OUTLINE, 5))
    for i in range(n):
        yy = y0 + 6 + i * step
        xx = x0 + dx_total * (i + 1) / float(n)
        rot = 15 if i % 2 == 0 else -15
        out.append(f'<ellipse cx="{xx:.1f}" cy="{yy:.1f}" rx="15.5" ry="5.5" fill="none" '
                   f'stroke="{OUTLINE}" stroke-width="4.2" transform="rotate({rot} {xx:.1f} {yy:.1f})"/>')
    ey = y0 + n * step + 4
    ex = x0 + dx_total
    out.append(path(f"M {ex},{ey} C {ex - 4},{ey + 8} {ex - 12},{ey + 12} {ex - 14},{ey + 22}", "none", OUTLINE, 4))
    out.append(path(f"M {ex},{ey} C {ex + 3},{ey + 10} {ex + 12},{ey + 12} {ex + 14},{ey + 24}", "none", OUTLINE, 4))
    out.append(path(f"M {ex},{ey} C {ex - 1},{ey + 12} {ex + 2},{ey + 18} {ex - 2},{ey + 28}", "none", "#8A6A4A", 3))
    out.append(circle(ex - 14, ey + 22, 2.6, AMBER, None, 0))
    out.append(circle(ex + 14, ey + 24, 2.6, RED, None, 0))
    return g("".join(out), id=f"{uid}-coiled-cord")


def wall_phone(cx=764, cy=720, s=1.0, uid="phone", screen="off", screen_text=UK_NUMBER,
               cord=True, cord_n=12, cord_rot=0.0, tag=False, glow=1.0, handset=True):
    o = []
    D = []
    if screen == "on":
        D.append(rg(f"{uid}-screen-glow", [(0, "#F6D08A", 0.75), (0.5, AMBER, 0.3), (1, AMBER, 0.0)]))
        o.append(circle(12, -78, 150 * glow, f"url(#{uid}-screen-glow)", None, 0))
    if cord:
        c = coiled_cord(-72, 98, n=cord_n, step=13, dx_total=8, uid=uid)
        if cord_rot:
            c = g(c, transform=f"rotate({cord_rot} -72 98)")
        o.append(c)
    hs = rect(-92, -100, 40, 196, "#2F3849", rx=20, stroke=OUTLINE, sw=6)
    hs += rect(-89, -97, 34, 48, "#3B4659", rx=16, stroke=OUTLINE, sw=5)
    hs += rect(-89, 49, 34, 48, "#3B4659", rx=16, stroke=OUTLINE, sw=5)
    for yy in (-84, -77, -70):
        hs += line(-78, yy, -66, yy, OUTLINE, 3.5)
    for yy in (62, 69, 76):
        hs += line(-78, yy, -66, yy, OUTLINE, 3.5)
    hs += line(-55, -44, -55, 36, "#4C566B", 4)
    hs += path("M -84,-46 C -90,-20 -90,16 -84,44", "none", "#485368", 4, opacity=0.8)
    o.append(g(hs, id=f"{uid}-handset"))
    o.append(rect(-58, -40, 14, 14, NIGHT3, rx=3, stroke=OUTLINE, sw=4))
    o.append(rect(-58, 26, 14, 14, NIGHT3, rx=3, stroke=OUTLINE, sw=4))
    body = rect(-50, -118, 124, 236, "#283040", rx=13, stroke=OUTLINE, sw=6)
    body += path("M -44,-105 L -44,105 C -44,110 -40,112 -36,112 L -24,112 L -24,-112 L -36,-112 C -40,-112 -44,-110 -44,-105 Z",
                 "#1C2432", None, 0)
    body += path("M -50,-118 L 74,-118 L 74,-104 L -50,-104 Z", "#343E51", None, 0)
    body += line(-38, 88, 52, 88, "#141A26", 4)
    body += line(-38, 96, 52, 96, "#141A26", 4)
    body += line(-38, 104, 52, 104, "#141A26", 4)
    o.append(g(body, id=f"{uid}-body"))
    o.append(rect(-38, -108, 100, 60, "#0C1218", rx=7, stroke=OUTLINE, sw=5))
    o.append(text(12, -95, "CALLER ID", size=8.5, fill="#3F6370", weight=800, ls=1.4))
    if screen == "on":
        o.append(rect(-33, -90, 90, 37, "#F7E8C6", rx=4, stroke=OUTLINE, sw=3))
        o.append(text(12, -65, screen_text, size=15.5, fill="#1B140E", weight=800))
        o.append(g(path("M -27,-80 L -22,-84 L -22,-76 Z", "#B5332E", None, 0), id=f"{uid}-lcd-icon"))
    elif screen == "dim":
        o.append(rect(-33, -90, 90, 37, "#122029", rx=4, stroke=OUTLINE, sw=3))
        o.append(text(12, -65, "--:--", size=19, fill="#3F6370", weight=800))
    else:
        o.append(rect(-33, -90, 90, 37, "#0A1016", rx=4, stroke="#1D2A33", sw=3))
        o.append(text(12, -65, "- - -", size=19, fill="#243B44", weight=800))
    keys = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "*", "0", "#"]
    for i, k in enumerate(keys):
        kx = -8 + (i % 3) * 29
        ky = -30 + (i // 3) * 27
        o.append(rect(kx - 13, ky - 10.5, 26, 21, "#333C4E", rx=5, stroke=OUTLINE, sw=4))
        o.append(text(kx, ky + 5, k, size=13.5, fill=TEAL_L, weight=800))
    o.append(g(rect(20, -44, 44, 11, AMBER, rx=3, stroke=OUTLINE, sw=3) +
               text(42, -35.5, "HALL 1", size=7.5, fill="#2A1B10", font="Anton"),
               id=f"{uid}-plate"))
    res = g(f"<defs>{''.join(D)}</defs>" + "".join(o), id=f"{uid}-wall-phone",
            transform=f"translate({cx + 9 * s},{cy}) scale({s})")
    if tag:
        t = (f'<g transform="translate(-28, 70) rotate(-8)">' +
             rect(-46, -16, 92, 32, CREAM, rx=14, stroke=OUTLINE, sw=4) +
             text(0, 6, "LINE CUT", size=16, fill=RED, weight=800) + '</g>')
        res = g(res + g(t, transform=f"translate({cx + 9 * s},{cy}) scale({s})"), id=f"{uid}-wall-phone-tagged")
    return res


def attic_stairs(uid="stairs", door_open=True, gap_glow=True):
    o = []
    o.append(polygon([(880, 1432), (1080, 700), (1080, 1432)], "#141B26", None, 0, opacity=0.82))
    n, run, rise, x0, yb = 8, 28, 94, 836, 1432
    steps = []
    for i in range(n):
        sx = x0 + run * i
        sy = yb - rise * (i + 1)
        steps.append(rect(sx, sy, run, rise, "#2B2F39", stroke=OUTLINE, sw=6))
        steps.append(rect(sx, sy, run, 13, "#414859", stroke=OUTLINE, sw=5))
        steps.append(rect(sx + 5, sy + 13, 5, rise - 13, "#1B202C", stroke=None, sw=None))
    steps.append(rect(1032, 680, 48, 94, "#2B2F39", stroke=OUTLINE, sw=6))
    steps.append(rect(1032, 680, 48, 13, "#414859", stroke=OUTLINE, sw=5))
    o.append(g("".join(steps), id=f"{uid}-steps"))
    o.append(rect(862, 362, 208, 318, WOOD_D, rx=4, stroke=OUTLINE, sw=6))
    o.append(rect(880, 380, 172, 300, "#07080D", stroke=OUTLINE, sw=5))
    if gap_glow:
        o.append(circle(920, 420, 70, "url(#hall-gap-glow)", None, 0))
    if door_open:
        leaf = polygon([(1052, 380), (986, 402), (986, 668), (1052, 680)], "#4E3727", OUTLINE, 6)
        leaf += line(1002, 420, 1038, 408, "#2E1F15", 5)
        leaf += line(1002, 648, 1038, 658, "#2E1F15", 5)
        leaf += rect(1010, 438, 24, 84, "none", rx=4, stroke="#2E1F15", sw=4)
        leaf += rect(1010, 542, 24, 92, "none", rx=4, stroke="#2E1F15", sw=4)
        leaf += circle(998, 532, 7, AMBER, OUTLINE, 4)
        o.append(g(leaf, id=f"{uid}-attic-door-leaf"))
        o.append(path("M 880,380 L 900,380 L 900,680 L 880,680 Z", "#030407", None, 0, opacity=0.55))
    else:
        o.append(rect(880, 380, 172, 300, "#4E3727", stroke=OUTLINE, sw=6))
    return g("".join(o), id=f"{uid}-attic-stairs")


def hall_wall_and_floor(uid="hall"):
    o = []
    o.append(rect(0, 0, 1080, 236, NIGHT0, stroke=None, sw=None))
    o.append(polygon([(0, 0), (1080, 0), (1080, 60), (0, 100)], "#0A0C12", None, 0, opacity=0.8))
    o.append(rect(0, 214, 1080, 26, "#242A3A", stroke=OUTLINE, sw=6))
    o.append(rect(0, 240, 1080, 1192, WALL, stroke=None, sw=None))
    o.append(rect(0, 240, 1080, 1192, f"url(#{uid}-diamond)", stroke=None, sw=None, opacity=0.34))
    o.append(polygon([(0, 240), (1080, 240), (1080, 344), (0, 300)], WALL_DARK, None, 0, opacity=0.5))
    o.append(polygon([(650, 1432), (650, 1210), (1080, 760), (1080, 1432)], WALL_DARK, None, 0, opacity=0.34))
    o.append(circle(150, 980, 360, f"url(#{uid}-door-wash)", None, 0))
    o.append(circle(800, 384, 300, f"url(#{uid}-bulb-glow)", None, 0, opacity=0.85))
    o.append(rect(0, 1180, 1080, 30, "#335A5C", stroke=OUTLINE, sw=6))
    o.append(rect(0, 1210, 1080, 192, "#2C5052", stroke=None, sw=None))
    o.append(rect(0, 1210, 1080, 24, WALL_DARK, stroke=None, sw=None, opacity=0.32))
    for gx in range(54, 1080, 108):
        o.append(line(gx, 1220, gx, 1400, "#1B383A", 5, cap="butt"))
        o.append(line(gx + 9, 1228, gx + 9, 1394, "#4E7C7D", 3, cap="butt", opacity=0.55))
    o.append(rect(0, 1398, 1080, 34, "#1B2430", stroke=OUTLINE, sw=6))
    o.append(f'<defs><clipPath id="{uid}-floor-clip"><rect x="0" y="1432" width="1080" height="488"/></clipPath></defs>')
    planks = []
    ks = list(range(-7, 8))
    for i in range(len(ks) - 1):
        k1, k2 = ks[i], ks[i + 1]
        t1, t2 = 540 + k1 * 92, 540 + k2 * 92
        b1, b2 = 540 + k1 * 174, 540 + k2 * 174
        fill = "#1B202E" if i % 2 == 0 else "#1F2536"
        planks.append(polygon([(t1, 1432), (t2, 1432), (b2, 1920), (b1, 1920)], fill, None, 0))
        planks.append(line(t1, 1432, b1, 1920, OUTLINE, 5, cap="butt"))
    o.append(g("".join(planks), clip_path=f"url(#{uid}-floor-clip)"))
    o.append(rect(0, 1432, 1080, 488, "none", stroke=OUTLINE, sw=6))
    rug = polygon([(318, 1566), (762, 1566), (866, 1904), (206, 1904)], "#6A2A29", OUTLINE, 6)
    rug += polygon([(346, 1584), (734, 1584), (822, 1886), (252, 1886)], "none", "#A8544A", 5)
    for (ry, rw, rh) in [(1638, 22, 26), (1694, 30, 36), (1766, 42, 50), (1854, 58, 68)]:
        rug += polygon([(540, ry - rh), (540 + rw, ry), (540, ry + rh), (540 - rw, ry)], "#8E3B36", "#C77A5A", 4)
        rug += polygon([(540, ry - rh * 0.42), (540 + rw * 0.42, ry), (540, ry + rh * 0.42), (540 - rw * 0.42, ry)],
                       "#C77A5A", None, 0, opacity=0.65)
    for tx in range(222, 860, 26):
        rug += line(tx, 1904, tx + (tx - 540) * 0.03, 1922, CREAM, 4, opacity=0.8)
    o.append(g(rug, id=f"{uid}-runner-rug"))
    o.append(polygon([(34, 1432), (232, 1432), (690, 1806), (138, 1920)], f"url(#{uid}-floor-light)", None, 0))
    return "".join(o)


def doorway(uid="hall"):
    o = []
    o.append(rect(14, 448, 250, 986, "#3B2B22", rx=5, stroke=OUTLINE, sw=6))
    o.append(rect(24, 458, 230, 976, "none", rx=3, stroke=WOOD_HI, sw=4))
    o.append(f'<defs><clipPath id="{uid}-door-clip"><rect x="38" y="472" width="202" height="960"/></clipPath></defs>')
    inner = [rect(38, 472, 202, 960, f"url(#{uid}-door-glow)", stroke=None, sw=None)]
    fridge = rect(150, 648, 86, 520, "#F2E3C4", rx=6, stroke=OUTLINE, sw=5)
    fridge += line(153, 812, 235, 812, OUTLINE, 5)
    fridge += rect(156, 704, 9, 58, "#B49B70", rx=4, stroke=OUTLINE, sw=4)
    fridge += rect(156, 858, 9, 78, "#B49B70", rx=4, stroke=OUTLINE, sw=4)
    fridge += circle(214, 742, 9, RED, OUTLINE, 4)
    fridge += circle(205, 786, 8, YELLOW, OUTLINE, 4)
    fridge += g(rect(-23, -28, 46, 58, CREAM, rx=3, stroke=OUTLINE, sw=4) +
                circle(0, -24, 7, RED, OUTLINE, 3.5) +
                text(0, 2, "RULE", size=15, fill="#2A1B12", font="Anton") +
                line(-15, 12, 15, 12, "#8A6A4A", 3.5) + line(-15, 20, 9, 20, "#8A6A4A", 3.5),
                transform="translate(197, 916) rotate(-5)")
    inner.append(fridge)
    inner.append(polygon([(38, 1180), (112, 1180), (112, 1432), (38, 1432)], "#8F4B27", OUTLINE, 5))
    inner.append(rect(58, 1126, 34, 56, "#D98B3F", rx=7, stroke=OUTLINE, sw=5))
    inner.append(rect(67, 1100, 16, 28, "#D98B3F", rx=5, stroke=OUTLINE, sw=5))
    inner.append(circle(118, 520, 70, "#FFF1C9", None, 0, opacity=0.55))
    o.append(g("".join(inner), clip_path=f"url(#{uid}-door-clip)"))
    o.append(rect(38, 472, 202, 960, "none", stroke=OUTLINE, sw=6))
    o.append(rect(30, 1424, 218, 16, "#2B2F39", stroke=OUTLINE, sw=5))
    o.append(polygon([(264, 470), (322, 510), (322, 1432), (264, 1432)], AMBER, None, 0, opacity=0.10))
    return g("".join(o), id=f"{uid}-kitchen-doorway")


def bare_bulb(x=800, y=384, uid="bulb"):
    o = []
    o.append(circle(x, y, 250, "url(#hall-bulb-glow)", None, 0))
    o.append(line(x, 236, x, y - 56, OUTLINE, 6))
    o.append(rect(x - 15, y - 58, 30, 26, NIGHT3, rx=3, stroke=OUTLINE, sw=6))
    o.append(ellipse(x, y, 26, 32, AMBER_L, OUTLINE, 6))
    o.append(path(f"M {x - 12},{y + 6} Q {x},{y - 12} {x + 12},{y + 6}", "none", AMBER, 4))
    o.append(path(f"M {x - 15},{y - 12} Q {x - 8},{y - 24} {x + 4},{y - 25}", "none", "#FFF4D6", 4.5, opacity=0.85))
    for dx, dy, r, op in [(-120, 70, 3, 0.5), (-70, 150, 2.4, 0.4), (95, 100, 3.2, 0.45), (140, 190, 2.4, 0.35),
                          (-150, 210, 2.6, 0.3), (40, 200, 2.2, 0.4), (-30, 60, 2, 0.4)]:
        o.append(circle(x + dx, y + dy, r, AMBER_L, None, 0, opacity=op))
    return g("".join(o), id=f"{uid}-bare-bulb")


def hall_background(uid="hall", bulb=True, tags=False):
    parts = []
    parts.append(hall_defs(uid))
    parts.append(g(hall_wall_and_floor(uid), id=f"{uid}-wall-floor"))
    parts.append(doorway(uid))
    parts.append(attic_stairs(f"{uid}-stairs", door_open=True))
    parts.append(small_frame(574, 428, w=128, h=150, uid=f"{uid}-sf1", tilt=2.5, variant=0))
    parts.append(wall_clock(340, 430, r=78, uid=f"{uid}-clock"))
    parts.append(g(circle(760, 720, 250, "url(#hall-bulb-glow)", None, 0, opacity=0.55), id=f"{uid}-phone-ambient"))
    parts.append(wall_phone(764, 722, 0.98, uid=f"{uid}-phone", screen="dim", cord=True, cord_n=12))
    parts.append(hall_photo(510, 700, 300, 236, uid=f"{uid}-photo"))
    parts.append(hall_mirror(440, 1016, 270, 318, uid=f"{uid}-mirror", mood="hall"))
    if bulb:
        parts.append(bare_bulb(800, 384, uid=f"{uid}-bulb"))
    parts.append(rect(0, 0, 1080, 1920, f"url(#{uid}-vignette)", stroke=None, sw=None, id=f"{uid}-vignette-layer"))
    return "".join(parts)
