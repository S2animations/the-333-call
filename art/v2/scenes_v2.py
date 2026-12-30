"""Scenes for THE 3:33 CALL v2 — clean cinematic flat illustration, one consistent world.

Every builder returns the inner SVG for a 1080x1920 frame. The top tag is baked in.
"""
import math

from vlib import *  # noqa: F401,F403
from chars import *  # noqa: F401,F403
from chars import _handset, _eye  # noqa: E402

HAND = "Bradley Hand"
CW, CH = 300, 384


# ===========================================================================
#  CARDS (fridge notes)
# ===========================================================================

def magnet_svg(cx, cy, r=24):
    o = circle(cx + 3, cy + 5, r * 1.12, "#02050A", None, 0, opacity=0.35)
    o += circle(cx, cy, r, "url(#mg-red)", "#6E1A17", 2.2)
    o += circle(cx, cy, r * 0.64, "none", "#8E2622", 2.4, opacity=0.8)
    o += path("M %s,%s Q %s,%s %s,%s" % (cx - r * 0.55, cy - r * 0.12, cx - r * 0.36, cy - r * 0.58,
                                         cx + r * 0.12, cy - r * 0.62), "none", "#F2A69E", max(2, r * 0.16), opacity=0.85)
    return o


MG_DEF = defs(grad_lin("mg-red", [(0, "#E0503F"), (0.55, "#C2382F"), (1, "#8E2420")]))


def card1_body(uid="c1"):
    """Rule 1 card, local top-left 0,0, 300x384."""
    d = defs(grad_lin(uid + "-pap", [(0, "#FAF2DF"), (0.55, "#F4E7CE"), (1, "#E9D8B6")]))
    red, ink = "#B5332E", "#1E2637"
    o = [d, rect(0, 0, CW, CH, "url(#%s-pap)" % uid, rx=12, stroke="#B7A27C", sw=2),
         rect(8, 8, CW - 16, CH - 16, "none", rx=8, stroke="#D9C6A2", sw=2),
         rect(0, 0, CW, 10, "#C2382F", rx=5, stroke=None, sw=None, opacity=0.85)]
    o.append(text(CW / 2, 64, "HOUSE RULES", size=30, fill=red, font=HAND, weight=700, ls=1.4))
    o.append(path("M 56,76 Q 150,70 244,76", "none", red, 3.4, opacity=0.9))
    o.append(text(CW / 2, 142, "NEVER", size=54, fill=ink, font=HAND, weight=700, ls=1.2))
    o.append(text(CW / 2, 200, "ANSWER", size=54, fill=ink, font=HAND, weight=700, ls=1.0))
    o.append(text(CW / 2, 254, "THE LANDLINE.", size=33, fill=ink, font=HAND, weight=700, ls=0.4))
    o.append(path("M 42,274 Q 150,268 258,274", "none", ink, 3.2, opacity=0.75))
    dood = rect(-17, -25, 34, 50, "none", rx=7, stroke=ink, sw=3.4)
    dood += line(-7, -16, 7, -16, ink, 3) + line(-5, 19, 5, 19, ink, 3)
    o.append(g(dood, transform="translate(150, 326) rotate(-10)"))
    o.append(path("M 120,300 L 182,352", "none", red, 5))
    return "".join(o)


def card2_body(uid="c2"):
    """Rule 2 card, local top-left 0,0, 300x384."""
    d = defs(grad_lin(uid + "-pap", [(0, "#FAF2DF"), (0.55, "#F4E7CE"), (1, "#E9D8B6")]),
             grad_lin(uid + "-red", [(0, "#D24A3E"), (1, "#A72923")]))
    ink = "#1E2637"
    o = [d, rect(0, 0, CW, CH, "url(#%s-pap)" % uid, rx=12, stroke="#B7A27C", sw=2),
         rect(8, 8, CW - 16, CH - 16, "none", rx=8, stroke="#D9C6A2", sw=2),
         rect(72, 26, 156, 48, "url(#%s-red)" % uid, rx=24, stroke=None, sw=None),
         text(CW / 2, 60, "RULE #2", size=28, fill=CREAM, font="Anton", ls=1.6)]
    o.append(text(CW / 2, 158, "ANSWER IT.", size=46, fill=ink, font=HAND, weight=700, ls=0.8))
    o.append(text(CW / 2, 220, "LET HER OUT.", size=42, fill=ink, font=HAND, weight=700, ls=0.4))
    o.append(path("M 46,242 Q 150,236 254,242", "none", ink, 3.2, opacity=0.75))
    door = rect(-22, -32, 44, 64, "none", rx=3, stroke=ink, sw=3.4)
    door += polygon([(22, -32), (44, -24), (44, 24), (22, 32)], "none", ink, 3.4)
    door += circle(30, 0, 3, ink, None, 0)
    o.append(g(door, transform="translate(134, 314)"))
    o.append(path("M 184,314 L 234,314 M 222,302 L 235,314 L 222,326", "none", "#B5332E", 5))
    return "".join(o)


def place_card(body, cx, cy, s=1.0, rot=0.0, magnet=False, uid=None):
    inner = rect(10, 14, CW, CH, "#02050A", rx=14, stroke=None, sw=None, opacity=0.36)
    inner += g(body, transform="translate(%s,%s)" % (-CW / 2, -CH / 2))
    if magnet:
        inner += magnet_svg(0, -CH / 2 + 12, 25)
    tf = "translate(%s,%s) rotate(%s) scale(%s)" % (cx, cy, rot, s)
    return g(MG_DEF + inner, transform=tf, id=uid) if uid else g(MG_DEF + inner, transform=tf)


# ===========================================================================
#  PHONE PROP
# ===========================================================================

def phone_prop(uid, x, y, s=1.0, screen="dim", ring=False, cut=True, rot=0.0):
    """Old wall phone. Local body: x -150..150, y -190..220. Handset on cradle, LCD, keypad, cord."""
    d = [grad_lin(uid + "-body", [(0, "#44566C"), (0.45, "#2D3B4F"), (1, "#161E2C")]),
         grad_lin(uid + "-hs", [(0, "#56667E"), (0.5, "#2E394C"), (1, "#121824")]),
         grad_lin(uid + "-lcd", [(0, "#FCF3DA"), (0.55, "#F4E3BC"), (1, "#E5CC9B")]),
         grad_lin(uid + "-key", [(0, "#3B4A60"), (1, "#222D3E")]),
         grad_rad(uid + "-ring", [(0, "#FF8A76", 0.85), (0.45, "#EE594C", 0.35), (1, "#EE594C", 0)])]
    o = [defs(*d)]
    # cast shadow
    o.append(rect(-140 + 16, -180 + 22, 300, 410, "#000000", rx=30, stroke=None, sw=None, opacity=0.35))
    # body
    o.append(rect(-150, -190, 300, 410, "url(#%s-body)" % uid, rx=28, stroke="#090E16", sw=2.8))
    o.append(rect(-146, -184, 292, 46, "#FFFFFF", rx=24, stroke=None, sw=None, opacity=0.05))
    o.append(path("M -146,-170 L -146,196", "none", "#9FB6C8", 3, opacity=0.35))
    o.append(path("M 146,-170 L 146,196", "none", "#05080E", 4, opacity=0.5))
    # LCD
    lx, ly, lw, lh = -98, -76, 196, 70
    o.append(rect(lx - 7, ly - 7, lw + 14, lh + 14, "#0A111A", rx=12, stroke="#03070C", sw=2.4))
    if screen == "on":
        o.append(rect(lx, ly, lw, lh, "url(#%s-lcd)" % uid, rx=7, stroke=None, sw=None))
        o.append(text(lx + 12, ly + 24, "CALLER ID", size=11, fill="#3F6370", weight=800, anchor="start", ls=2.4))
        o.append(circle(lx + 18, ly + 46, 4, RED, None, 0))
        o.append(text(lx + 106, ly + 52, "07700 900 123", size=19, fill="#1B140E", weight=800))
    elif screen == "dim":
        o.append(rect(lx, ly, lw, lh, "#14232E", rx=7, stroke=None, sw=None))
        o.append(text(lx + lw / 2, ly + 46, "--:--", size=34, fill="#2F4A56", weight=800, ls=3))
    else:
        o.append(rect(lx, ly, lw, lh, "#0B1119", rx=7, stroke=None, sw=None))
    # RING lamp
    if ring:
        o.append(circle(125, -52, 74, "url(#%s-ring)" % uid, None, 0))
        o.append(circle(125, -52, 9, "#FF7A66", "#7A1F1A", 1.8))
        o.append(circle(125, -52, 3.5, "#FFE1DA", None, 0))
    else:
        o.append(circle(125, -52, 8, "#3A1E1D", "#0A0F16", 1.8))
    # keypad 3 x 4
    for r in range(4):
        for c in range(3):
            kx = -84 + c * 84 - 31
            ky = 14 + r * 46
            o.append(rect(kx, ky, 62, 34, "url(#%s-key)" % uid, rx=9, stroke="#0A1018", sw=1.8))
            o.append(line(kx + 10, ky + 5, kx + 52, ky + 5, "#7386A0", 2, opacity=0.35))
    # handset on cradle
    o.append(ellipse(-110, -150, 35, 39, "url(#%s-hs)" % uid, "#070B12", 2.6, transform="rotate(-8 -110 -150)"))
    o.append(ellipse(110, -150, 35, 39, "url(#%s-hs)" % uid, "#070B12", 2.6, transform="rotate(8 110 -150)"))
    o.append(rect(-110, -178, 220, 56, "url(#%s-hs)" % uid, rx=26, stroke="#070B12", sw=2.6))
    o.append(path("M -84,-168 L 84,-168", "none", "#8FA2BC", 3.6, opacity=0.5))
    o.append(ellipse(-110, -150, 22, 26, "#1B2333", "#070B12", 2, transform="rotate(-8 -110 -150)"))
    o.append(ellipse(110, -150, 22, 26, "#1B2333", "#070B12", 2, transform="rotate(8 110 -150)"))
    for sgn in (-1, 1):
        for dx, dy in [(-8, -10), (0, -12), (8, -10), (-6, 2), (6, 2), (0, 10)]:
            o.append(circle(sgn * 110 + dx, -150 + dy, 2.2, "#070B12", None, 0, opacity=0.85))
    # coiled cord hanging from bottom-left; cut end
    if cut:
        cord = "M -92,218 C -128,250 -76,280 -110,312 C -142,342 -88,372 -120,404 C -150,434 -100,462 -124,494"
        o.append(path(cord, "none", "#0A1018", 15))
        o.append(path(cord, "none", "#3A4860", 4, opacity=0.9, stroke_dasharray="2 12"))
        for dx, dy in [(-6, 2), (2, 0), (8, -4)]:
            o.append(path("M -124,494 C %s,%s %s,%s %s,%s" % (-124 + dx * 2, 494 + dy + 12, -124 + dx * 3, 494 + 22,
                                                             -124 + dx * 3.4, 494 + 30), "none", "#3A4860", 3))
        o.append(ellipse(-124, 494, 9, 5, "#0A1018", None, 0))
    return g("".join(o), transform="translate(%s,%s) rotate(%s) scale(%s)" % (x, y, rot, s))


# ===========================================================================
#  KITCHEN / FRIDGE
# ===========================================================================

def _fridge_door(uid, x0, y0, x1, y1, seam=None, handles=True, magnets=True):
    """Brushed slate fridge door lit by warm hall light from the left."""
    d = [grad_lin(uid + "-fr", [(0, "#4E606A"), (0.42, "#36474F"), (1, "#1D2931")]),
         grad_lin(uid + "-sheen", [(0, "#FFFFFF", 0.10), (0.35, "#FFFFFF", 0.02), (1, "#FFFFFF", 0)])]
    o = [defs(*d), rect(x0, y0, x1 - x0, y1 - y0, "url(#%s-fr)" % uid, rx=24, stroke="#05090F", sw=3),
         rect(x0 + 26, y0 + 22, (x1 - x0) * 0.11, y1 - y0 - 44, "url(#%s-sheen)" % uid, rx=18, stroke=None, sw=None),
         path("M %s,%s L %s,%s" % (x0 + 2, y0 + 24, x0 + 2, y1 - 24), "none", AMBER_L, 8, opacity=0.4),
         line(x0 + 24, y0 + 2, x1 - 24, y0 + 2, "#A7BEC9", 3.2, opacity=0.35)]
    if seam:
        o += [line(x0 + 12, seam, x1 - 12, seam, "#0A1018", 4, opacity=0.9),
              line(x0 + 12, seam + 6, x1 - 12, seam + 6, "#7E96A3", 2, opacity=0.3)]
    if handles:
        hx = x0 + 28
        for hy, hh in [(y0 + 160, 190), (y0 + (seam - y0 if seam else 520) + 80, 250)]:
            o.append(rect(hx, hy, 18, hh, "#111923", rx=9, stroke=None, sw=None))
            o.append(rect(hx + 6, hy + 8, 4, hh - 16, "#75899A", rx=2, stroke=None, sw=None, opacity=0.5))
    if magnets:
        mx, my = x1 - 96, y0 + 220
        o.append(circle(mx, my, 23, YELLOW, "#7A5A10", 2.2) + circle(mx, my, 8, "#C9971B", None, 0))
        o.append(g(rect(-21, -21, 42, 42, BLUE, rx=7, stroke="#23346E", sw=2.2),
                   transform="translate(%s,%s) rotate(-8)" % (mx - 286, my + 36)))
        o.append(g(rect(-46, -54, 92, 108, "#EFE4CC", rx=5, stroke="#B9AA8A", sw=1.8) +
                   "".join(line(-32, -30 + i * 18, 30, -30 + i * 18, "#9AA3A8", 4) for i in range(4)),
                   transform="translate(%s,%s) rotate(3)" % (mx - 160, my + 110)))
    return "".join(o)


def k_wide():
    uid = "kw"
    d = [grad_lin(uid + "-bg", [(0, "#111C2B"), (0.55, "#0A111D"), (1, "#05080E")]),
         grad_lin(uid + "-fl", [(0, "#0C1824"), (1, "#04080E")]),
         grad_lin(uid + "-cab", [(0, "#1B2839"), (1, "#0F1724")]),
         grad_rad(uid + "-warm", [(0, AMBER_L, 0.55), (0.4, AMBER, 0.22), (1, AMBER, 0)])]
    o = [defs(*d), rect(0, 0, 1080, 1920, "url(#%s-bg)" % uid, stroke=None, sw=None)]
    # hall doorway on the left with warm light
    o.append(rect(0, 300, 96, 1260, "#04070C", stroke=None, sw=None))
    o.append(rect(82, 340, 14, 1180, AMBER_L, stroke=None, sw=None, opacity=0.92))
    o.append(rect(0, 320, 70, 1220, "url(#%s-warm)" % uid, stroke=None, sw=None, opacity=0.7))
    o.append(polygon([(96, 420), (96, 700), (660, 980), (660, 700)], AMBER_L, None, 0, opacity=0.07))
    # wall cabinets
    o.append(rect(150, 330, 320, 360, "url(#%s-cab)" % uid, rx=10, stroke="#060B12", sw=2.5))
    o.append(line(310, 330, 310, 690, "#060B12", 2.5, opacity=0.8))
    o.append(rect(282, 480, 8, 60, "#5B6B7C", rx=4, stroke=None, sw=None))
    o.append(rect(330, 480, 8, 60, "#5B6B7C", rx=4, stroke=None, sw=None))
    o.append(line(150, 332, 470, 332, AMBER_L, 3, opacity=0.25))
    # counter + base cabinets + kettle
    o.append(rect(0, 1150, 520, 36, "#3E4C5C", rx=4, stroke="#060B12", sw=2.5))
    o.append(rect(0, 1186, 500, 430, "url(#%s-cab)" % uid, stroke="#060B12", sw=2.5))
    o.append(line(0, 1320, 500, 1320, "#060B12", 2.5, opacity=0.7))
    o.append(line(0, 1470, 500, 1470, "#060B12", 2.5, opacity=0.6))
    o.append(rect(200, 1240, 84, 10, "#586878", rx=5, stroke=None, sw=None))
    o.append(path("M 150,1150 C 140,1090 160,1062 196,1062 C 232,1062 252,1090 242,1150 Z", "#141E2C", "#070C13", 2.5))
    o.append(path("M 150,1096 C 128,1098 128,1130 150,1134", "none", "#141E2C", 10))
    o.append(path("M 244,1080 C 258,1088 258,1110 244,1118", "none", "#141E2C", 9))
    o.append(path("M 162,1074 C 168,1060 180,1054 196,1054", "none", AMBER_L, 5, opacity=0.5))
    # floor + reflections
    o.append(rect(0, 1600, 1080, 320, "url(#%s-fl)" % uid, stroke=None, sw=None))
    o.append(line(0, 1600, 1080, 1600, "#03060A", 3, opacity=0.8))
    o.append(ellipse(90, 1720, 260, 60, AMBER, None, 0, opacity=0.10))
    o.append(ellipse(790, 1640, 250, 32, "#000000", None, 0, opacity=0.5))
    # fridge
    o.append(_fridge_door(uid + "-fr", 566, 392, 958, 1628, seam=852, magnets=False))
    o.append(circle(862, 930, 20, YELLOW, "#7A5A10", 2) + circle(862, 930, 7, "#C9971B", None, 0))
    o.append(g(rect(-20, -20, 40, 40, BLUE, rx=7, stroke="#23346E", sw=2), transform="translate(650,950) rotate(-8)"))
    o.append(g(rect(-46, -54, 92, 108, "#EFE4CC", rx=4, stroke="#B9AA8A", sw=1.6) +
               "".join(line(-32, -30 + i * 18, 30, -30 + i * 18, "#9AA3A8", 4) for i in range(4)),
               transform="translate(790, 1010) rotate(3)"))
    o.append(halo(uid + "-chl", 785, 640, 250, AMBER_L, 0.34))
    o.append(place_card(card1_body(uid + "-c1"), 785, 648, s=0.74, rot=-3, magnet=True))
    o.append(halo(uid + "-hl", 60, 900, 440, AMBER_L, 0.28))
    o.append(rect(620, 1640, 290, 110, "#3C4E58", rx=20, stroke=None, sw=None, opacity=0.10))
    o.append(vignette(uid, 0.66, 0.46, 0.84))
    o.append(tag_top(1, uid=uid + "-tag"))
    return "".join(o)


def k_fridge():
    uid = "kf"
    d = [grad_lin(uid + "-bg", [(0, "#162230"), (1, "#070C13")])]
    o = [defs(*d), rect(0, 0, 1080, 1920, "url(#%s-bg)" % uid, stroke=None, sw=None)]
    o.append(rect(0, 260, 620, 1180, "#0A1019", stroke=None, sw=None, opacity=0.55))
    o.append(rect(0, 300, 58, 1320, "url(#%s-beam)" % uid if False else AMBER_L, stroke=None, sw=None, opacity=0.85))
    o.append(halo(uid + "-hl", 30, 900, 520, AMBER, 0.36))
    o.append(_fridge_door(uid + "-fr", 86, 170, 1010, 1920, seam=1020))
    o.append(halo(uid + "-chl", 620, 760, 470, AMBER_L, 0.32))
    o.append(place_card(card1_body(uid + "-c1"), 620, 770, s=1.42, rot=-2.2, magnet=True))
    o.append(vignette(uid, 0.6, 0.46, 0.84))
    o.append(tag_top(1, uid=uid + "-tag"))
    return "".join(o)


def card1_cu():
    uid = "c1c"
    d = [grad_lin(uid + "-bg", [(0, "#33444F"), (0.45, "#1E2B36"), (1, "#0B121A")]),
         lg(uid + "-band", [(0, "#FFFFFF", 0.08), (0.4, "#FFFFFF", 0.01), (1, "#FFFFFF", 0)]),
         lg(uid + "-band2", [(0, "#FFE0AE", 0.20), (0.5, "#FFE0AE", 0.03), (1, "#FFE0AE", 0)])]
    o = [defs(*d), rect(0, 0, 1080, 1920, "url(#%s-bg)" % uid, stroke=None, sw=None)]
    o.append(polygon([(0, 300), (940, 0), (1080, 0), (0, 620)], "url(#%s-band)" % uid, None, 0))
    o.append(polygon([(0, 1400), (1080, 940), (1080, 1240), (0, 1760)], "url(#%s-band2)" % uid, None, 0))
    o.append(halo(uid + "-hl", 480, 900, 680, AMBER_L, 0.30))
    o.append(place_card(card1_body(uid + "-c1"), 540, 905, s=2.3, rot=-1.4, magnet=True))
    o.append(vignette(uid, 0.6, 0.47, 0.86))
    o.append(tag_top(1, uid=uid + "-tag"))
    return "".join(o)


# ===========================================================================
#  HALL / PHONE / CLOCK
# ===========================================================================

def hall_back():
    uid = "hb"
    o = [teal_wall(uid, pat_op=0.13, wainscot=1356),
         halo(uid + "-warm", 60, 430, 460, AMBER, 0.30), halo(uid + "-cool", 880, 300, 500, GLOW, 0.14)]
    o.append(rect(0, 0, 1080, 300, "#04070C", stroke=None, sw=None, opacity=0.30))
    # small frame on the wall left of the phone
    o.append(rect(494, 520, 112, 142, "#2E2118", rx=4, stroke="#0B0F16", sw=2.5))
    o.append(rect(506, 532, 88, 118, "#B9A88A", rx=2, stroke=None, sw=None, opacity=0.8))
    o.append(ellipse(550, 592, 24, 26, "#8E7A60", None, 0, opacity=0.6))
    # wall phone
    o.append(phone_prop(uid + "-ph", 790, 650, s=0.98, screen="dim", cut=True))
    o.append(halo(uid + "-phg", 790, 660, 280, GLOW, 0.12))
    # sitter from behind, holding her glowing phone
    o.append(ellipse(330, 1690, 330, 44, "#02050A", None, 0, opacity=0.5))
    o.append(g(sitter_back(uid + "-sb"), transform="translate(322, 1000) scale(1.72)"))
    o.append(rect(0, 1640, 1080, 280, "#04070C", stroke=None, sw=None, opacity=0.35))
    o.append(vignette(uid, 0.6, 0.46, 0.84))
    o.append(tag_top(1, uid=uid + "-tag"))
    return "".join(o)


def hall_phone():
    uid = "hp"
    o = [teal_wall(uid, pat_op=0.13, wainscot=1440),
         halo(uid + "-warm", 140, 420, 520, AMBER, 0.24), halo(uid + "-cool", 760, 380, 460, GLOW, 0.10)]
    o.append(ellipse(566, 1330, 360, 50, "#02050A", None, 0, opacity=0.4))
    o.append(phone_prop(uid + "-ph", 536, 760, s=1.9, screen="dim", cut=True))
    o.append(halo(uid + "-lcd", 536, 760, 300, GLOW, 0.14))
    o.append(vignette(uid, 0.64, 0.46, 0.84))
    o.append(tag_top(1, uid=uid + "-tag"))
    return "".join(o)


def clock_scene():
    uid = "ck"
    cx, cy, R = 540, 936, 208
    d = [grad_lin(uid + "-brass", [(0, "#F6D488"), (0.42, "#C18E3E"), (1, "#6E4A1C")]),
         grad_lin(uid + "-brass2", [(0, "#FFE9B8"), (1, "#9A6E2C")]),
         grad_rad(uid + "-face", [(0, "#FBF2DC"), (0.7, "#F1E2C2"), (1, "#DCC59A")])]
    o = [teal_wall(uid, pat_op=0.11, wainscot=None),
         halo(uid + "-hl", cx, cy, 640, AMBER_L, 0.30), defs(*d)]
    o.append(circle(cx + 14, cy + 20, R + 10, "#02050A", None, 0, opacity=0.4))
    o.append(circle(cx, cy, R, "url(#%s-brass)" % uid, "#2A1C0C", 3.2))
    o.append(circle(cx, cy, R - 14, "none", "url(#%s-brass2)" % uid, 4, opacity=0.9))
    o.append(circle(cx, cy, R - 22, "url(#%s-face)" % uid, "#4A361C", 3))
    # ticks
    for i in range(60):
        a = math.radians(i * 6)
        major = i % 5 == 0
        r1, r2 = (R - 52, R - 30) if major else (R - 42, R - 30)
        o.append(line(cx + math.sin(a) * r1, cy - math.cos(a) * r1, cx + math.sin(a) * r2, cy - math.cos(a) * r2,
                      "#2B2D38" if major else "#7A6A4A", 6 if major else 2.6, opacity=1 if major else 0.8))
    for num, ang in [("12", 0), ("3", 90), ("6", 180), ("9", 270)]:
        a = math.radians(ang)
        o.append(text(round(cx + math.sin(a) * (R - 84), 1), round(cy - math.cos(a) * (R - 84) + 12, 1), num,
                      size=36, fill="#2B2D38", weight=800, font="Inter"))
    # hands (3:33)
    def hand(angle_deg, length, tail, width, colr):
        a = math.radians(angle_deg)
        return line(cx - math.sin(a) * tail, cy + math.cos(a) * tail, cx + math.sin(a) * length,
                    cy - math.cos(a) * length, colr, width)
    o.append(hand((3 + 33 / 60.0) * 30, 102, 16, 15, "#1D2330"))
    o.append(hand(33 * 6, 142, 20, 10, "#1D2330"))
    o.append(circle(cx, cy, 13, "url(#%s-brass)" % uid, "#2A1C0C", 2.4) + circle(cx, cy, 5, "#1D2330", None, 0))
    o.append(path("M %s,%s A %s %s 0 0 1 %s,%s" % (cx - 120, cy - 128, 176, 176, cx + 30, cy - 176), "none", "#FFFFFF", 9, opacity=0.20))
    o.append(ellipse(cx - 86, cy - 118, 30, 12, "#FFFFFF", None, 0, opacity=0.16, transform="rotate(-38 %s %s)" % (cx - 86, cy - 118)))
    o.append(vignette(uid, 0.62, 0.46, 0.84))
    o.append(tag_top(1, time_badge=True, uid=uid + "-tag"))
    return "".join(o)


def phone_ring():
    uid = "pr"
    o = [teal_wall(uid, pat_op=0.12, wainscot=1520),
         halo(uid + "-warm", 130, 400, 480, AMBER, 0.20), halo(uid + "-cool", 820, 380, 480, GLOW, 0.14)]
    o.append(ellipse(560, 1480, 430, 60, "#02050A", None, 0, opacity=0.45))
    o.append(phone_prop(uid + "-ph", 540, 880, s=2.45, screen="dim", ring=True, cut=True))
    o.append(vignette(uid, 0.64, 0.46, 0.86))
    o.append(tag_top(1, time_badge=True, uid=uid + "-tag"))
    return "".join(o)


# ===========================================================================
#  SITTER SCENES
# ===========================================================================

def _stage_bg(uid, teal=True, warm=True):
    d = [grad_lin(uid + "-b", [(0, "#1B464E"), (0.5, "#102F37"), (1, "#07151C")]),
         grad_lin(uid + "-top", [(0, "#03060B", 0.55), (1, "#03060B", 0)])]
    o = [defs(*d), rect(0, 0, 1080, 1920, "url(#%s-b)" % uid, stroke=None, sw=None)]
    if teal:
        o.append(damask(uid, 0.10))
    o.append(rect(0, 0, 1080, 400, "url(#%s-top)" % uid, stroke=None, sw=None))
    return o


def _sitter_scene(uid, eyes="wide", brows="worried", mouth="parted", call=True, s=2.02, cx=505, cy=780,
                  closed=False):
    o = _stage_bg(uid)
    o.append(halo(uid + "-warm", 60, 380, 480, AMBER, 0.22))
    o.append(circle(120, 1290, 60, GLOW, None, 0, opacity=0.05) + circle(940, 520, 40, GLOW, None, 0, opacity=0.06) +
             circle(880, 1380, 90, GLOW, None, 0, opacity=0.04))
    hx, hy = cx + 150 * s, cy + 6 * s
    o.append(halo(uid + "-bg".replace("bg", "gh"), hx, hy, 640, GLOW, 0.26))
    if closed:
        eyes = "closed"
    o.append(g(sitter_bust(eyes=eyes, brows=brows, mouth=mouth, uid=uid + "-sb", call=call),
               transform="translate(%s,%s) scale(%s)" % (cx, cy, s)))
    # cool light wash from the handset side over the lower frame
    o.append(linear_wash(uid + "-wash", [(0, GLOW, 0.0), (0.55, GLOW, 0.0), (1, GLOW, 0.10)], x1=0, y1=1, x2=1, y2=0))
    o.append(rect(0, 1640, 1080, 280, "url(#%s-b)" % uid, stroke=None, sw=None, opacity=0.45))
    o.append(vignette(uid, 0.64, 0.45, 0.84))
    o.append(tag_top(1, uid=uid + "-tag"))
    return "".join(o)


def linear_wash(uid, stops, x1=0, y1=0, x2=1, y2=1):
    s = "".join('<stop offset="%s" stop-color="%s" stop-opacity="%s"/>' % (o, c, a) for o, c, a in stops)
    return (defs('<linearGradient id="%s" x1="%s" y1="%s" x2="%s" y2="%s">%s</linearGradient>' % (uid, x1, y1, x2, y2, s)) +
            rect(0, 0, W, H, "url(#%s)" % uid, stroke=None, sw=None))


def sitter_call():
    return _sitter_scene("sc", eyes="wide", brows="worried", mouth="parted")


def sitter_call_closed():
    return _sitter_scene("sc", eyes="closed", brows="worried", mouth="parted", closed=True)


def sitter_call_l():
    return _sitter_scene("sc", eyes="left", brows="worried", mouth="parted")


def sitter_call_r():
    return _sitter_scene("sc", eyes="right", brows="worried", mouth="parted")


def dark_bust():
    uid = "db"
    o = _stage_bg(uid)
    o.append(halo(uid + "-warm", 60, 380, 420, AMBER, 0.16))
    o.append(g(sitter_bust(eyes="wide", brows="raised", mouth="parted", uid=uid + "-sb", call=True),
               transform="translate(560, 900) scale(2.08)"))
    o.append(linear_wash(uid + "-dark", [(0, "#03060B", 0.88), (0.5, "#03060B", 0.52), (0.78, "#03060B", 0.08), (1, "#03060B", 0)], x1=0, y1=0.3, x2=1, y2=0.6))
    o.append(halo(uid + "-gl", 872, 912, 520, GLOW, 0.38))
    o.append(linear_wash(uid + "-bot", [(0, "#03060B", 0), (0.7, "#03060B", 0.25), (1, "#03060B", 0.6)], x1=0, y1=0, x2=0, y2=1))
    o.append(vignette(uid, 0.7, 0.46, 0.84))
    o.append(tag_top(1, uid=uid + "-tag"))
    return "".join(o)


def eye_ecu():
    uid = "ee"
    d = [grad_lin(uid + "-skin", [(0, "#F2C9AA"), (0.55, S_SKIN), (1, "#C88F70")]),
         grad_lin(uid + "-hair", [(0, "#2A2642"), (0.55, S_HAIR), (1, S_HAIR_DK)])]
    o = [sitter_defs(uid + "-hd"), defs(*d),
         rect(0, 0, 1080, 1920, "url(#%s-skin)" % uid, stroke=None, sw=None)]
    o.append(ellipse(250, 1640, 330, 210, "#FFE2C8", None, 0, opacity=0.20))
    o.append(ellipse(930, 500, 380, 300, "#B77D61", None, 0, opacity=0.28))
    # hair over the temple and along the top
    o.append(path("M 0,0 L 1080,0 L 1080,140 C 900,180 740,250 600,400 C 500,310 320,260 0,280 Z",
                  "url(#%s-hair)" % uid, "#0B0912", 4))
    o.append(path("M 0,270 C 110,540 140,900 124,1920 L 0,1920 Z", "url(#%s-hair)" % uid, "#0B0912", 4))
    o.append(path("M 170,100 C 400,44 700,54 930,150", "none", S_HAIR_HI, 14, opacity=0.55))
    o.append(path("M 60,420 C 116,660 134,940 122,1240", "none", S_HAIR_HI, 9, opacity=0.4))
    # the same eye as the character model, scaled up
    o.append(g(_eye("wide", uid + "-hd", gaze=0.0), transform="translate(540, 1000) scale(8.6)"))
    # one brow above
    o.append(path("M 90,660 C 300,520 620,500 880,630", "none", S_BROW, 56))
    o.append(path("M 120,632 C 310,498 620,480 856,602", "none", "#3A3350", 13, opacity=0.4))
    # lower lid shading
    o.append(path("M 250,1290 C 430,1430 700,1400 880,1180 C 720,1320 450,1340 250,1290 Z", "#B77D61", None, 0, opacity=0.55))
    o.append(linear_wash(uid + "-cool", [(0, GLOW, 0.22), (0.5, GLOW, 0.05), (1, GLOW, 0)], x1=0, y1=1, x2=0.8, y2=0.15))
    o.append(vignette(uid, 0.74, 0.5, 0.88))
    o.append(tag_top(1, uid=uid + "-tag"))
    return "".join(o)


def sitter_eyes(closed=False):
    uid = "se"
    o = _stage_bg(uid)
    o.append(halo(uid + "-warm", 70, 420, 480, AMBER, 0.20))
    o.append(circle(880, 520, 46, GLOW, None, 0, opacity=0.06) + circle(140, 1260, 70, GLOW, None, 0, opacity=0.05) +
             circle(960, 1320, 90, GLOW, None, 0, opacity=0.04))
    o.append(halo(uid + "-gh", 250, 1700, 860, GLOW, 0.30))
    o.append(g(sitter_bust(eyes="closed" if closed else "wide", brows="raised", mouth="parted", uid=uid + "-sb", call=False),
               transform="translate(540, 980) scale(2.82)"))
    o.append(linear_wash(uid + "-cool", [(0, GLOW, 0.20), (0.5, GLOW, 0.04), (1, GLOW, 0)], x1=0.1, y1=1, x2=0.8, y2=0.15))
    o.append(vignette(uid, 0.62, 0.45, 0.84))
    o.append(tag_top(1, uid=uid + "-tag"))
    return "".join(o)


def sitter_eyes_closed():
    return sitter_eyes(closed=True)


# ===========================================================================
#  FAMILY PHOTO
# ===========================================================================

def framed_photo(uid, cx, cy, photo_s=1.0, mat=42, border=42):
    """Framed sepia photo centred at (cx, cy). Frame outer = 600*photo_s + 2*(mat+border)."""
    pw, ph = 600 * photo_s, 470 * photo_s
    ow, oh = pw + 2 * mat + 2 * border, ph + 2 * mat + 2 * border
    d = [grad_lin(uid + "-wood", [(0, "#5A4130"), (0.45, "#3A2819"), (1, "#20140C")]),
         grad_lin(uid + "-mat", [(0, "#F3EAD5"), (0.6, "#E8DCC2"), (1, "#D5C4A2")]),
         grad_lin(uid + "-bev", [(0, "#8E6A48"), (1, "#3A2819")])]
    o = [defs(*d)]
    o.append(rect(-ow / 2 + 16, -oh / 2 + 22, ow, oh, "#02050A", rx=10, stroke=None, sw=None, opacity=0.42))
    o.append(rect(-ow / 2, -oh / 2, ow, oh, "url(#%s-wood)" % uid, rx=8, stroke="#0B0705", sw=3))
    o.append(rect(-ow / 2 + 7, -oh / 2 + 7, ow - 14, oh - 14, "none", rx=5, stroke="url(#%s-bev)" % uid, sw=3, opacity=0.8))
    o.append(rect(-ow / 2 + border, -oh / 2 + border, ow - 2 * border, oh - 2 * border, "url(#%s-mat)" % uid,
                  rx=3, stroke="#8E7A5A", sw=2))
    o.append(rect(-ow / 2 + border + 6, -oh / 2 + border + 6, ow - 2 * border - 12, oh - 2 * border - 12, "none",
                  rx=2, stroke="#000000", sw=2, opacity=0.18))
    o.append(g(photo_content(uid + "-pc"), transform="translate(%s,%s) scale(%s)" % (-pw / 2, -ph / 2, photo_s)))
    return g("".join(o), transform="translate(%s,%s)" % (cx, cy))


def photo_wall():
    uid = "pw"
    o = [teal_wall(uid, pat_op=0.13, wainscot=1338),
         halo(uid + "-spot", 540, 700, 640, AMBER_L, 0.36)]
    # small frame + sconce on the left, picture light above
    o.append(rect(118, 760, 104, 132, "#2E2118", rx=4, stroke="#0B0F16", sw=2.5, transform="rotate(-3 170 826)"))
    o.append(rect(130, 772, 80, 108, "#B9A88A", rx=2, stroke=None, sw=None, opacity=0.8, transform="rotate(-3 170 826)"))
    o.append(rect(474, 470, 132, 12, "#C9A05A", rx=6, stroke="#3A2A14", sw=2))
    o.append(halo(uid + "-lamp", 540, 486, 190, AMBER_L, 0.55))
    o.append(ellipse(556, 1146, 340, 26, "#02050A", None, 0, opacity=0.35))
    o.append(framed_photo(uid + "-fr", 540, 822, photo_s=0.94))
    o.append(vignette(uid, 0.62, 0.46, 0.86))
    o.append(tag_top(1, uid=uid + "-tag"))
    return "".join(o)


def photo_close(tag1_s=0.0, tag2_s=0.0):
    uid = "pc"
    o = [teal_wall(uid, pat_op=0.11, wainscot=1420),
         halo(uid + "-spot", 540, 720, 700, AMBER_L, 0.34)]
    o.append(rect(0, 0, 1080, 260, "#04070C", stroke=None, sw=None, opacity=0.25))
    o.append(framed_photo(uid + "-fr", 540, 930, photo_s=1.35, mat=40, border=40))
    if tag1_s:
        o.append(pill(314, 560, "FAMILY 4", ORANGE, CREAM, tag1_s, size=44, rot=-3, dark="#5A2A10"))
    if tag2_s:
        o.append(pill(770, 560, "PHOTO 5", YELLOW, "#2A1C08", tag2_s, size=44, rot=3, dark="#6E5210"))
    o.append(vignette(uid, 0.6, 0.46, 0.86))
    o.append(tag_top(1, uid=uid + "-tag"))
    return "".join(o)


def fifth_face():
    uid = "ff"
    hair, hair_hi = "#201C2A", "#3E3A5A"
    d = [grad_lin(uid + "-paper", [(0, "#E7D5B0"), (0.55, "#D2BC93"), (1, "#B0966C")]),
         grad_lin(uid + "-skin", [(0, "#F3E3CC"), (0.6, "#E6CFB0"), (1, "#C9AC8A")]),
         grad_lin(uid + "-hair", [(0, "#2C2840"), (0.6, "#1E1A2C"), (1, "#120F1C")]),
         grad_rad(uid + "-vig", [(0.5, "#2A1E10", 0.0), (1, "#231708", 0.62)])]
    o = [defs(*d), rect(0, 0, 1080, 1920, "url(#%s-paper)" % uid, stroke=None, sw=None)]
    for i in range(6):
        o.append(rect(40 + i * 190, 0, 5, 1920, "#FFFFFF", stroke=None, sw=None, opacity=0.04))
        o.append(rect(120 + i * 190, 0, 2, 1920, "#5A4630", stroke=None, sw=None, opacity=0.05))
    # hair mass
    o.append(path("M 540,300 C 800,300 944,486 922,760 C 908,960 940,1190 894,1530 L 704,1530 "
                  "C 748,1250 760,1040 738,860 C 718,706 650,606 540,576 C 430,606 362,706 342,860 "
                  "C 320,1040 332,1250 376,1530 L 186,1530 C 140,1190 172,960 158,760 C 136,486 280,300 540,300 Z",
                  "url(#%s-hair)" % uid, "#0B0812", 3))
    o.append(path("M 316,560 C 392,462 500,430 606,452", "none", hair_hi, 12, opacity=0.55))
    o.append(path("M 250,760 C 262,880 258,1040 232,1220", "none", hair_hi, 9, opacity=0.4))
    o.append(path("M 838,620 C 884,760 892,960 872,1180", "none", hair_hi, 9, opacity=0.35))
    # face
    o.append(path("M 540,580 C 690,580 796,700 796,864 C 796,1016 724,1170 612,1262 "
                  "C 572,1292 508,1292 468,1262 C 356,1170 284,1016 284,864 C 284,700 390,580 540,580 Z",
                  "url(#%s-skin)" % uid, "#7A6248", 3))
    o.append(path("M 796,864 C 796,1016 724,1170 612,1262 C 648,1150 676,1000 668,860 C 662,760 634,672 572,606 "
                  "C 650,612 796,700 796,864 Z", "#C2A583", None, 0, opacity=0.55))
    # top hair
    o.append(path("M 300,806 C 322,618 424,512 540,512 C 656,512 758,618 780,806 C 712,690 636,648 560,662 "
                  "C 500,672 466,712 448,780 C 414,752 360,752 300,806 Z", "url(#%s-hair)" % uid, "#0B0812", 3))
    o.append(path("M 350,706 C 420,588 520,548 620,566", "none", hair_hi, 9, opacity=0.5))
    # one visible eye (viewer's right)
    ex, ey = 606, 880
    scl = "M 534,886 C 558,842 640,838 684,880 C 650,918 574,924 534,886 Z"
    o.append(path(scl, "#FBF6EC", "#3A2C20", 6))
    o.append(circle(ex, ey - 2, 35, "#2A1E1A", None, 0) + circle(ex, ey - 2, 30, "#6A4A3C", None, 0) +
             circle(ex, ey - 2, 14, "#0B0708", None, 0) + circle(ex - 12, ey - 14, 9, "#FFFDF6", None, 0) +
             circle(ex + 14, ey + 8, 4, GLOW_HI, None, 0, opacity=0.9))
    o.append(path("M 528,888 C 556,836 642,832 692,880", "none", "#2A1E16", 8))
    o.append(path("M 540,904 C 580,924 644,918 680,894", "none", "#7A6248", 4, opacity=0.8))
    o.append(path("M 540,838 Q 606,812 676,844", "none", "#2A2230", 14))
    # scratches over the rest of the face
    scr = [(430, 700, 560, 1240, 22), (560, 720, 420, 1200, 17), (492, 690, 626, 1130, 15),
           (600, 760, 452, 1210, 20), (400, 800, 520, 1230, 15), (510, 900, 420, 1180, 13),
           (360, 760, 470, 860, 14), (330, 690, 420, 790, 12), (360, 940, 520, 1030, 16),
           (420, 1100, 560, 1150, 13), (470, 740, 500, 810, 11), (300, 840, 380, 920, 13)]
    for x1, y1, x2, y2, w in scr:
        o.append(line(x1 + 6, y1 + 9, x2 + 6, y2 + 9, "#241A10", w * 0.9, opacity=0.6))
        o.append(line(x1, y1, x2, y2, "#F8F0DE", w, opacity=0.96))
        o.append(line(x1 - 2, y1 - 3, x2 - 2, y2 - 3, "#FFFFFF", max(2, w * 0.3), opacity=0.7))
    o.append(rect(0, 0, 1080, 1920, "url(#%s-vig)" % uid, stroke=None, sw=None))
    o.append(vignette(uid, 0.55, 0.48, 0.88))
    o.append(tag_top(1, uid=uid + "-tag"))
    return "".join(o)


def fifth_eye():
    uid = "fe"
    hair, hair_hi = "#201C2A", "#3E3A5A"
    d = [grad_lin(uid + "-skin", [(0, "#EFE0C9"), (0.6, "#DEC7A5"), (1, "#C0A582")]),
         grad_lin(uid + "-hair", [(0, "#2C2840"), (0.6, "#1E1A2C"), (1, "#120F1C")]),
         grad_lin(uid + "-iris", [(0, "#8A6458"), (0.55, "#5E4038"), (1, "#2A1C18")]),
         grad_rad(uid + "-vig", [(0.5, "#2A1E10", 0.0), (1, "#1E1408", 0.62)])]
    o = [defs(*d), rect(0, 0, 1080, 1920, "url(#%s-skin)" % uid, stroke=None, sw=None)]
    for i in range(5):
        o.append(rect(90 + i * 230, 0, 4, 1920, "#5A4630", stroke=None, sw=None, opacity=0.06))
    # hair top + sides
    o.append(path("M 0,0 L 1080,0 L 1080,380 C 900,430 760,560 660,760 C 560,660 420,620 280,640 "
                  "C 180,650 80,680 0,720 Z", "url(#%s-hair)" % uid, "#0B0812", 4))
    o.append(path("M 0,720 C 130,1100 160,1500 130,1920 L 0,1920 Z", "url(#%s-hair)" % uid, "#0B0812", 4))
    o.append(path("M 1040,300 C 920,560 890,900 930,1200 C 950,1340 1000,1480 1080,1580 L 1080,300 Z",
                  "url(#%s-hair)" % uid, "#0B0812", 4, opacity=0.96))
    o.append(path("M 180,200 C 380,110 640,120 840,240", "none", hair_hi, 14, opacity=0.5))
    o.append(path("M 120,760 C 200,1020 220,1300 200,1600", "none", hair_hi, 10, opacity=0.35))
    # lower lid shadow line
    o.append(path("M 300,1170 C 440,1270 640,1268 790,1140 C 680,1230 450,1250 300,1170 Z", "#BFA482", None, 0, opacity=0.6))
    # eye
    scl = "M 180,990 C 300,752 660,720 900,940 C 760,1150 360,1180 180,990 Z"
    cid = uid + "-clip"
    o.append('<defs><clipPath id="%s"><path d="%s"/></clipPath></defs>' % (cid, scl))
    o.append(path(scl, "#FBF7EE", "#3A2C20", 7))
    ix, iy = 560, 958
    iris = (circle(ix, iy, 152, "#241A16", None, 0) + circle(ix, iy, 142, "url(#%s-iris)" % uid, None, 0) +
            circle(ix, iy, 60, "#090607", None, 0) +
            path("M %s,%s A 112 112 0 0 1 %s,%s" % (ix - 104, iy + 16, ix + 104, iy - 6), "none", "#A8846E", 14, opacity=0.55) +
            circle(ix - 46, iy - 50, 34, "#FFFDF6", None, 0) + circle(ix + 62, iy + 52, 15, "#FFFDF6", None, 0, opacity=0.85) +
            circle(ix + 84, iy - 22, 11, AMBER_L, None, 0))
    o.append(g(iris, clip_path="url(#%s)" % cid))
    o.append(path("M 168,994 C 292,740 662,706 912,940", "none", "#241A14", 24))
    o.append(path("M 196,1026 C 360,1190 690,1160 884,962", "none", "#3A2C20", 12, opacity=0.9))
    for lx, ly, dx, dy in [(868, 800, 60, -58), (900, 866, 66, -30), (914, 934, 70, 2)]:
        o.append(line(lx, ly, lx + dx, ly + dy, "#241A14", 16))
    o.append(path("M 240,660 C 430,520 720,548 930,780", "none", "#2A2230", 46))
    # a few scratches at the edges
    for x1, y1, x2, y2, w in [(60, 380, 330, 720, 26), (930, 1260, 1060, 1620, 28), (40, 1400, 300, 1760, 24),
                              (820, 1560, 1050, 1780, 26)]:
        o.append(line(x1 + 8, y1 + 10, x2 + 8, y2 + 10, "#241A10", w * 0.9, opacity=0.55))
        o.append(line(x1, y1, x2, y2, "#F8F0DE", w, opacity=0.96))
    o.append(rect(0, 0, 1080, 1920, "url(#%s-vig)" % uid, stroke=None, sw=None))
    o.append(vignette(uid, 0.6, 0.48, 0.88))
    o.append(tag_top(1, uid=uid + "-tag"))
    return "".join(o)


def phone_lcd():
    uid = "lc"
    d = [grad_lin(uid + "-bg", [(0, "#14303A"), (0.55, "#0C2028"), (1, "#050B11")]),
         grad_lin(uid + "-body", [(0, "#46586E"), (0.45, "#2C3A4E"), (1, "#151D2A")]),
         grad_lin(uid + "-lcd", [(0, "#FDF6E2"), (0.5, "#F6E6C0"), (1, "#E7CF9F")]),
         grad_lin(uid + "-sheen", [(0, "#FFFFFF", 0.16), (0.5, "#FFFFFF", 0.03), (1, "#FFFFFF", 0)])]
    o = [defs(*d), rect(0, 0, 1080, 1920, "url(#%s-bg)" % uid, stroke=None, sw=None)]
    o.append(damask(uid, 0.08))
    o.append(halo(uid + "-hl", 540, 880, 660, AMBER_L, 0.34))
    p = []
    p.append(rect(-486 + 18, -484 + 24, 972, 1000, "#000000", rx=64, stroke=None, sw=None, opacity=0.4))
    p.append(rect(-486, -484, 972, 1000, "url(#%s-body)" % uid, rx=64, stroke="#080D15", sw=3.4))
    p.append(rect(-480, -470, 960, 60, "#FFFFFF", rx=40, stroke=None, sw=None, opacity=0.05))
    # speaker grille
    p.append(rect(-150, -446, 300, 34, "#0B1119", rx=17, stroke=None, sw=None))
    for i in range(5):
        p.append(line(-116 + i * 0, -438 + i * 7, 116, -438 + i * 7, "#2E3B4E", 4, opacity=0.9))
    p.append(circle(-420, -430, 13, "#1B2434", "#080D15", 2) + circle(420, -430, 13, "#1B2434", "#080D15", 2))
    # LCD bezel + screen
    p.append(rect(-438, -376, 876, 720, "#07101A", rx=34, stroke="#03070C", sw=4))
    p.append(rect(-410, -348, 820, 664, "url(#%s-lcd)" % uid, rx=18, stroke=None, sw=None))
    p.append(rect(-410, -348, 820, 40, "#8A744A", rx=18, stroke=None, sw=None, opacity=0.35))
    p.append(rect(-410, 296, 820, 20, "#FFFFFF", rx=10, stroke=None, sw=None, opacity=0.22))
    p.append(text(-326, -190, "CALLER ID", size=40, fill="#3A6B74", weight=800, anchor="start", ls=8))
    p.append(polygon([(-374, -226), (-348, -246), (-348, -206)], RED, None, 0))
    p.append(line(-364, -158, 364, -158, "#C9B588", 3, opacity=0.8))
    p.append(text(0, 70, "07700 900 123", size=94, fill="#1A130D", weight=800, ls=1))
    p.append(circle(-356, 214, 12, RED, None, 0, opacity=0.9) + text(-330, 226, "INCOMING", size=24, fill="#8A5A3A", weight=800, anchor="start", ls=5))
    # scanlines + glass sheen
    for yy in range(-330, 300, 14):
        p.append(line(-404, yy, 404, yy, "#FFFFFF", 2, opacity=0.035))
    p.append(polygon([(-330, 300), (-180, -340), (-60, -340), (-210, 300)], "url(#%s-sheen)" % uid, None, 0))
    p.append(polygon([(60, 300), (210, -340), (250, -340), (100, 300)], "#FFFFFF", None, 0, opacity=0.05))
    o.append(g("".join(p), transform="translate(540, 880) rotate(-3)"))
    o.append(vignette(uid, 0.64, 0.46, 0.86))
    o.append(tag_top(1, uid=uid + "-tag"))
    return "".join(o)


def handset_cu():
    uid = "hc"
    o = _stage_bg(uid, teal=True)
    o.append(halo(uid + "-warm", 80, 420, 480, AMBER, 0.18))
    o.append(halo(uid + "-gl", 640, 800, 560, GLOW, 0.36))
    cid = uid + "-g"
    body = []
    # rust cuff + sleeve coming up from the bottom right
    body.append(path("M 150,960 C 150,700 140,440 130,240 L 290,230 C 330,470 380,720 400,960 Z",
                     "url(#%s-rust)" % uid, "#6E2C14", 3.2))
    body.append(path("M 130,240 L 290,230 L 296,278 L 136,290 Z", "url(#%s-rust2)" % uid, "#7A3016", 2.8))
    body.append("".join(line(160 + i * 22, 246 + i * 8, 164 + i * 22, 280 + i * 8, "#9A421F", 4) for i in range(6)))
    # cord falling from the mouthpiece
    cord = ("M -40,120 C -110,220 20,300 -60,400 C -120,480 10,540 -50,640 C -84,700 -30,760 -70,840")
    body.append(path(cord, "none", "#0A1018", 36))
    body.append(path(cord, "none", "#3A4860", 10, opacity=0.9, stroke_dasharray="4 26"))
    # palm behind the handset
    body.append(ellipse(160, 34, 92, 76, S_SKIN, "#8F5C48", 4, transform="rotate(24 160 34)"))
    # handset
    body.append(g(_handset(uid + "-h", 0, 0, 0), transform="translate(100,-140) rotate(26) scale(2.6)"))
    # fingers wrapping the handle
    for fx, fy, fr in [(64, -44, 18), (52, -4, 22), (48, 38, 26), (54, 80, 30)]:
        body.append(ellipse(fx, fy, 66, 27, S_SKIN, "#8F5C48", 3.6, transform="rotate(%s %s %s)" % (fr, fx, fy)))
        body.append(path("M %s,%s Q %s,%s %s,%s" % (fx - 38, fy - 4, fx, fy + 8, fx + 38, fy), "none", "#B77D61", 3,
                         opacity=0.7, transform="rotate(%s %s %s)" % (fr, fx, fy)))
    body.append(ellipse(150, 52, 78, 64, S_SKIN, "#8F5C48", 4, transform="rotate(24 150 52)", opacity=0.0))
    # thumb over the handle
    body.append(ellipse(128, 96, 58, 24, S_SKIN, "#8F5C48", 3.4, transform="rotate(40 128 96)"))
    body.append(path("M 100,86 Q 128,100 156,112", "none", "#B77D61", 2.8, opacity=0.65))
    o.append(defs(grad_lin(uid + "-rust", [(0, "#DE7741"), (0.5, "#D06A36"), (1, "#B45329")]),
                  grad_lin(uid + "-rust2", [(0, "#E88650"), (1, "#C05A2C")])))
    o.append(g("".join(body), transform="translate(540, 930)"))
    o.append(linear_wash(uid + "-cool", [(0, GLOW, 0.18), (0.45, GLOW, 0.03), (1, GLOW, 0)], x1=0.8, y1=0.3, x2=0.2, y2=0.9))
    o.append(vignette(uid, 0.64, 0.46, 0.86))
    o.append(tag_top(1, uid=uid + "-tag"))
    return "".join(o)


# ===========================================================================
#  ATTIC STAIRS / MIRROR / ATTIC
# ===========================================================================

def hall_stairs():
    uid = "hs"
    d = [grad_lin(uid + "-wall", [(0, "#21525A"), (0.5, "#163C44"), (1, "#0B2229")]),
         grad_lin(uid + "-flr", [(0, "#0D1B24"), (1, "#04080E")]),
         grad_lin(uid + "-ceil", [(0, "#0B1620"), (1, "#050B11")]),
         grad_lin(uid + "-step", [(0, "#2B3F4B"), (1, "#14232C")]),
         grad_lin(uid + "-wood", [(0, "#5A4130"), (0.5, "#3A2819"), (1, "#1E130B")]),
         grad_lin(uid + "-gap", [(0, GLOW, 0.75), (1, "#060A12", 0.1)])]
    o = [defs(*d), rect(0, 0, 1080, 1920, "url(#%s-wall)" % uid, stroke=None, sw=None), damask(uid, 0.10)]
    # ceiling and floor planes
    o.append(polygon([(0, 0), (1080, 0), (770, 400), (310, 400)], "url(#%s-ceil)" % uid, None, 0))
    o.append(polygon([(0, 1920), (1080, 1920), (770, 1490), (310, 1490)], "url(#%s-flr)" % uid, None, 0))
    o.append(line(0, 1920, 310, 1490, "#03070C", 4, opacity=0.7) + line(1080, 1920, 770, 1490, "#03070C", 4, opacity=0.7))
    for x in range(-4, 9):
        o.append(line(540 + x * 170, 1920, 540 + x * 88, 1490, "#04080E", 3, opacity=0.5))
    # left and right wall faces in perspective (subtle shade)
    o.append(polygon([(0, 0), (310, 400), (310, 1490), (0, 1920)], "#03121A", None, 0, opacity=0.35))
    o.append(polygon([(1080, 0), (770, 400), (770, 1490), (1080, 1920)], "#020A10", None, 0, opacity=0.42))
    # wainscot bands on side walls
    o.append(polygon([(0, 1330), (310, 1300), (310, 1380), (0, 1520)], "#0E2C33", None, 0, opacity=0.8))
    o.append(polygon([(1080, 1330), (770, 1300), (770, 1380), (1080, 1520)], "#0A2229", None, 0, opacity=0.8))
    # back wall + landing
    o.append(rect(310, 400, 460, 1090, "#0F2C34", stroke=None, sw=None))
    o.append(rect(310, 400, 460, 1090, "url(#%s-pat)" % uid, stroke=None, sw=None, opacity=0.10))
    o.append(rect(300, 380, 480, 30, "#04080E", stroke=None, sw=None, opacity=0.6))
    # attic doorway on the back wall, door ajar
    o.append(rect(452, 600, 176, 370, "url(#%s-wood)" % uid, rx=4, stroke="#0B0705", sw=3))
    o.append(rect(470, 618, 140, 334, "#0A0F16", stroke="#1E130B", sw=3))
    o.append(polygon([(520, 622), (606, 628), (606, 948), (520, 948)], "url(#%s-wood)" % uid, "#0B0705", 2.4))
    o.append(polygon([(606, 628), (622, 640), (622, 938), (606, 948)], "url(#%s-gap)" % uid, None, 0))
    o.append(halo(uid + "-gapg", 614, 790, 190, GLOW, 0.34))
    o.append(polygon([(610, 700), (610, 900), (760, 1360), (700, 1330)], GLOW, None, 0, opacity=0.08))
    # landing in front of the door + stairs rising from the right toward it
    o.append(rect(330, 946, 310, 16, "#3F5A66", rx=4, stroke=None, sw=None, opacity=0.7))
    o.append(rect(330, 962, 310, 26, "#0B161E", stroke=None, sw=None))
    for i in range(8):
        sx = 730 - i * 40
        sy = 1400 - i * 59
        o.append(rect(sx, sy, 200, 59, "url(#%s-step)" % uid, rx=2, stroke="#050A10", sw=2.4))
        o.append(rect(sx, sy, 200, 11, "#4A6472", rx=3, stroke=None, sw=None, opacity=0.8))
    # solid stringer beam hugging the steps
    o.append(polygon([(924, 1456), (646, 1042), (452, 992), (452, 1022), (630, 1072), (900, 1484)],
                     "#1B2D37", "#050A10", 2.4))
    o.append(polygon([(650, 944), (650, 1040), (930, 1456), (930, 1490), (640, 1490), (640, 1040)],
                     "#0D1922", None, 0, opacity=0.55))
    # handrail on the right wall
    o.append(line(960, 1560, 640, 900, "url(#%s-wood)" % uid, 22))
    o.append(line(960, 1544, 640, 886, "#8E6A48", 4, opacity=0.5))
    for (px, py) in [(930, 1490), (810, 1210), (690, 940)]:
        o.append(rect(px - 6, py, 12, 86, "#2E2118", rx=3, stroke=None, sw=None))
    # landing floor highlight + sconce + left wall frame
    o.append(rect(310, 952, 460, 18, "#3B6670", stroke=None, sw=None, opacity=0.35))
    o.append(halo(uid + "-warm", 90, 620, 320, AMBER, 0.34))
    o.append(rect(34, 560, 18, 86, AMBER_L, rx=8, stroke=None, sw=None, opacity=0.8))
    o.append(rect(96, 840, 116, 146, "#2E2118", rx=4, stroke="#0B0F16", sw=2.5, transform="rotate(-4 154 913)"))
    o.append(rect(108, 852, 92, 122, "#C9B89A", rx=2, stroke=None, sw=None, opacity=0.9, transform="rotate(-4 154 913)"))
    for k in range(4):
        o.append(circle(126 + k * 19, 918 - (k % 2) * 6, 8, "#6E5A48", None, 0, opacity=0.75, transform="rotate(-4 154 913)"))
    o.append(halo(uid + "-cold", 540, 700, 560, GLOW, 0.10))
    o.append(vignette(uid, 0.7, 0.45, 0.86))
    o.append(tag_top(1, uid=uid + "-tag"))
    return "".join(o)


def stairs_close():
    uid = "st"
    d = [grad_lin(uid + "-wall", [(0, "#1F4C54"), (0.6, "#11323A"), (1, "#081A21")]),
         grad_lin(uid + "-wood", [(0, "#5A4130"), (0.5, "#38271800"[:7]), (1, "#1E130B")]),
         grad_lin(uid + "-flr", [(0, "#132530"), (1, "#050A10")]),
         grad_lin(uid + "-step", [(0, "#31455300"[:7]), (1, "#111F28")]),
         grad_lin(uid + "-gap", [(0, GLOW, 0.85), (1, "#04070D", 0.15)])]
    o = [defs(*d), rect(0, 0, 1080, 1920, "url(#%s-wall)" % uid, stroke=None, sw=None), damask(uid, 0.10)]
    o.append(rect(0, 0, 1080, 260, "#04070C", stroke=None, sw=None, opacity=0.35))
    # landing wall + big ajar attic doorway
    o.append(rect(250, 320, 580, 1000, "#061018", stroke="#0B0705", sw=4))
    o.append(ellipse(560, 1350, 460, 250, "#04070D", None, 0, opacity=0.32))
    o.append(rect(268, 338, 544, 964, "#0A0F16", stroke=None, sw=None))
    # dark interior with a faint far wall
    o.append(rect(268, 338, 544, 964, "url(#%s-gap)" % uid, stroke=None, sw=None, opacity=0.22))
    # door leaf swung open (left), gap on the right
    o.append(polygon([(268, 352), (600, 400), (600, 1290), (268, 1302)], "url(#%s-wood)" % uid, "#0B0705", 4))
    o.append(polygon([(300, 400), (566, 436), (566, 800), (300, 790)], "none", "#1E130B", 5, opacity=0.85))
    o.append(polygon([(300, 850), (566, 860), (566, 1240), (300, 1250)], "none", "#1E130B", 5, opacity=0.85))
    o.append(circle(556, 842, 9, "#C9A05A", "#3A2A14", 2))
    o.append(polygon([(600, 400), (760, 360), (760, 1320), (600, 1290)], "#04070D", None, 0))
    o.append(polygon([(668, 420), (760, 396), (760, 1300), (668, 1280)], "url(#%s-gap)" % uid, None, 0, opacity=0.55))
    o.append(polygon([(700, 430), (760, 412), (760, 1286), (700, 1272)], GLOW, None, 0, opacity=0.30))
    o.append(halo(uid + "-gapg", 700, 840, 420, GLOW, 0.36))
    o.append(polygon([(620, 500), (770, 460), (1080, 1560), (840, 1560)], GLOW, None, 0, opacity=0.07))
    o.append(rect(200, 300, 680, 42, "url(#%s-wood)" % uid, rx=4, stroke="#0B0705", sw=3.4))
    # steps coming down toward the viewer
    steps = [(210, 1330, 660, 86), (150, 1416, 780, 96), (80, 1512, 920, 110), (0, 1622, 1080, 150), (0, 1772, 1080, 148)]
    for i, (sx, sy, sw_, sh) in enumerate(steps):
        o.append(rect(sx, sy, sw_, sh, "url(#%s-step)" % uid, rx=3, stroke="#050A10", sw=3))
        o.append(rect(sx, sy, sw_, 16, "#4E6A78", rx=4, stroke=None, sw=None, opacity=0.7))
        o.append(rect(sx + 20, sy + 22, sw_ - 40, 4, "#04070D", rx=2, stroke=None, sw=None, opacity=0.4))
    # handrail at right
    o.append(line(1010, 1500, 830, 900, "url(#%s-wood)" % uid, 26))
    o.append(line(1010, 1482, 830, 884, "#8E6A48", 5, opacity=0.5))
    o.append(halo(uid + "-warm", 120, 460, 320, AMBER, 0.26))
    o.append(rect(60, 400, 20, 100, AMBER_L, rx=9, stroke=None, sw=None, opacity=0.8))
    o.append(rect(110, 900, 100, 128, "#2E2118", rx=4, stroke="#0B0F16", sw=2.5, transform="rotate(-4 160 964)"))
    o.append(rect(120, 910, 80, 108, "#B9A88A", rx=2, stroke=None, sw=None, opacity=0.8, transform="rotate(-4 160 964)"))
    o.append(vignette(uid, 0.72, 0.45, 0.86))
    o.append(tag_top(1, uid=uid + "-tag"))
    return "".join(o)


def mirror():
    uid = "mi"
    d = [grad_lin(uid + "-wood", [(0, "#5A4130"), (0.45, "#3A2819"), (1, "#1E130B")]),
         grad_lin(uid + "-glass", [(0, "#274B55"), (0.55, "#162F3A"), (1, "#0B1C25")]),
         grad_lin(uid + "-brass", [(0, "#F6D488"), (0.5, "#C18E3E"), (1, "#6E4A1C")])]
    o = [teal_wall(uid, pat_op=0.13, wainscot=1530),
         halo(uid + "-warm", 110, 420, 420, AMBER, 0.28), defs(*d)]
    cx, cy, w, h = 540, 910, 600, 760
    x0, x1 = cx - w / 2, cx + w / 2
    yb, yt = cy + h / 2, cy - h / 2
    r = w / 2.0
    ay = yt + r
    outer = "M %s,%s L %s,%s A %s %s 0 0 1 %s,%s L %s,%s Z" % (x0, yb, x0, ay, r, r, x1, ay, x1, yb)
    ins = 34
    r2 = r - ins
    glass = "M %s,%s L %s,%s A %s %s 0 0 1 %s,%s L %s,%s Z" % (x0 + ins, yb - ins, x0 + ins, ay, r2, r2, x1 - ins, ay, x1 - ins, yb - ins)
    cid = uid + "-clip"
    o.append(ellipse(cx + 14, yb + 16, w * 0.52, 32, "#02050A", None, 0, opacity=0.42))
    o.append(path(outer, "url(#%s-wood)" % uid, "#0B0705", 3.4))
    o.append(path(outer, "none", "url(#%s-brass)" % uid, 3.4, opacity=0.8,
                  transform="translate(%s,%s) scale(0.955) translate(%s,%s)" % (cx, cy + 60, -cx, -(cy + 60))))
    o.append('<defs><clipPath id="%s"><path d="%s"/></clipPath></defs>' % (cid, glass))
    o.append(path(glass, "url(#%s-glass)" % uid, "#0B0705", 3))
    rx0, rx1, ryb, ryt = x0 + ins, x1 - ins, yb - ins, yt + ins
    refl = [rect(rx0, ryt, rx1 - rx0, ryb - ryt, "#16303A", stroke=None, sw=None)]
    refl.append(rect(rx0, ryt, rx1 - rx0, 140, "#0A1820", stroke=None, sw=None, opacity=0.75))
    # reflected back wall + attic door ajar + stairs, empty
    refl.append(rect(rx0 + 60, ryt + 150, rx1 - rx0 - 120, 430, "#0F2831", stroke=None, sw=None))
    refl.append(rect(rx0 + 60, ryt + 150, rx1 - rx0 - 120, 430, "url(#%s-pat)" % uid, stroke=None, sw=None, opacity=0.10))
    dx0, dy0, dw, dh = rx1 - 190, ryt + 230, 110, 190
    refl.append(rect(dx0 - 10, dy0 - 10, dw + 20, dh + 20, "url(#%s-wood)" % uid, rx=3, stroke="#0B0705", sw=2.4))
    refl.append(rect(dx0, dy0, dw, dh, "#05090F", stroke=None, sw=None))
    refl.append(polygon([(dx0 + dw * 0.48, dy0 + 6), (dx0 + dw - 8, dy0 + 16), (dx0 + dw - 8, dy0 + dh - 8), (dx0 + dw * 0.48, dy0 + dh - 4)],
                        "#E9F4FA", None, 0, opacity=0.55))
    refl.append(halo(uid + "-gapg", dx0 + dw - 14, dy0 + dh * 0.5, 130, GLOW, 0.42))
    for i in range(5):
        refl.append(rect(rx0 + 92 + i * 34, ryb - 92 - i * 44, 150, 44, "#213844", rx=2, stroke="#08141A", sw=2))
        refl.append(rect(rx0 + 92 + i * 34, ryb - 92 - i * 44, 150, 8, "#4A6876", rx=2, stroke=None, sw=None, opacity=0.6))
    refl.append(rect(rx0, ryb - 150, rx1 - rx0, 150, "#0C1A22", stroke=None, sw=None))
    refl.append(ellipse(cx, ryb - 80, 150, 34, GLOW, None, 0, opacity=0.10))
    o.append(g("".join(refl), clip_path="url(#%s)" % cid))
    for sh in ([(rx0 + 30, ryb - 140), (rx0 + 30, ryb - 40), (rx0 + 190, ryt + 100), (rx0 + 190, ryt + 30)],
               [(rx0 + 76, ryb - 110), (rx0 + 76, ryb - 56), (rx0 + 210, ryt + 80), (rx0 + 210, ryt + 40)]):
        o.append(g(polygon(sh, CREAM, None, 0, opacity=0.07), clip_path="url(#%s)" % cid))
    # brass crest
    o.append(circle(cx, yt - 10, 20, "url(#%s-brass)" % uid, "#2A1C0C", 2.6) +
             circle(cx - 40, yt + 6, 10, "url(#%s-brass)" % uid, "#2A1C0C", 2.2) +
             circle(cx + 40, yt + 6, 10, "url(#%s-brass)" % uid, "#2A1C0C", 2.2))
    o.append(vignette(uid, 0.62, 0.46, 0.86))
    o.append(tag_top(1, uid=uid + "-tag"))
    return "".join(o)


# ===========================================================================
#  ATTIC + JUNE
# ===========================================================================

def _attic_bg(uid, close=False):
    d = [grad_lin(uid + "-wall", [(0, "#1A2030"), (0.55, "#0D111B"), (1, "#06080E")]),
         grad_lin(uid + "-floor", [(0, "#121926"), (1, "#070B12")]),
         grad_lin(uid + "-roof", [(0, "#3A2617"), (0.6, "#22160D"), (1, "#120B06")])]
    o = [defs(*d), rect(0, 0, 1080, 1920, "url(#%s-wall)" % uid, stroke=None, sw=None)]
    # back wall planks
    for y in range(360, 1500, 92):
        o.append(line(0, y, 1080, y, "#05070C", 3, opacity=0.5))
        o.append(line(0, y + 4, 1080, y + 4, "#2A3448", 1.6, opacity=0.14))
    # sloped roof with rafters
    o.append(polygon([(0, 0), (1080, 0), (1080, 300 if close else 230), (0, 700 if close else 560)], "url(#%s-roof)" % uid, None, 0))
    o.append(line(0, 700 if close else 560, 1080, 300 if close else 230, "#070A10", 5))
    for x in range(70, 1120, 150):
        o.append(line(x, 0, x + 40, 700 - x * 0.40 if not close else 560 - x * 0.32, "#4A3120", 16, opacity=0.8))
    return o


def june_far():
    uid = "jf"
    o = _attic_bg(uid)
    # floor / landing with steps
    o.append(rect(0, 1500, 1080, 420, "url(#%s-floor)" % uid, stroke=None, sw=None))
    o.append(line(0, 1500, 1080, 1500, "#03060A", 4, opacity=0.8))
    for i, (sx, sy, sw_) in enumerate([(300, 1590, 480), (200, 1690, 680), (90, 1800, 900)]):
        o.append(rect(sx, sy, sw_, 16, "#3C5362", rx=5, stroke=None, sw=None, opacity=0.55))
        o.append(rect(sx, sy + 16, sw_, 100, "#0A121B", stroke=None, sw=None, opacity=0.7))
    # hanging bare bulb
    o.append(line(560, 0, 560, 252, "#05070C", 5))
    o.append(rect(548, 232, 24, 26, "#1A2030", rx=6, stroke="#05070C", sw=2))
    o.append(ellipse(560, 282, 19, 26, "#FFE9B8", "#B98A3E", 2.4))
    o.append(halo(uid + "-bulb", 560, 286, 360, AMBER_L, 0.40))
    o.append(halo(uid + "-moon", 170, 820, 620, GLOW, 0.26))
    # June on the landing
    o.append(ellipse(560, 1512, 170, 22, "#02050A", None, 0, opacity=0.55))
    o.append(halo(uid + "-jgl", 560, 900, 430, GLOW, 0.16))
    o.append(june_figure(560, 900, s=1.0, uid=uid + "-j"))
    o.append(linear_wash(uid + "-cool", [(0, GLOW, 0.10), (0.5, GLOW, 0.02), (1, GLOW, 0)], x1=0, y1=0.3, x2=1, y2=0.6))
    o.append(vignette(uid, 0.66, 0.46, 0.86))
    o.append(tag_top(1, uid=uid + "-tag"))
    return "".join(o)


def june_mid():
    uid = "jm"
    o = _attic_bg(uid, close=True)
    o.append(halo(uid + "-bulb", 150, 250, 380, AMBER_L, 0.36))
    o.append(line(150, 0, 150, 220, "#05070C", 6))
    o.append(ellipse(150, 256, 22, 30, "#FFE9B8", "#B98A3E", 2.6))
    o.append(halo(uid + "-moon", 880, 1020, 640, GLOW, 0.26))
    o.append(ellipse(540, 1840, 330, 44, "#02050A", None, 0, opacity=0.5))
    o.append(halo(uid + "-jgl", 540, 900, 600, GLOW, 0.16))
    o.append(june_figure(540, 900, s=1.78, uid=uid + "-j"))
    o.append(linear_wash(uid + "-cool", [(0, GLOW, 0.12), (0.5, GLOW, 0.02), (1, GLOW, 0)], x1=1, y1=0.4, x2=0.2, y2=0.7))
    o.append(vignette(uid, 0.66, 0.46, 0.86))
    o.append(tag_top(1, uid=uid + "-tag"))
    return "".join(o)


def june_eye():
    uid = "je"
    d = [grad_lin(uid + "-skin", [(0, "#F2F6F8"), (0.6, "#DCE4E8"), (1, "#B9C5CF")]),
         grad_lin(uid + "-hair", [(0, "#2A3047"), (0.55, "#171A26"), (1, "#0A0C14")]),
         grad_lin(uid + "-iris", [(0, "#8B78B0"), (0.55, J_IRIS), (1, J_IRIS_DK)]),
         grad_rad(uid + "-vig", [(0.5, "#0A0F16", 0.0), (1, "#060A10", 0.66)])]
    o = [defs(*d), rect(0, 0, 1080, 1920, "url(#%s-skin)" % uid, stroke=None, sw=None)]
    o.append(path("M 0,0 L 1080,0 L 1080,320 C 900,410 760,560 660,780 C 590,650 470,540 330,480 "
                  "C 220,432 110,420 0,440 Z", "url(#%s-hair)" % uid, "#070910", 5))
    o.append(path("M 0,440 C 120,760 180,1120 160,1920 L 0,1920 Z", "url(#%s-hair)" % uid, "#070910", 5))
    o.append(path("M 900,260 C 800,520 780,860 830,1180 C 850,1300 900,1460 980,1600 L 1080,1500 L 1080,280 Z",
                  "url(#%s-hair)" % uid, "#070910", 5, opacity=0.97))
    o.append(path("M 200,180 C 400,90 660,100 860,230", "none", J_HAIR_HI, 16, opacity=0.5))
    o.append(path("M 110,560 C 190,840 220,1120 196,1400", "none", J_HAIR_HI, 11, opacity=0.35))
    o.append(path("M 300,1180 C 440,1300 640,1296 790,1160 C 680,1250 450,1272 300,1180 Z", "#9EADBA", None, 0, opacity=0.6))
    scl = "M 250,990 C 340,760 650,720 800,950 C 690,1150 380,1170 250,990 Z"
    cid = uid + "-clip"
    o.append('<defs><clipPath id="%s"><path d="%s"/></clipPath></defs>' % (cid, scl))
    o.append(path(scl, "#FDFBF6", "#2A3440", 7))
    ix, iy = 560, 965
    iris = (circle(ix, iy, 152, "#1C1A2E", None, 0) + circle(ix, iy, 143, "url(#%s-iris)" % uid, None, 0) +
            circle(ix, iy, 58, "#07070C", None, 0) +
            path("M %s,%s A 112 112 0 0 1 %s,%s" % (ix - 104, iy + 16, ix + 104, iy - 6), "none", "#C0B0DC", 13, opacity=0.5) +
            circle(ix - 52, iy - 56, 40, "#FFFFFF", None, 0) + circle(ix + 68, iy + 50, 16, "#FFFFFF", None, 0, opacity=0.85) +
            circle(ix + 88, iy - 28, 11, AMBER_L, None, 0))
    o.append(g(iris, clip_path="url(#%s)" % cid))
    o.append(path("M 240,992 C 334,750 656,710 812,948", "none", "#121522", 24))
    o.append(path("M 262,1024 C 396,1180 690,1150 800,972", "none", "#2A3440", 12, opacity=0.9))
    for lx, ly, dx, dy in [(770, 812, 58, -56), (806, 878, 64, -30), (820, 946, 68, 2)]:
        o.append(line(lx, ly, lx + dx, ly + dy, "#121522", 16))
    o.append(path("M 280,680 C 440,560 700,580 880,740", "none", "#1A2030", 42))
    o.append(path("M 520,600 C 600,640 690,720 760,820", "none", J_HAIR_HI, 10, opacity=0.4))
    o.append(linear_wash(uid + "-cool", [(0, GLOW, 0.22), (0.5, GLOW, 0.05), (1, GLOW, 0)], x1=0, y1=1, x2=0.8, y2=0.2))
    o.append(rect(0, 0, 1080, 1920, "url(#%s-vig)" % uid, stroke=None, sw=None))
    o.append(vignette(uid, 0.62, 0.48, 0.88))
    o.append(tag_top(1, uid=uid + "-tag"))
    return "".join(o)


# ===========================================================================
#  FRIDGE RULE 2 REVEAL + CHOICE CARD
# ===========================================================================

def fridge_plain(rules=1, tag_scale=1.0, card2=True, magnet=True):
    uid = "fp"
    d = [grad_lin(uid + "-bg", [(0, "#2A3A45"), (0.5, "#1A2732"), (1, "#0B121A")]),
         grad_lin(uid + "-door", [(0, "#516470"), (0.42, "#374A53"), (1, "#1C2830")]),
         grad_lin(uid + "-sheen", [(0, "#FFFFFF", 0.10), (0.35, "#FFFFFF", 0.02), (1, "#FFFFFF", 0)])]
    o = [defs(*d), rect(0, 0, 1080, 1920, "url(#%s-bg)" % uid, stroke=None, sw=None)]
    o.append(rect(0, 220, 64, 1460, AMBER_L, stroke=None, sw=None, opacity=0.82))
    o.append(halo(uid + "-hl", 0, 900, 560, AMBER, 0.36))
    o.append(rect(76, 130, 940, 1840, "url(#%s-door)" % uid, rx=28, stroke="#05090F", sw=3.4))
    o.append(rect(112, 156, 92, 1790, "url(#%s-sheen)" % uid, rx=22, stroke=None, sw=None))
    o.append(path("M 80,160 L 80,1900", "none", AMBER_L, 9, opacity=0.42))
    o.append(line(102, 1086, 992, 1086, "#0A1018", 4, opacity=0.9) + line(102, 1092, 992, 1092, "#7E96A3", 2, opacity=0.3))
    o.append(rect(116, 320, 22, 240, "#111923", rx=11, stroke=None, sw=None) + rect(122, 330, 5, 220, "#75899A", rx=2, stroke=None, sw=None, opacity=0.45))
    o.append(rect(116, 1180, 22, 330, "#111923", rx=11, stroke=None, sw=None) + rect(122, 1190, 5, 310, "#75899A", rx=2, stroke=None, sw=None, opacity=0.45))
    o.append(circle(928, 220, 24, YELLOW, "#7A5A10", 2.2) + circle(928, 220, 8, "#C9971B", None, 0))
    o.append(g(rect(-21, -21, 42, 42, BLUE, rx=7, stroke="#23346E", sw=2.2), transform="translate(884,168) rotate(-8)"))
    if card2:
        o.append(halo(uid + "-chl", 610, 790, 500, AMBER_L, 0.32))
        o.append(place_card(card2_body(uid + "-c2"), 606, 800, s=1.52, rot=2, magnet=magnet))
    o.append(vignette(uid, 0.62, 0.46, 0.86))
    o.append(tag_top(rules, uid=uid + "-tag", scale=tag_scale))
    return "".join(o)


def card_lift_base():
    return fridge_plain(rules=1, tag_scale=1.0, card2=True, magnet=False)


def card2_reveal():
    return fridge_plain(rules=2, tag_scale=1.0, card2=True)


def card2_reveal_p():
    return fridge_plain(rules=2, tag_scale=1.13, card2=True)


def card1_token():
    """Token image for the animated lifting card: transparent canvas with card1 + shadow, 2x."""
    w, h = 440, 520
    d = defs(grad_lin("tk-pap", [(0, "#FAF2DF"), (0.55, "#F4E7CE"), (1, "#E9D8B6")]))
    body = g(card1_body("tk-c1"), transform="translate(36,44)")
    shadow = rect(36 + 14, 44 + 18, 300, 384, "#02050A", rx=14, stroke=None, sw=None, opacity=0.38)
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">%s%s%s</svg>'
           % (w * 2, h * 2, w, h, d, shadow, body))
    return svg


def magnet_token():
    """Token image for the red magnet overlay, 2x, transparent canvas 120x120 units."""
    body = magnet_svg(60, 60, 25)
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 120 120">%s%s</svg>'
            % (MG_DEF, body))


def card2_cu():
    uid = "c2c"
    d = [grad_lin(uid + "-bg", [(0, "#33444F"), (0.45, "#1E2B36"), (1, "#0B121A")])]
    o = [defs(*d), rect(0, 0, 1080, 1920, "url(#%s-bg)" % uid, stroke=None, sw=None)]
    o.append(polygon([(0, 300), (940, 0), (1080, 0), (0, 620)], "#FFFFFF", None, 0, opacity=0.04))
    o.append(polygon([(0, 1400), (1080, 940), (1080, 1240), (0, 1760)], AMBER_L, None, 0, opacity=0.06))
    o.append(halo(uid + "-hl", 480, 900, 680, AMBER_L, 0.30))
    o.append(place_card(card2_body(uid + "-c2"), 540, 920, s=2.2, rot=-1.2, magnet=True))
    o.append(vignette(uid, 0.6, 0.47, 0.86))
    o.append(tag_top(2, uid=uid + "-tag"))
    return "".join(o)


def _eyes_panel(eyes="open"):
    uid = "ch"
    x, y, w, h = 150, 372, 780, 270
    cid = uid + "-pclip"
    o = ['<defs><clipPath id="%s"><rect x="%s" y="%s" width="%s" height="%s" rx="40"/></clipPath></defs>' % (cid, x, y, w, h),
         rect(x + 10, y + 16, w, h, "#02050A", rx=42, stroke=None, sw=None, opacity=0.45)]
    inner = [rect(x, y, w, h, "#0F2229", stroke=None, sw=None),
             damask(uid + "-pd", 0.16),
             halo(uid + "-pgl", 480, 700, 380, GLOW, 0.28),
             sitter_defs(uid + "-hd")]
    # sitter's eyes from the same face model (eyes land at the panel centre y=507)
    inner.append(g(sitter_head(eyes=eyes, brows="raised", mouth="neutral", uid=uid + "-hd", braid=False, ears=False),
                   transform="translate(540, 526) scale(3.1)"))
    inner.append(rect(x, y, w, h, "#0A1A20", stroke=None, sw=None, opacity=0.08))
    o.append(g("".join(inner), clip_path="url(#%s)" % cid))
    o.append(rect(x, y, w, h, "none", rx=40, stroke=CREAM, sw=2.6, opacity=0.26))
    return "".join(o)


def choice_frame(stage="bg", eyes="open", a_s=1.0, vs_s=1.0, b_s=1.0, ban_s=1.0):
    uid = "ch"
    d = [grad_lin(uid + "-bg", [(0, "#152036"), (0.5, "#0C1220"), (1, "#06090F")]),
         grad_lin(uid + "-a", [(0, "#F59A48"), (0.55, "#E27329"), (1, "#BF5418")]),
         grad_lin(uid + "-b", [(0, "#6C8DEE"), (0.55, "#4A6AD0"), (1, "#31489E")]),
         grad_lin(uid + "-floor", [(0, "#04070D", 0.0), (1, "#02050A", 0.9)])]
    o = [defs(*d), rect(0, 0, 1080, 1920, "url(#%s-bg)" % uid, stroke=None, sw=None), damask(uid, 0.07)]
    o.append(halo(uid + "-top", 540, 560, 620, GLOW, 0.16))
    o.append(rect(0, 1500, 1080, 420, "url(#%s-floor)" % uid, stroke=None, sw=None))
    o.append(rect(0, 1500, 1080, 4, "#FFFFFF", stroke=None, sw=None, opacity=0.06))
    o.append(_eyes_panel(eyes))
    if stage in ("a", "vs", "b", "final"):
        ca = [rect(4, 10, 400, 470, "#02050A", rx=34, stroke=None, sw=None, opacity=0.42),
              rect(0, 0, 400, 470, "url(#%s-a)" % uid, rx=34, stroke="#1A0E06", sw=4),
              rect(10, 10, 380, 450, "none", rx=26, stroke="#FFD3A6", sw=3.5, opacity=0.55),
              text(200, 178, "RUN", size=116, fill=CREAM, font="Anton", stroke="#3A1A08", sw=7, ls=2),
              text(200, 268, "FOR THE", size=60, fill=CREAM, font="Anton", stroke="#3A1A08", sw=6, ls=1),
              text(200, 386, "DOOR", size=106, fill=CREAM, font="Anton", stroke="#3A1A08", sw=7, ls=2)]
        o.append(g("".join(ca), transform="translate(282, 1010) scale(%s) translate(-200, -235)" % (a_s if a_s > 0 else 0.001)))
    if stage in ("vs", "b", "final"):
        vs = (circle(6, 10, 76, "#02050A", None, 0, opacity=0.4) +
              circle(0, 0, 74, CREAM, "#1A1208", 4) + circle(0, 0, 62, "none", "#D8C5A4", 3) +
              text(0, 21, "VS", size=62, fill=INK, font="Anton", ls=1))
        o.append(g(vs, transform="translate(540, 1010) scale(%s)" % (vs_s if vs_s > 0 else 0.001)))
    if stage in ("b", "final"):
        cb = [rect(4, 10, 400, 470, "#02050A", rx=34, stroke=None, sw=None, opacity=0.42),
              rect(0, 0, 400, 470, "url(#%s-b)" % uid, rx=34, stroke="#0A1230", sw=4),
              rect(10, 10, 380, 450, "none", rx=26, stroke="#BCCBFF", sw=3.5, opacity=0.55),
              text(200, 162, "LET", size=110, fill=CREAM, font="Anton", stroke="#101A44", sw=7, ls=2),
              text(200, 264, "HER", size=86, fill=CREAM, font="Anton", stroke="#101A44", sw=6, ls=2),
              text(200, 390, "OUT", size=120, fill=CREAM, font="Anton", stroke="#101A44", sw=7, ls=2)]
        o.append(g("".join(cb), transform="translate(798, 1010) scale(%s) translate(-200, -235)" % (b_s if b_s > 0 else 0.001)))
    if stage == "final":
        ban = (text(6, 1366, "YOUR CALL:", size=54, fill="#000000", font="Anton", stroke="#000000", sw=9, ls=3, opacity=0.5) +
               text(540, 1360, "YOUR CALL:", size=54, fill=YELLOW, font="Anton", stroke="#140E06", sw=8, ls=3) +
               text(540, 1446, "COMMENT A OR B \u25bc", size=64, fill=CREAM, font="Anton", stroke="#140E06", sw=9, ls=2))
        o.append(g(ban, transform="translate(540, 1400) scale(%s) translate(-540, -1400)" % ban_s))
    o.append(vignette(uid, 0.6, 0.46, 0.88))
    return "".join(o)
