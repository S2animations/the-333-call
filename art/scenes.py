"""Shot scene builders for THE 3:33 CALL, part 1: core UI + kitchen / fridge / rule cards / choice card."""
import math

from lib import *
from sitter import *
from hall import *

HAND = "Bradley Hand"
INK = "#1C2436"
DARK = "#07080D"
CARD = "#F4E7CE"
CARD_SH = "#D8C5A4"
CARD_RED = "#B5332E"
CW, CH = 300, 384


def vignette(uid="v", op=0.62, cy=0.46, r=0.75):
    grad = rg(uid + "-vg", [(0.55, NIGHT0, 0.0), (1, NIGHT0, op)], cx=0.5, cy=cy, r=r)
    return "<defs>" + grad + "</defs>" + rect(0, 0, 1080, 1920, "url(#" + uid + "-vg)", stroke=None, sw=None)


def darken(op=0.5, col=DARK):
    return rect(0, 0, 1080, 1920, col, stroke=None, sw=None, opacity=op)


def tag_top(rules=1, time_badge=False, uid="tag", scale=1.0):
    """Black top-centre tag: red header HOUSE RULES + cream 1 RULE / 2 RULES. Shot 3 adds the 3:33 AM badge."""
    o = [rect(296, 60, 488, 158, "#0A0C12", rx=26, stroke=OUTLINE, sw=6),
         rect(322, 76, 436, 58, RED, rx=16, stroke=OUTLINE, sw=4),
         text(540, 118, "HOUSE RULES", size=36, fill=CREAM, font="Anton", ls=1.5),
         text(540, 197, "1 RULE" if rules == 1 else "2 RULES", size=58, fill=CREAM, font="Anton", ls=2)]
    if time_badge:
        o.append(rect(396, 234, 288, 78, "#141018", rx=39, stroke=YELLOW, sw=6))
        o.append(text(540, 288, "3:33 AM", size=44, fill=YELLOW, font="Anton", ls=2))
    body = "".join(o)
    if scale != 1.0:
        body = g(body, transform="translate(540,140) scale(" + str(scale) + ") translate(-540,-140)")
    return g(body, id=uid + "-tag")


def magnet_svg(cx, cy, r=24):
    return (ellipse(cx + 3, cy + 5, r * 1.15, r * 0.4, "#000000", None, 0, opacity=0.2) +
            circle(cx, cy, r, RED, OUTLINE, 5) +
            circle(cx, cy, r * 0.62, "none", "#7E1F1C", 3) +
            path("M %s,%s Q %s,%s %s,%s" % (cx - r * 0.55, cy - r * 0.15, cx - r * 0.35, cy - r * 0.6,
                                            cx + r * 0.1, cy - r * 0.62),
                 "none", "#E8756C", max(2, r * 0.16), opacity=0.85))


def card1_body(uid="c1", magnet=True):
    o = [rect(0, 0, CW, CH, CARD, rx=10, stroke=OUTLINE, sw=5),
         rect(7, 7, CW - 14, CH - 14, "none", rx=6, stroke=CARD_SH, sw=3),
         polygon([(CW - 36, 0), (CW, 36), (CW, 0)], CARD_SH, OUTLINE, 4)]
    o.append(g(text(CW / 2, 66, "HOUSE RULES", size=30, fill=CARD_RED, font=HAND, weight=700, ls=1.5),
               transform="rotate(-1.5 150 60)"))
    o.append(path("M 44,80 Q 90,74 150,80 T 256,77", "none", CARD_RED, 4.5))
    o.append(g(text(CW / 2, 152, "NEVER", size=50, fill=INK, font=HAND, weight=700, ls=1.5),
               transform="rotate(-1 150 140)"))
    o.append(g(text(CW / 2, 210, "ANSWER", size=50, fill=INK, font=HAND, weight=700, ls=1),
               transform="rotate(-0.5 150 198)"))
    o.append(g(text(CW / 2, 268, "THE LANDLINE.", size=37, fill=INK, font=HAND, weight=700),
               transform="rotate(-0.8 150 256)"))
    o.append(path("M 38,292 Q 92,286 150,292 T 262,289", "none", INK, 4, opacity=0.8))
    dood = rect(-15, -22, 30, 54, "none", rx=7, stroke=INK, sw=4)
    dood += line(-6, -14, 6, -14, INK, 3.5) + line(-4, 22, 4, 22, INK, 3.5)
    o.append(g(dood, transform="translate(150, 332) rotate(-10)"))
    o.append(path("M 122,312 L 180,360", "none", CARD_RED, 5))
    if magnet:
        o.append(magnet_svg(CW / 2, 6, 25))
    return "".join(o)


def card2_body(uid="c2", magnet=True):
    o = [rect(0, 0, CW, CH, CARD, rx=10, stroke=OUTLINE, sw=5),
         rect(7, 7, CW - 14, CH - 14, "none", rx=6, stroke=CARD_SH, sw=3),
         polygon([(CW - 36, 0), (CW, 36), (CW, 0)], CARD_SH, OUTLINE, 4),
         rect(62, 32, 176, 60, CARD_RED, rx=30, stroke=OUTLINE, sw=4),
         text(CW / 2, 74, "RULE #2", size=35, fill=CREAM, font="Anton", ls=2)]
    o.append(g(text(CW / 2, 170, "ANSWER IT.", size=46, fill=INK, font=HAND, weight=700, ls=1),
               transform="rotate(-1 150 158)"))
    o.append(g(text(CW / 2, 236, "LET HER OUT.", size=42, fill=INK, font=HAND, weight=700),
               transform="rotate(-0.5 150 224)"))
    o.append(path("M 40,258 Q 92,252 150,258 T 260,255", "none", INK, 4, opacity=0.8))
    door = rect(-22, -34, 44, 68, "none", rx=3, stroke=INK, sw=4)
    door += polygon([(22, -34), (44, -26), (44, 26), (22, 34)], "none", INK, 4)
    door += circle(30, 0, 3, INK, None, 0)
    o.append(g(door, transform="translate(126, 322)"))
    o.append(path("M 176,322 L 226,322 M 214,310 L 227,322 L 214,334", "none", CARD_RED, 5))
    if magnet:
        o.append(magnet_svg(CW / 2, 4, 24))
    return "".join(o)


def place_card(body, cx, cy, s=1.0, rot=0.0, uid=None, shadow=True):
    inner = rect(12, 14, CW, CH, "#000000", rx=12, stroke=None, sw=None, opacity=0.30) if shadow else ""
    inner += body
    tf = "translate(%s,%s) rotate(%s) scale(%s) translate(%s,%s)" % (cx, cy, rot, s, -CW / 2, -CH / 2)
    return g(inner, id=uid, transform=tf) if uid else g(inner, transform=tf)


def kitchen_defs(uid):
    d = [lg(uid + "-room", [(0, "#1C2130"), (0.55, "#121620"), (1, "#0A0C13")]),
         lg(uid + "-fridge", [(0, "#3C4A50"), (0.5, "#2E3A40"), (1, "#222B31")], x1=0, y1=0, x2=1, y2=0.2),
         rg(uid + "-halo", [(0, AMBER_L, 0.5), (0.55, AMBER, 0.16), (1, AMBER, 0)])]
    return "<defs>" + "".join(d) + "</defs>"


def kitchen_wide():
    uid = "k1"
    o = [kitchen_defs(uid), rect(0, 0, 1080, 1920, "url(#" + uid + "-room)", stroke=None, sw=None)]
    # upper cabinets (left)
    o.append(rect(70, 250, 360, 330, "#1D2534", rx=10, stroke=OUTLINE, sw=8))
    o.append(line(250, 250, 250, 580, OUTLINE, 6))
    o.append(rect(214, 380, 10, 70, "#5A6678", rx=5, stroke=OUTLINE, sw=4))
    o.append(rect(276, 380, 10, 70, "#5A6678", rx=5, stroke=OUTLINE, sw=4))
    # counter + base cabinets
    o.append(rect(0, 1148, 420, 40, "#3A4454", rx=6, stroke=OUTLINE, sw=8))
    o.append(rect(0, 1188, 400, 470, "#1A212E", stroke=OUTLINE, sw=8))
    o.append(line(0, 1345, 400, 1345, OUTLINE, 6))
    o.append(line(0, 1500, 400, 1500, OUTLINE, 6))
    o.append(rect(186, 1262, 60, 12, "#5A6678", rx=6, stroke=OUTLINE, sw=4))
    o.append(rect(120, 1058, 120, 90, "#232C3A", rx=16, stroke=OUTLINE, sw=8))
    o.append(path("M 240,1088 C 274,1092 274,1124 240,1128", "none", OUTLINE, 12))
    o.append(rect(150, 1040, 60, 18, "#232C3A", rx=8, stroke=OUTLINE, sw=6))
    # floors
    o.append(rect(0, 1572, 1080, 348, "#0B0D15", stroke=None, sw=None))
    o.append(line(0, 1572, 1080, 1572, OUTLINE, 8))
    # fridge with handles, magnets, note, card
    o.append(ellipse(760, 1560, 250, 30, "#000000", None, 0, opacity=0.45))
    o.append(rect(560, 430, 390, 1120, "url(#" + uid + "-fridge)", rx=18, stroke=OUTLINE, sw=9))
    o.append(rect(586, 448, 40, 1084, "#FFFFFF", rx=16, stroke=None, sw=None, opacity=0.05))
    o.append(line(568, 820, 942, 820, OUTLINE, 8))
    o.append(rect(586, 540, 18, 170, "#161D24", rx=9, stroke=OUTLINE, sw=6))
    o.append(rect(586, 900, 18, 260, "#161D24", rx=9, stroke=OUTLINE, sw=6))
    o.append(circle(860, 892, 22, YELLOW, OUTLINE, 6))
    o.append(rect(610, 905, 44, 44, BLUE, rx=8, stroke=OUTLINE, sw=6))
    o.append(g(rect(-52, -62, 104, 124, "#E9E2D2", rx=4, stroke=OUTLINE, sw=5) +
               line(-34, -36, 34, -36, "#7C8794", 5) + line(-34, -16, 34, -16, "#7C8794", 5) +
               line(-34, 4, 22, 4, "#7C8794", 5) + line(-34, 24, 30, 24, "#7C8794", 5),
               transform="translate(780, 1010) rotate(3)"))
    o.append(circle(780, 952, 13, RED, OUTLINE, 5))
    o.append(circle(766, 640, 200, "url(#" + uid + "-halo)", None, 0))
    o.append(place_card(card1_body(), 762, 640, s=0.78, rot=-3))
    # thin strip of hall light at far left + beam
    o.append(rect(0, 320, 70, 1252, "#0A0C12", stroke=None, sw=None))
    o.append(rect(60, 360, 16, 1160, AMBER_L, stroke=None, sw=None))
    o.append(circle(68, 900, 330, "url(#" + uid + "-halo)", None, 0, opacity=0.55))
    o.append(polygon([(64, 520), (64, 700), (660, 900), (640, 660)], AMBER_L, None, 0, opacity=0.10))
    o.append(vignette(uid + "-v", 0.62, 0.46, 0.78))
    o.append(tag_top(rules=1, uid=uid + "-tag"))
    return "".join(o)


def kitchen_fridge():
    uid = "k2"
    o = [kitchen_defs(uid), rect(0, 0, 1080, 1920, "url(#" + uid + "-room)", stroke=None, sw=None)]
    o.append(rect(96, 190, 888, 1900, "url(#" + uid + "-fridge)", rx=26, stroke=OUTLINE, sw=12))
    o.append(rect(140, 220, 60, 1800, "#FFFFFF", rx=24, stroke=None, sw=None, opacity=0.05))
    o.append(line(108, 1010, 972, 1010, OUTLINE, 11))
    o.append(rect(170, 520, 30, 280, "#161D24", rx=15, stroke=OUTLINE, sw=8))
    o.append(rect(170, 1100, 30, 380, "#161D24", rx=15, stroke=OUTLINE, sw=8))
    o.append(circle(830, 640, 30, YELLOW, OUTLINE, 7))
    o.append(circle(830, 640, 12, "#C9971B", None, 0))
    o.append(rect(268, 760, 60, 60, BLUE, rx=10, stroke=OUTLINE, sw=7, transform="rotate(-8 298 790)"))
    o.append(g(rect(-64, -76, 128, 152, "#E9E2D2", rx=5, stroke=OUTLINE, sw=6) +
               line(-42, -46, 42, -46, "#7C8794", 6) + line(-42, -22, 42, -22, "#7C8794", 6) +
               line(-42, 2, 26, 2, "#7C8794", 6) + line(-42, 26, 36, 26, "#7C8794", 6) +
               line(-42, 50, 16, 50, "#7C8794", 6),
               transform="translate(310, 960) rotate(-4)"))
    o.append(circle(310, 890, 16, RED, OUTLINE, 6))
    o.append(circle(590, 745, 340, "url(#" + uid + "-halo)", None, 0))
    o.append(place_card(card1_body(), 596, 752, s=1.3, rot=-2.5))
    o.append(rect(0, 260, 34, 1400, AMBER_L, stroke=None, sw=None, opacity=0.85))
    o.append(circle(30, 780, 280, "url(#" + uid + "-halo)", None, 0, opacity=0.6))
    o.append(polygon([(34, 500), (34, 980), (500, 1120), (500, 560)], AMBER_L, None, 0, opacity=0.09))
    o.append(vignette(uid + "-v", 0.58, 0.46, 0.8))
    o.append(tag_top(rules=1, uid=uid + "-tag"))
    return "".join(o)


def card1_close():
    uid = "k3"
    o = [kitchen_defs(uid), rect(0, 0, 1080, 1920, "url(#" + uid + "-room)", stroke=None, sw=None)]
    o.append(rect(0, 0, 150, 1920, "#1B232C", stroke=None, sw=None, opacity=0.8))
    o.append(rect(0, 280, 30, 1400, AMBER_L, stroke=None, sw=None, opacity=0.85))
    o.append(line(150, 0, 150, 1920, OUTLINE, 10, opacity=0.6))
    o.append(circle(500, 880, 560, "url(#" + uid + "-halo)", None, 0))
    o.append(place_card(card1_body(), 540, 880, s=2.5, rot=-1.5))
    o.append(polygon([(30, 300), (30, 900), (420, 1000), (420, 380)], AMBER_L, None, 0, opacity=0.08))
    o.append(vignette(uid + "-v", 0.5, 0.48, 0.82))
    o.append(tag_top(rules=1, uid=uid + "-tag"))
    return "".join(o)


def fridge_lift():
    uid = "k4"
    o = [kitchen_defs(uid), rect(0, 0, 1080, 1920, "url(#" + uid + "-room)", stroke=None, sw=None)]
    o.append(rect(96, 190, 888, 1900, "url(#" + uid + "-fridge)", rx=26, stroke=OUTLINE, sw=12))
    o.append(rect(140, 220, 60, 1800, "#FFFFFF", rx=24, stroke=None, sw=None, opacity=0.05))
    o.append(line(108, 1010, 972, 1010, OUTLINE, 11))
    o.append(circle(610, 820, 430, "url(#" + uid + "-halo)", None, 0, opacity=0.9))
    o.append(place_card(card2_body(), 650, 900, s=1.25, rot=2))
    o.append(place_card(card1_body(magnet=False), 330, 430, s=1.2, rot=-26))
    o.append(path("M 470,760 Q 520,800 580,790", "none", "#000000", 10, opacity=0.25))
    o.append(rect(0, 300, 30, 1300, AMBER_L, stroke=None, sw=None, opacity=0.8))
    o.append(vignette(uid + "-v", 0.58, 0.46, 0.8))
    o.append(tag_top(rules=1, uid=uid + "-tag"))
    return "".join(o)


def fridge_second(uid="s12_2", tag_scale=1.0):
    o = [kitchen_defs(uid), rect(0, 0, 1080, 1920, "url(#" + uid + "-room)", stroke=None, sw=None)]
    o.append(rect(96, 190, 888, 1900, "url(#" + uid + "-fridge)", rx=26, stroke=OUTLINE, sw=12))
    o.append(rect(140, 220, 60, 1800, "#FFFFFF", rx=24, stroke=None, sw=None, opacity=0.05))
    o.append(line(108, 1010, 972, 1010, OUTLINE, 11))
    o.append(circle(590, 730, 460, "url(#" + uid + "-halo)", None, 0))
    o.append(place_card(card1_body(magnet=False), 150, 620, s=0.95, rot=-32))
    o.append(place_card(card2_body(), 590, 730, s=1.36, rot=1.5))
    o.append(rect(0, 300, 30, 1300, AMBER_L, stroke=None, sw=None, opacity=0.8))
    o.append(vignette(uid + "-v", 0.56, 0.46, 0.8))
    o.append(tag_top(rules=2, uid=uid + "-tag", scale=tag_scale))
    return "".join(o)


def handwriting_cu():
    uid = "k5"
    o = [kitchen_defs(uid), rect(0, 0, 1080, 1920, "url(#" + uid + "-room)", stroke=None, sw=None)]
    o.append(rect(96, 190, 888, 1900, "url(#" + uid + "-fridge)", rx=26, stroke=OUTLINE, sw=12))
    o.append(rect(140, 220, 60, 1800, "#FFFFFF", rx=24, stroke=None, sw=None, opacity=0.05))
    o.append(circle(540, 900, 600, "url(#" + uid + "-halo)", None, 0))
    o.append(place_card(card2_body(), 540, 900, s=2.3, rot=-1.2))
    o.append(vignette(uid + "-v", 0.5, 0.48, 0.84))
    o.append(tag_top(rules=2, uid=uid + "-tag"))
    return "".join(o)


def card2_close(uid="s13_1", tight=False):
    o = [kitchen_defs(uid), rect(0, 0, 1080, 1920, "url(#" + uid + "-room)", stroke=None, sw=None)]
    o.append(rect(60, 120, 960, 1900, "url(#" + uid + "-fridge)", rx=30, stroke=OUTLINE, sw=12))
    o.append(circle(540, 880, 640, "url(#" + uid + "-halo)", None, 0))
    o.append(place_card(card2_body(), 540, 860 if tight else 880, s=3.05 if tight else 2.6, rot=-1.4))
    o.append(vignette(uid + "-v", 0.5, 0.48, 0.84))
    return "".join(o)


def _eyes_panel(eyes, uid="ch"):
    E = {"open": "open", "looking-left": "left", "looking-right": "right", "closed": "closed"}[eyes]
    o = ['<defs><clipPath id="' + uid + '-pclip"><rect x="180" y="230" width="720" height="420" rx="40"/></clipPath></defs>',
         rect(176, 226, 728, 428, "#101A22", rx=44, stroke=OUTLINE, sw=10)]
    inner = rect(180, 230, 720, 420, "#13252B", stroke=None, sw=None)
    inner += rect(180, 230, 720, 420, "url(#hall-diamond)", stroke=None, sw=None, opacity=0.22)
    inner += sitter_face(eyes=E, mouth="neutral", brows="neutral", cx=540, cy=470, s=2.2, uid=uid + "-face", cardigan=False)
    o.append(g(inner, clip_path="url(#" + uid + "-pclip)"))
    o.append(rect(180, 600, 720, 50, "#000000", stroke=None, sw=None, opacity=0.18))
    return "".join(o)


def choice_frame(stage="bg", eyes="open", a_s=1.0, vs_s=1.0, b_s=1.0, ban_s=1.0):
    uid = "ch"
    d = [lg(uid + "-bg", [(0, "#151B2B"), (0.5, "#0C0F19"), (1, "#07080D")]),
         lg(uid + "-a", [(0, "#F2913F"), (1, "#CF5E1D")]),
         lg(uid + "-b", [(0, "#6384E4"), (1, "#3550A8")]),
         '<pattern id="' + uid + '-dia" width="120" height="150" patternUnits="userSpaceOnUse">'
         '<path d="M 60,0 L 120,75 L 60,150 L 0,75 Z" fill="none" stroke="' + TEAL_L + '" stroke-width="4"/>'
         '<path d="M 60,52 L 82,75 L 60,98 L 38,75 Z" fill="' + TEAL_L + '" opacity="0.5"/></pattern>']
    o = ["<defs>" + "".join(d) + "</defs>", rect(0, 0, 1080, 1920, "url(#" + uid + "-bg)", stroke=None, sw=None)]
    o.append(rect(0, 0, 1080, 1920, "url(#" + uid + "-dia)", stroke=None, sw=None, opacity=0.08))
    o.append(polygon([(0, 1560), (1080, 1560), (1080, 1920), (0, 1920)], "#05060A", None, 0, opacity=0.8))
    o.append(vignette(uid + "-v", 0.45, 0.48, 0.82))
    o.append(_eyes_panel(eyes, uid))

    if stage in ("a", "vs", "b", "final"):
        ca = [rect(0, 0, 400, 470, "url(#" + uid + "-a)", rx=34, stroke=OUTLINE, sw=9),
              rect(12, 12, 376, 446, "none", rx=24, stroke="#FFC58A", sw=4, opacity=0.55),
              text(200, 176, "RUN", size=118, fill=CREAM, font="Anton", stroke=OUTLINE, sw=8, ls=2),
              text(200, 268, "FOR THE", size=62, fill=CREAM, font="Anton", stroke=OUTLINE, sw=6, ls=1),
              text(200, 384, "DOOR", size=108, fill=CREAM, font="Anton", stroke=OUTLINE, sw=8, ls=2)]
        o.append(g("".join(ca), transform="translate(282, 985) scale(" + str(a_s if a_s > 0 else 0.001) + ") translate(-200, -235)"))
    if stage in ("vs", "b", "final"):
        vs = (circle(0, 0, 78, CREAM, OUTLINE, 9) + circle(0, 0, 64, "none", "#D8C5A4", 4) +
              text(0, 23, "VS", size=64, fill=INK, font="Anton", ls=1))
        o.append(g(vs, transform="translate(540, 985) scale(" + str(vs_s if vs_s > 0 else 0.001) + ")"))
    if stage in ("b", "final"):
        cb = [rect(0, 0, 400, 470, "url(#" + uid + "-b)", rx=34, stroke=OUTLINE, sw=9),
              rect(12, 12, 376, 446, "none", rx=24, stroke="#A9BEFF", sw=4, opacity=0.55),
              text(200, 160, "LET", size=112, fill=CREAM, font="Anton", stroke=OUTLINE, sw=8, ls=2),
              text(200, 264, "HER", size=88, fill=CREAM, font="Anton", stroke=OUTLINE, sw=7, ls=2),
              text(200, 390, "OUT", size=122, fill=CREAM, font="Anton", stroke=OUTLINE, sw=8, ls=2)]
        o.append(g("".join(cb), transform="translate(798, 985) scale(" + str(b_s if b_s > 0 else 0.001) + ") translate(-200, -235)"))
    if stage == "final":
        ban = (text(540, 1350, "YOUR CALL:", size=54, fill=YELLOW, font="Anton", stroke=OUTLINE, sw=10, ls=3) +
               text(540, 1438, "COMMENT A OR B \u25bc", size=64, fill=CREAM, font="Anton", stroke=OUTLINE, sw=11, ls=2))
        o.append(g(ban, transform="translate(540,1395) scale(" + str(ban_s) + ") translate(-540,-1395)"))
    return "".join(o)
