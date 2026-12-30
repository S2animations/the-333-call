"""Shot scene builders for THE 3:33 CALL, part 2a: hall, wall phone, clock, sitter shots, photo frame."""
import math
import random

from lib import *
from sitter import *
from hall import *
from scenes import vignette, darken, tag_top, place_card, card2_body, HAND, INK, DARK, CW, CH


def teal_wall(uid="w", pat=1.0, wainscot_y=None, dark_top=True):
    o = [hall_defs("hall"), rect(0, 0, 1080, 1920, WALL, stroke=None, sw=None)]
    if pat == 1.0:
        o.append(rect(0, 0, 1080, 1920, "url(#hall-diamond)", stroke=None, sw=None, opacity=0.34))
    else:
        o.append(g(rect(0, 0, 1080 / pat, 1920 / pat, "url(#hall-diamond)", stroke=None, sw=None, opacity=0.34),
                   transform="scale(" + str(pat) + ")"))
    if dark_top:
        o.append(polygon([(0, 0), (1080, 0), (1080, 200), (0, 260)], NIGHT0, None, 0, opacity=0.55))
    if wainscot_y:
        o.append(rect(0, wainscot_y, 1080, 28, "#335A5C", stroke=OUTLINE, sw=6))
        o.append(rect(0, wainscot_y + 28, 1080, 1920 - wainscot_y, "#254749", stroke=None, sw=None))
    return "".join(o)

def halo(uid, cx, cy, r, col=PHONE, op=0.5):
    grad = rg(uid + "-halo", [(0, col, op), (0.45, col, op * 0.36), (1, col, 0.0)])
    return "<defs>" + grad + "</defs>" + circle(cx, cy, r, "url(#" + uid + "-halo)", None, 0)

def hall_behind_sitter():
    uid = "hb"
    o = [hall_background(uid="hall"),
         wall_phone(764, 722, 0.98, uid=uid + "-ph", screen="dim", cord=True, cord_n=12, tag=True),
         sitter_back(cx=410, cy=840, s=1.72, uid=uid + "-sb", glow=True, phone=True),
         polygon([(0, 1500), (1080, 1420), (1080, 1920), (0, 1920)], "#07080D", None, 0, opacity=0.55),
         vignette(uid + "-v", 0.55, 0.45, 0.78),
         tag_top(rules=1, uid=uid + "-tag")]
    return "".join(o)

def hall_phone_shot(uid="s02_2", zoom=2.4, cx=590, cy=760):
    o = [teal_wall(uid + "-w", pat=1.6, dark_top=False),
         halo(uid + "-g", cx, cy - 60, 620, PHONE, 0.3),
         g(wall_phone(0, 0, 0.98, uid=uid + "-phone", screen="dim", cord=True, cord_n=12, tag=True),
           transform="translate(%s,%s) scale(%s)" % (cx, cy, zoom)),
         darken(0.18, "#05060A"),
         vignette(uid + "-v", 0.66, 0.45, 0.8),
         tag_top(rules=1, uid=uid + "-tag")]
    return "".join(o)

def clock_cu():
    uid = "ck"
    o = [teal_wall(uid + "-w", pat=1.4, dark_top=False),
         halo(uid + "-g", 540, 850, 540, AMBER_L, 0.34),
         g(wall_clock(340, 430, r=78, hour=3, minute=33, uid=uid + "-clk"),
           transform="translate(540, 840) scale(4.7) translate(-340, -430)"),
         vignette(uid + "-v", 0.58, 0.46, 0.8),
         tag_top(rules=1, time_badge=True, uid=uid + "-tag")]
    return "".join(o)

def bell_cu(uid="s03_2", dx=-24, dy=-6, variant=0):
    b = "%s-bell" % uid
    d = [lg(b + "-gold", [(0, "#F4BC60"), (0.55, "#C98F3A"), (1, "#8E5E24")]),
         rg(b + "-lamp", [(0, ALERT, 0.8), (0.5, ALERT, 0.3), (1, ALERT, 0)])]
    o = [teal_wall(uid + "-w", pat=1.7, dark_top=False), "<defs>" + "".join(d) + "</defs>"]
    o.append(g(rect(150, 330, 780, 1160, "#283040", rx=64, stroke=OUTLINE, sw=10) +
               rect(196, 362, 688, 30, "#343E51", rx=15, stroke=None, sw=None) +
               rect(214, 392, 652, 190, "#0C1218", rx=22, stroke=OUTLINE, sw=8) +
               text(540, 442, "CALLER ID", size=26, fill="#3F6370", weight=800, ls=5) +
               text(540, 536, "--:--", size=76, fill="#243B44", weight=800) +
               rect(214, 620, 652, 470, "#0B0F16", rx=40, stroke=OUTLINE, sw=8) +
               text(250, 672, "RINGER", size=20, fill="#3F6370", weight=800, anchor="start", ls=4),
               transform="translate(0, 0)"))
    # two brass bells + striker, shifted by the shake offset
    sx, sy = dx * 1.4, dy * 1.4
    for bx in (395, 685):
        o.append(g(circle(0, 0, 120, "url(#" + b + "-gold)", OUTLINE, 9) +
                    circle(0, 0, 82, "none", "#8E5E24", 6, opacity=0.7) +
                    circle(0, 0, 18, "#5E3D16", OUTLINE, 6) +
                    path("M -80,-52 C -56,-96 -6,-110 34,-96", "none", "#FFE2A8", 10, opacity=0.8),
                   transform="translate(%s,%s)" % (bx + sx, 855 + sy)))
    o.append(g(circle(0, 0, 36, "#3A4356", OUTLINE, 8) + circle(0, 0, 14, "#5A687F", None, 0),
               transform="translate(%s,%s)" % (540 + dx * 1.8, 855 + dy * 1.8)))
    for sgn in (-1, 1):
        o.append(f'<path d="M {540 + sgn * (110 + abs(sx))},740 Q {540 + sgn * (156 + abs(sx))},855 {540 + sgn * (110 + abs(sx))},970" '
                 f'fill="none" stroke="{YELLOW}" stroke-width="10" stroke-linecap="round" opacity="0.7"/>')
    # keypad hint
    for i in range(12):
        kx = 280 + (i % 3) * 240
        ky = 1160 + (i // 3) * 84
        o.append(rect(kx - 96, ky - 30, 192, 60, "#333C4E", rx=14, stroke=OUTLINE, sw=6))
    # RING lamp
    lx, ly = 870, 480
    if variant:
        o.append(circle(lx, ly, 90, "url(#" + b + "-lamp)", None, 0))
        o.append(circle(lx, ly, 22, ALERT, OUTLINE, 6))
        o.append(text(lx, ly + 58, "RING", size=26, fill=YELLOW, font="Anton", ls=2))
    else:
        o.append(circle(lx, ly, 22, "#4A1F1E", OUTLINE, 6))
    o.append(vignette(uid + "-v", 0.56, 0.46, 0.82))
    o.append(tag_top(rules=1, time_badge=True, uid=uid + "-tag"))
    return "".join(o)

def profile_wide(eyes="wide"):
    uid = "pw"
    o = [teal_wall(uid + "-w", pat=1.5, wainscot_y=1380),
         halo(uid + "-g", 640, 800, 580, PHONE, 0.42),
         sitter_profile(cx=520, cy=960, s=2.15, facing="right", eyes=eyes, mouth="worried", brows="worried",
                        uid=uid + "-p", handset=True, glow=True),
         vignette(uid + "-v", 0.62, 0.42, 0.8),
         tag_top(rules=1, uid=uid + "-tag")]
    return "".join(o)

def handset_glow_cu():
    uid = "hg"
    o = [teal_wall(uid + "-w", pat=2.0, dark_top=False),
         halo(uid + "-g", 510, 900, 560, PHONE, 0.5),
         sitter_profile(cx=560, cy=900, s=4.6, facing="right", eyes="wide", mouth="worried", brows="worried",
                        uid=uid + "-p", handset=True, glow=True),
         vignette(uid + "-v", 0.6, 0.46, 0.82),
         tag_top(rules=1, uid=uid + "-tag")]
    return "".join(o)

def hall_wall_teal(uid="s04_3", closer=False):
    o = [teal_wall(uid + "-w", pat=2.4 if closer else 1.35, wainscot_y=None if closer else 1330)]
    if closer:
        o.append(halo(uid + "-wh", 540, 900, 560, PHONE, 0.5))
        for r, sw_, op, dash in [(220, 18, 0.8, "240 180"), (340, 14, 0.55, "300 220"), (460, 12, 0.34, "360 260")]:
            o.append(circle(540, 900, r, "none", PHONE, sw_, opacity=op, stroke_dasharray=dash,
                            transform="rotate(%s 540 900)" % (-90 if r == 220 else (-60 if r == 340 else -30))))
        for x, y in [(330, 640), (760, 660), (250, 1140), (820, 1120)]:
            o.append(circle(x, y, 10, PHONE, None, 0, opacity=0.5))
    else:
        o.append(circle(540, 1050, 500, "url(#" + uid + "-w-glow)", None, 0, opacity=0.5) if False else "")
        o.append(halo(uid + "-g", 540, 1050, 500, PHONE, 0.22))
    o.append(vignette(uid + "-v", 0.6, 0.46, 0.8))
    o.append(tag_top(rules=1, uid=uid + "-tag"))
    return "".join(o)

def dark_room():
    uid = "dr"
    d = [lg(uid + "-bg", [(0, "#0E1119"), (1, "#06070C")]),
         rg(uid + "-glow", [(0, PHONE, 0.85), (0.35, PHONE, 0.35), (1, PHONE, 0)])]
    o = ["<defs>" + "".join(d) + "</defs>", rect(0, 0, 1080, 1920, "url(#" + uid + "-bg)", stroke=None, sw=None)]
    o.append(rect(90, 380, 240, 420, "#141B2A", rx=6, stroke=OUTLINE, sw=8))
    o.append(line(210, 380, 210, 800, OUTLINE, 6) + line(90, 590, 330, 590, OUTLINE, 6))
    o.append(rect(104, 394, 92, 182, "#1E2A3E", stroke=None, sw=None))
    o.append(sitter_profile(cx=560, cy=950, s=2.35, facing="right", eyes="wide", mouth="worried", brows="worried",
                            uid=uid + "-p", handset=True, glow=False))
    o.append(darken(0.86, "#05060B"))
    hx, hy = 560 - 12 * 2.35, 950 - 8 * 2.35
    o.append(circle(hx + 10, hy, 440, "url(#" + uid + "-glow)", None, 0))
    gp = ellipse(hx, hy - 40, 33, 42, "#EAF4FC", "#101826", 5, transform="rotate(10 %s %s)" % (hx, hy))
    gp += ellipse(hx + 22, hy + 44, 29, 38, "#EAF4FC", "#101826", 5, transform="rotate(10 %s %s)" % (hx, hy))
    gp += rect(hx - 6, hy - 32, 26, 94, "#CFE3F2", rx=12, stroke="#101826", sw=5,
               transform="rotate(10 %s %s)" % (hx, hy))
    o.append(gp)
    o.append(path("M 740,760 C 800,800 836,856 846,930", "none", PHONE, 9, opacity=0.5))
    o.append(vignette(uid + "-v", 0.7, 0.46, 0.8))
    o.append(tag_top(rules=1, uid=uid + "-tag"))
    return "".join(o)

def floor_glow():
    uid = "fg"
    d = [lg(uid + "-floor", [(0, "#0E121C"), (1, "#06070C")]),
         rg(uid + "-pool", [(0, "#EAF4FC", 0.62), (0.45, PHONE, 0.34), (1, PHONE, 0.0)])]
    o = ["<defs>" + "".join(d) + "</defs>", rect(0, 0, 1080, 1920, "url(#" + uid + "-floor)", stroke=None, sw=None)]
    apex = (540, 160)
    ks = list(range(-9, 10))
    for i in range(len(ks) - 1):
        k1, k2 = ks[i], ks[i + 1]
        fill = "#121726" if i % 2 == 0 else "#0E1320"
        o.append(polygon([apex, (540 + k2 * 150, 1920), (540 + k1 * 150, 1920)], fill, "#070910", 7))
    for y, sw_ in [(700, 4), (880, 5), (1040, 6), (1190, 7), (1330, 8), (1480, 9), (1640, 10), (1800, 11)]:
        o.append(line(0, y, 1080, y, "#070910", sw_, opacity=0.8))
    o.append(ellipse(540, 1180, 420, 250, "url(#" + uid + "-pool)", None, 0))
    o.append(ellipse(540, 1180, 300, 170, PHONE, None, 0, opacity=0.14))
    o.append(ellipse(540, 1250, 320, 95, "#05060A", None, 0, opacity=0.5, transform="rotate(-18 540 1250)"))
    hs = [ellipse(-96, 0, 58, 105, "#1C2330", OUTLINE, 8), ellipse(96, 12, 58, 105, "#1C2330", OUTLINE, 8),
          rect(-38, -250, 76, 500, "#232C3A", rx=38, stroke=OUTLINE, sw=8),
          path("M -20,-210 L -20,190", "none", "#4C566B", 8, opacity=0.9),
          ellipse(-100, -20, 30, 54, "#0F141E", OUTLINE, 5), ellipse(92, -8, 30, 54, "#0F141E", OUTLINE, 5),
          path("M -46,-168 C -20,-196 20,-196 46,-168", "none", PHONE, 8, opacity=0.6)]
    o.append(g("".join(hs), transform="translate(500, 1210) rotate(-64) scale(0.92)"))
    o.append(vignette(uid + "-v", 0.62, 0.48, 0.82))
    o.append(tag_top(rules=1, uid=uid + "-tag"))
    return "".join(o)

def photo_wall():
    uid = "pw2"
    o = [teal_wall(uid + "-w", pat=1.35, wainscot_y=1300),
         halo(uid + "-spot", 540, 920, 620, AMBER_L, 0.42)]
    ph = hall_photo(510, 700, 300, 236, uid=uid + "-ph") + rect(30, 36, 330, 270, "#000000", rx=10, stroke=None, sw=None, opacity=0.22)
    o.append(g(ph, transform="translate(540, 930) scale(1.95) translate(-510, -700)"))
    o.append(vignette(uid + "-v", 0.58, 0.46, 0.8))
    o.append(tag_top(rules=1, uid=uid + "-tag"))
    return "".join(o)

def pop_pill(cx, cy, label, fill, col, s=1.0, size=46):
    if not s or s <= 0:
        return ""
    w = int(len(label) * size * 0.58 + 68)
    h = 86
    body = rect(-w / 2, -h / 2, w, h, fill, rx=h / 2, stroke=OUTLINE, sw=6)
    body += text(0, 15, label, size=size, fill=col, font="Anton", ls=1)
    return g(body, transform="translate(%s,%s) scale(%s)" % (cx, cy, s))

def photo_frame(uid="s06", tag1_s=0.0, tag2_s=0.0, closer=False):
    o = [teal_wall(uid + "-w", pat=1.25 if closer else 1.5),
         halo(uid + "-spot", 540, 920, 640, AMBER_L, 0.42)]
    s = 3.55 if closer else 2.85
    cy = 930 if closer else 900
    o.append(g(hall_photo(510, 700, 300, 236, uid=uid + "-ph"),
               transform="translate(540,%s) scale(%s) translate(-510,-700)" % (cy, s)))
    if tag1_s:
        o.append(pop_pill(282 if closer else 288, 590 if closer else 600, "FAMILY 4", ORANGE, CREAM, tag1_s))
    if tag2_s:
        o.append(pop_pill(800 if closer else 792, 590 if closer else 600, "PHOTO 5", YELLOW, INK, tag2_s))
    o.append(vignette(uid + "-v", 0.56, 0.46, 0.82))
    o.append(tag_top(rules=1, uid=uid + "-tag"))
    return "".join(o)


from scenes_june import *  # noqa: E402,F401,F403
from scenes_hall2 import *  # noqa: E402,F401,F403
