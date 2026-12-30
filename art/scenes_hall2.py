"""Shot scene builders for THE 3:33 CALL, part 2b: photo, scratches, caller-ID phone, sitter close-ups, handset, back hall, mirror."""
import math
import random

from lib import *
from sitter import *
from hall import *
from scenes import vignette, darken, tag_top, place_card, card2_body, HAND, INK, DARK, CW, CH
from scenes_june import *


def fifth_ecu():
    uid = "fe"
    d = [lg(uid + "-paper", [(0, "#E6D5B4"), (1, "#BFAA84")], x1=0, y1=0, x2=0.2, y2=1),
         rg(uid + "-vg", [(0.55, "#3A2A1A", 0.0), (1, "#3A2A1A", 0.55)])]
    o = ["<defs>" + "".join(d) + "</defs>", rect(0, 0, 1080, 1920, "url(#" + uid + "-paper)", stroke=None, sw=None)]
    for i in range(6):
        o.append(line(60 + i * 190, 0, 40 + i * 190, 1920, "#B39C74", 3, opacity=0.25))
    o.append(path("M 540,420 C 790,420 930,610 908,860 C 896,1040 928,1260 884,1500 L 722,1500 C 762,1290 762,1080 742,930 "
                  "C 722,780 662,672 540,642 C 418,672 358,780 338,930 C 318,1080 318,1290 358,1500 L 196,1500 "
                  "C 152,1260 184,1040 172,860 C 150,610 290,420 540,420 Z", JHAIR, OUTLINE, 11))
    o.append(path("M 330,600 C 400,510 500,480 600,498", "none", JHAIR_HI, 10))
    o.append(path("M 540,640 C 662,640 742,730 742,860 C 742,984 690,1114 600,1184 C 570,1208 510,1208 480,1184 "
                  "C 390,1114 338,984 338,860 C 338,730 418,640 540,640 Z", "#EDDCC9", OUTLINE, 10))
    o.append(path("M 742,860 C 742,984 690,1114 600,1184 C 620,1100 640,980 630,860 C 622,760 590,690 530,656 "
                  "C 640,640 742,720 742,860 Z", "#D8C3AC", None, 0))
    o.append(path("M 350,760 C 360,640 440,560 540,556 C 640,552 716,616 732,740 C 690,680 630,656 570,664 "
                  "C 520,672 470,700 440,760 C 420,740 390,730 350,760 Z", JHAIR, OUTLINE, 10))
    sclera = "M 398,872 C 420,832 480,826 514,866 C 486,902 428,906 398,872 Z"
    o.append(path(sclera, "#FBF6EC", OUTLINE, 8))
    o.append('<defs><clipPath id="' + uid + '-clip"><path d="' + sclera + '"/></clipPath></defs>')
    iris = (circle(456, 866, 26, "#2C2132", OUTLINE, 6) + circle(456, 866, 12, "#0C0A10", None, 0) +
            circle(446, 856, 8, CREAM, None, 0) + circle(468, 878, 3.5, YELLOW, None, 0))
    o.append(g(iris, clip_path="url(#" + uid + "-clip)"))
    o.append(path("M 394,872 C 418,830 482,822 520,866", "none", OUTLINE, 9))
    o.append(path("M 402,850 Q 452,824 506,846", "none", JHAIR, 15))
    o.append(path("M 420,900 Q 458,912 496,894", "none", "#CDB9A4", 6))
    scratches = [((560, 690), (700, 1170), 22), ((700, 700), (580, 1180), 18), ((620, 680), (760, 1080), 16),
                 ((760, 780), (600, 1160), 20), ((540, 760), (660, 1210), 17), ((680, 860), (540, 1220), 19),
                 ((790, 900), (640, 1240), 15), ((580, 900), (700, 1290), 14), ((520, 720), (520, 1200), 13),
                 ((640, 640), (800, 900), 16), ((600, 1080), (770, 1220), 15), ((545, 1000), (700, 1120), 12),
                 ((500, 1150), (660, 1310), 14), ((740, 1000), (820, 1300), 12)]
    for (x1, y1), (x2, y2), w in scratches:
        o.append(line(x1 + 6, y1 + 8, x2 + 6, y2 + 8, "#1B1621", w * 0.9, opacity=0.75))
        o.append(line(x1, y1, x2, y2, "#F6EEDC", w, opacity=0.95))
        o.append(line(x1 + 2, y1 - 3, x2 + 2, y2 - 3, "#FFFFFF", max(2, w * 0.3), opacity=0.6))
    o.append(line(372, 800, 420, 840, "#1B1621", 12, opacity=0.7) + line(370, 794, 418, 834, "#F6EEDC", 13))
    o.append(line(500, 836, 548, 900, "#1B1621", 12, opacity=0.7) + line(496, 832, 544, 896, "#F6EEDC", 13))
    o.append(rect(0, 0, 1080, 1920, "url(#" + uid + "-vg)", stroke=None, sw=None))
    o.append(rect(46, 46, 988, 1828, "none", rx=10, stroke="#3A2A1A", sw=8, opacity=0.35))
    o.append(tag_top(rules=1, uid=uid + "-tag"))
    return "".join(o)

def scratches_macro():
    uid = "sm"
    d = [lg(uid + "-paper", [(0, "#E8D7B7"), (1, "#B9A27A")], x1=0, y1=0, x2=0.25, y2=1),
         rg(uid + "-vg", [(0.5, "#3A2A1A", 0.0), (1, "#2A1E12", 0.6)])]
    o = ["<defs>" + "".join(d) + "</defs>", rect(0, 0, 1080, 1920, "url(#" + uid + "-paper)", stroke=None, sw=None)]
    for i in range(8):
        o.append(line(i * 160 - 40, 0, i * 160 + 60, 1920, "#B39C74", 4, opacity=0.28))
    sclera = "M 40,1380 C 120,1300 250,1290 320,1370 C 250,1440 130,1450 40,1380 Z"
    o.append(path(sclera, "#FBF6EC", OUTLINE, 12))
    o.append(circle(210, 1356, 52, "#2C2132", OUTLINE, 10) + circle(210, 1356, 24, "#0C0A10", None, 0) +
             circle(190, 1336, 15, CREAM, None, 0))
    o.append(path("M 30,1382 C 114,1294 256,1284 332,1372", "none", OUTLINE, 14))
    rnd = random.Random(7)
    for i in range(16):
        x1 = rnd.randint(-80, 1020)
        y1 = rnd.randint(-40, 1500)
        ang = rnd.choice([-58, -42, 48, 62, -70]) + rnd.uniform(-6, 6)
        L = rnd.randint(520, 1150)
        x2 = x1 + L * math.cos(math.radians(ang))
        y2 = y1 + L * math.sin(math.radians(ang))
        w = rnd.choice([26, 34, 42, 50, 60])
        o.append(line(x1 + 10, y1 + 14, x2 + 10, y2 + 14, "#1B1621", w * 0.95, opacity=0.72))
        o.append(line(x1, y1, x2, y2, "#F8F0DE", w, opacity=0.96))
        o.append(line(x1 - 3, y1 - 5, x2 - 3, y2 - 5, "#FFFFFF", w * 0.28, opacity=0.65))
        o.append(line(x1 + 4, y1 + 8, x2 + 4, y2 + 8, "#9C8863", max(3, w * 0.16), opacity=0.55))
    for i in range(26):
        x = rnd.randint(40, 1040)
        y = rnd.randint(120, 1800)
        o.append(rect(x, y, rnd.randint(10, 26), rnd.randint(5, 12), "#F8F0DE", rx=3, stroke=None, sw=None,
                      opacity=0.7, transform="rotate(%s %s %s)" % (rnd.randint(-40, 40), x, y)))
    o.append(rect(0, 0, 1080, 1920, "url(#" + uid + "-vg)", stroke=None, sw=None))
    o.append(tag_top(rules=1, uid=uid + "-tag"))
    return "".join(o)

def eye_glint_cu():
    uid = "eg"
    d = [lg(uid + "-skin", [(0, "#F2EDE5"), (1, "#D9D3CA")]),
         rg(uid + "-vg", [(0.5, "#2A1E12", 0.0), (1, "#1E140C", 0.66)])]
    o = ["<defs>" + "".join(d) + "</defs>", rect(0, 0, 1080, 1920, "url(#" + uid + "-skin)", stroke=None, sw=None)]
    o.append(path("M 0,0 L 1080,0 L 1080,330 C 900,430 760,560 660,760 C 620,660 560,560 470,480 "
                  "C 360,380 200,330 0,340 Z", JHAIR, OUTLINE, 12))
    o.append(path("M 0,340 C 90,640 150,980 130,1920 L 0,1920 Z", JHAIR, OUTLINE, 12))
    o.append(path("M 880,300 C 760,480 700,740 720,980 C 730,1180 800,1400 900,1600 L 1080,1500 L 1080,330 Z",
                  JHAIR, OUTLINE, 12, opacity=0.95))
    o.append(path("M 240,1150 C 380,1290 640,1290 800,1120 C 700,1210 420,1240 240,1150 Z", "#CFC8BE", None, 0, opacity=0.75))
    sclera = "M 230,960 C 320,740 650,690 810,930 C 690,1130 370,1150 230,960 Z"
    o.append(path(sclera, "#FBF7EE", OUTLINE, 16))
    o.append('<defs><clipPath id="' + uid + '-clip"><path d="' + sclera + '"/></clipPath></defs>')
    iris = (circle(560, 940, 148, "#33263C", OUTLINE, 12) + circle(560, 940, 96, "#241A2C", None, 0) +
            circle(560, 940, 56, "#0B0810", None, 0) +
            path("M 450,880 C 500,820 620,810 680,864", "none", "#6B5678", 16, opacity=0.8) +
            circle(505, 892, 36, CREAM, None, 0) + circle(612, 986, 16, CREAM, None, 0, opacity=0.85) +
            circle(648, 902, 9, AMBER_L, None, 0))
    o.append(g(iris, clip_path="url(#" + uid + "-clip)"))
    o.append(path("M 222,962 C 316,730 656,680 822,928", "none", OUTLINE, 22))
    o.append(path("M 236,1000 C 380,1166 690,1138 806,952", "none", OUTLINE, 13))
    for lx, ly, dx, dy in [(770, 800, 56, -54), (808, 860, 62, -28), (824, 924, 64, 2)]:
        o.append(line(lx, ly, lx + dx, ly + dy, OUTLINE, 16))
    o.append(path("M 240,640 C 430,520 700,540 880,720", "none", JHAIR, 46))
    o.append(path("M 700,60 C 780,260 800,470 770,700 M 860,40 C 900,240 890,460 840,650 M 980,120 C 990,300 950,520 900,700",
                  "none", JHAIR_HI, 6, opacity=0.7))
    for x1, y1, x2, y2, w in [(40, 560, 360, 420, 26), (900, 1120, 1060, 1520, 30), (60, 1500, 340, 1780, 24), (820, 1560, 1050, 1740, 28)]:
        o.append(line(x1 + 8, y1 + 10, x2 + 8, y2 + 10, "#1B1621", w * 0.9, opacity=0.7))
        o.append(line(x1, y1, x2, y2, "#F8F0DE", w))
    o.append(rect(0, 0, 1080, 1920, "url(#" + uid + "-vg)", stroke=None, sw=None))
    o.append(tag_top(rules=1, uid=uid + "-tag"))
    return "".join(o)

def phone_on():
    uid = "po"
    o = [teal_wall(uid + "-w", pat=1.5),
         halo(uid + "-lcdglow", 576, 712, 420, AMBER_L, 0.62)]
    scr = (rect(-33, -90, 90, 37, "#F7E8C6", rx=4, stroke=OUTLINE, sw=3) +
           polygon([(-26, -75), (-18, -84), (-18, -66)], CARD_RED if False else RED, None, 0) +
           text(14, -64, UK_NUMBER, size=11.4, fill="#1B140E", weight=800))
    inner = (wall_phone(0, 0, 0.98, uid=uid + "-phone", screen="off", cord=True, cord_n=12, tag=False) +
             g(scr, transform="translate(8.82,0) scale(0.98)"))
    o.append(g(inner, transform="translate(540, 930) scale(3.0)"))
    o.append(halo(uid + "-lcdglow2", 576, 712, 190, AMBER_L, 0.55))
    o.append(vignette(uid + "-v", 0.62, 0.46, 0.8))
    o.append(tag_top(rules=1, uid=uid + "-tag"))
    return "".join(o)

def lcd_cu():
    uid = "lc"
    d = [lg(uid + "-bg", [(0, "#182430"), (1, "#080B12")]),
         lg(uid + "-lcd", [(0, "#FBF1D4"), (0.5, "#F6E4BC"), (1, "#E9D09E")])]
    o = ["<defs>" + "".join(d) + "</defs>", rect(0, 0, 1080, 1920, "url(#" + uid + "-bg)", stroke=None, sw=None),
         halo(uid + "-glow", 540, 900, 640, AMBER_L, 0.5)]
    o.append(g(rect(-470, -260, 940, 520, "#0D0F1C", rx=60, stroke=OUTLINE, sw=14) +
               rect(-440, -230, 880, 460, "none", rx=44, stroke="#2A3350", sw=5),
               transform="translate(540, 900) rotate(-3)"))
    o.append(g(rect(-420, -170, 840, 350, "url(#" + uid + "-lcd)", rx=28, stroke=OUTLINE, sw=9) +
               text(-380, -104, "CALLER ID", size=30, fill="#3F6370", weight=800, anchor="start", ls=5) +
               polygon([(-404, -124), (-390, -136), (-390, -112)], RED, None, 0) +
               text(0, 76, UK_NUMBER, size=94, fill="#1B140E", weight=800, ls=1) +
               line(-390, 124, 390, 124, "#C9B588", 4),
               transform="translate(540, 900) rotate(-3)"))
    for yy in range(770, 1040, 26):
        o.append(line(180, yy, 900, yy, "#FFFFFF", 2, opacity=0.05, transform="rotate(-3 540 900)"))
    o.append(vignette(uid + "-v", 0.58, 0.46, 0.82))
    o.append(tag_top(rules=1, uid=uid + "-tag"))
    return "".join(o)

def sitter_eyes_cu(uid="s08_3", kind="wide"):
    o = [teal_wall(uid + "-w", pat=2.2, dark_top=False),
         halo(uid, 300, 1500, 780, PHONE, 0.5),
         sitter_face(eyes=kind, mouth="o", brows="raised", cx=540, cy=1010, s=3.0, uid=uid, cardigan=False)]
    wash = lg(uid + "-wash", [(0, PHONE, 0.30), (0.5, PHONE, 0.08), (1, PHONE, 0.0)], x1=0, y1=1, x2=0.8, y2=0)
    o.append("<defs>" + wash + "</defs>" + rect(0, 0, 1080, 1920, "url(#" + uid + "-wash)", stroke=None, sw=None))
    o.append(vignette(uid + "-v", 0.56, 0.44, 0.82))
    o.append(tag_top(rules=1, uid=uid + "-tag"))
    return "".join(o)

def shoulder_shot(uid="s09_1", swing_deg=-10.0, halo_on=False, eyes="wide"):
    b = uid + "-b"
    o = [teal_wall(uid + "-w", pat=2.0, dark_top=False)]
    if halo_on:
        o.append(halo(b, 420, 640, 640, PHONE, 0.5))
    else:
        o.append(halo(b, 430, 700, 520, PHONE, 0.28))
    o.append(sitter_profile(cx=430, cy=640, s=3.4, facing="right", eyes=eyes, mouth="worried", brows="worried",
                            uid=uid + "-p", handset=True, glow=True))
    cord = (path("M 640,880 C 706,970 636,1086 700,1200 C 742,1290 690,1390 724,1490", "none", "#141926", 28) +
            path("M 640,880 C 706,970 636,1086 700,1200 C 742,1290 690,1390 724,1490", "none", NIGHT3, 9))
    o.append(g(cord, transform="rotate(%s 640 900)" % swing_deg))
    if halo_on:
        o.append(circle(389, 613, 300, "none", PHONE, 10, opacity=0.35))
        o.append(circle(389, 613, 390, "none", PHONE, 8, opacity=0.2))
    o.append(vignette(uid + "-v", 0.58, 0.44, 0.82))
    o.append(tag_top(rules=1, uid=uid + "-tag"))
    return "".join(o)

def handset_cu():
    uid = "hc"
    o = [teal_wall(uid + "-w", pat=2.0, dark_top=False),
         halo(uid, 650, 520, 520, PHONE, 0.5)]
    hs = [path("M -40,360 C -110,470 20,560 -40,680 C -84,770 10,830 -30,960", "none", "#141926", 30),
          path("M -40,360 C -110,470 20,560 -40,680 C -84,770 10,830 -30,960", "none", NIGHT3, 10),
          rect(-74, -310, 148, 620, "#2F3849", rx=74, stroke=OUTLINE, sw=10),
          path("M -50,-250 C -62,-140 -62,140 -50,250", "none", "#4C566B", 10, opacity=0.9),
          rect(-30, -200, 24, 400, "#FFFFFF", rx=12, stroke=None, sw=None, opacity=0.06),
          ellipse(0, -286, 118, 86, "#3B4659", OUTLINE, 10),
          ellipse(0, -300, 74, 48, "#2A3244", OUTLINE, 7),
          ellipse(0, 286, 118, 86, "#3B4659", OUTLINE, 10),
          ellipse(0, 292, 46, 26, "#2A3244", OUTLINE, 6)]
    for dx, dy in [(-24, -16), (0, -22), (24, -16), (-12, 2), (12, 2), (0, 18)]:
        hs.append(circle(dx, -294 + dy, 6.5, OUTLINE, None, 0))
    o.append(g("".join(hs), transform="translate(540, 880) rotate(16) scale(1.42)"))
    ex = 540 + 300 * math.sin(math.radians(16)) * 1.42
    ey = 880 - 300 * math.cos(math.radians(16)) * 1.42
    for r, sw_, op in [(200, 18, 0.8), (310, 15, 0.55), (420, 12, 0.32)]:
        a1, a2 = math.radians(-170), math.radians(-58)
        o.append('<path d="M %.0f,%.0f A %s %s 0 0 1 %.0f,%.0f" fill="none" stroke="%s" stroke-width="%s" '
                 'stroke-linecap="round" opacity="%s"/>' %
                 (ex + r * math.cos(a1), ey + r * math.sin(a1), r, r, ex + r * math.cos(a2), ey + r * math.sin(a2),
                  PHONE, sw_, op))
    o.append(vignette(uid + "-v", 0.56, 0.46, 0.82))
    o.append(tag_top(rules=1, uid=uid + "-tag"))
    return "".join(o)

def back_hall(uid="s10_1", closer=False):
    d = [lg(uid + "-shade", [(0, NIGHT0, 0.0), (1, NIGHT0, 0.8)], x1=0, y1=0, x2=1, y2=0.55)]
    o = [teal_wall(uid + "-w", pat=1.5, wainscot_y=None if closer else 1380), "<defs>" + "".join(d) + "</defs>"]
    if not closer:
        o.append(hall_photo(210, 820, 250, 196, uid=uid + "-ph"))
        o.append(hall_mirror(205, 1190, 240, 282, uid=uid + "-mi", mood="hall"))
        o.append(rect(0, 1650, 1080, 270, "#141926", stroke=None, sw=None))
        o.append(line(0, 1650, 1080, 1650, OUTLINE, 8))
        tf = "translate(700, 950) scale(1.5) translate(-958, -897)"
    else:
        tf = "translate(540, 900) scale(2.05) translate(-958, -640)"
    o.append(g(attic_stairs(uid=uid + "-st", door_open=True, gap_glow=True), transform=tf))
    o.append(rect(0, 0, 1080, 1920, "url(#" + uid + "-shade)", stroke=None, sw=None, opacity=0.9))
    if closer:
        o.append(halo(uid + "-gap", 560, 640, 230, PHONE, 0.4))
    o.append(vignette(uid + "-v", 0.6, 0.46, 0.82))
    o.append(tag_top(rules=1, uid=uid + "-tag"))
    return "".join(o)

def mirror_empty():
    uid = "me"
    d = [lg(uid + "-glass", [(0, "#2F4E57"), (0.55, "#1E3540"), (1, "#12222C")], x1=0, y1=0, x2=0.3, y2=1),
         rg(uid + "-glow", [(0, PHONE, 0.3), (1, PHONE, 0)])]
    o = [teal_wall(uid + "-w", pat=1.4, wainscot_y=1520), "<defs>" + "".join(d) + "</defs>"]
    cx, cy, w, h = 540, 930, 560, 680
    x0, x1 = cx - w / 2, cx + w / 2
    yb, yt = cy + h / 2, cy - h / 2
    r = w / 2.0
    ay = yt + r
    outer = "M %s,%s L %s,%s A %s %s 0 0 1 %s,%s L %s,%s Z" % (x0, yb, x0, ay, r, r, x1, ay, x1, yb)
    ins = 34
    r2 = r - ins
    glass = "M %s,%s L %s,%s A %s %s 0 0 1 %s,%s L %s,%s Z" % (x0 + ins, yb - ins, x0 + ins, ay, r2, r2, x1 - ins, ay, x1 - ins, yb - ins)
    cid = uid + "-clip"
    o.append('<defs><clipPath id="' + cid + '"><path d="' + glass + '"/></clipPath></defs>')
    o.append(ellipse(cx + 14, yb + 16, w * 0.52, 32, "#000000", None, 0, opacity=0.35))
    o.append(path(outer, WOOD, OUTLINE, 10))
    o.append(path(glass, "url(#" + uid + "-glass)", OUTLINE, 8))
    rx0, rx1, ryb, ryt = x0 + ins, x1 - ins, yb - ins, yt + ins
    refl = [rect(rx0, ryt, rx1 - rx0, ryb - ryt, "#1B3038", stroke=None, sw=None)]
    dx0, dy0, dw, dh = rx1 - 190, ryt + 150, 150, 250
    refl.append(rect(dx0 - 14, dy0 - 14, dw + 28, dh + 28, WOOD_D, rx=4, stroke=OUTLINE, sw=8))
    refl.append(rect(dx0, dy0, dw, dh, "#07080D", stroke=OUTLINE, sw=6))
    refl.append(polygon([(dx0 + dw, dy0), (dx0 + dw - 52, dy0 + 18), (dx0 + dw - 52, dy0 + dh - 22), (dx0 + dw, dy0 + dh)],
                        "#4E3727", OUTLINE, 6))
    refl.append(circle(dx0 + 20, dy0 + 46, 40, "url(#" + uid + "-glow)", None, 0))
    for i in range(6):
        refl.append(rect(rx1 - 230 + i * 34, ryb - 60 - i * 54, 170, 52, "#2B2F39", stroke=OUTLINE, sw=6))
        refl.append(rect(rx1 - 230 + i * 34, ryb - 60 - i * 54, 170, 12, "#414859", stroke=OUTLINE, sw=5))
    refl.append(rect(rx0, ryb - 150, rx1 - rx0, 150, "#131A26", stroke=None, sw=None))
    refl.append(ellipse(cx, ryb - 76, 160, 60, PHONE, None, 0, opacity=0.12))
    o.append(g("".join(refl), clip_path="url(#" + cid + ")"))
    shine = (polygon([(rx0 + 22, ryb - 150), (rx0 + 22, ryb - 60), (rx0 + 170, ryt + 80), (rx0 + 170, ryt + 20)],
                     CREAM, None, 0, opacity=0.10) +
             polygon([(rx0 + 66, ryb - 120), (rx0 + 66, ryb - 66), (rx0 + 186, ryt + 60), (rx0 + 186, ryt + 26)],
                     CREAM, None, 0, opacity=0.07))
    o.append(g(shine, clip_path="url(#" + cid + ")"))
    o.append(path("M %s,%s L %s,%s A %s %s 0 0 1 %s,%s L %s,%s" % (x0 + 12, yb - 12, x0 + 12, ay, r - 12, r - 12, x1 - 12, ay, x1 - 12, yb - 12),
                  "none", AMBER, 5))
    o.append(circle(cx, yt - 10, 16, AMBER, OUTLINE, 6) + circle(cx - 34, yt + 4, 8, AMBER, OUTLINE, 4) +
             circle(cx + 34, yt + 4, 8, AMBER, OUTLINE, 4))
    o.append(vignette(uid + "-v", 0.56, 0.46, 0.82))
    o.append(tag_top(rules=1, uid=uid + "-tag"))
    return "".join(o)


from scenes_hall import teal_wall, halo  # noqa: E402
