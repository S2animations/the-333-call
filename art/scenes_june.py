"""Shot scene builders for THE 3:33 CALL, part 3: June (attic stairs, figure, eye close-up)."""
import math
import random

from lib import *
from sitter import *
from hall import *
from scenes import vignette, darken, tag_top, place_card, card2_body, HAND, INK, DARK, CW, CH

JHAIR = "#1E1926"
JHAIR_HI = "#3A3554"
JDRESS = "#E8E2D6"
JDRESS_SH = "#C6BFB2"
JFACE = "#F1ECE4"
JFACE_SH = "#D6D0C7"


def june_head(cx=0, cy=0, s=1.0, uid="june"):
    """June's head: pale face, long dark hair, a lock over one eye, one visible eye with a glint."""
    o = [path("M 0,-152 C 96,-152 142,-92 138,-8 C 134,64 148,150 128,250 L 78,250 C 96,170 92,96 86,32 "
              "C 80,-18 68,-58 38,-82 C 12,-102 -18,-102 -44,-84 C -74,-62 -82,-18 -88,32 C -94,96 -98,170 -80,250 "
              "L -130,250 C -148,150 -136,64 -138,-8 C -142,-92 -96,-152 0,-152 Z", JHAIR, OUTLINE, 6),
         path("M -70,-116 C -36,-138 6,-142 42,-128", "none", JHAIR_HI, 6),
         rect(-22, 86, 44, 44, JFACE_SH, stroke=OUTLINE, sw=5),
         path("M 0,-106 C 56,-106 88,-64 88,-14 C 88,34 66,84 26,104 C 12,112 -12,112 -26,104 "
              "C -66,84 -88,34 -88,-14 C -88,-64 -56,-106 0,-106 Z", JFACE, OUTLINE, 6),
         path("M 88,-14 C 88,34 66,84 26,104 C 38,72 46,30 44,-6 C 42,-44 30,-78 6,-102 C 50,-94 88,-64 88,-14 Z",
              JFACE_SH, None, 0),
         path("M -94,-46 C -80,-116 -26,-146 28,-140 C 82,-134 120,-94 124,-42 C 98,-72 60,-84 28,-74 "
              "C -4,-64 -34,-66 -54,-78 C -72,-68 -86,-58 -94,-46 Z", JHAIR, OUTLINE, 6),
         path("M -54,-80 C -80,-38 -90,20 -74,76 C -64,112 -46,142 -40,176 L -76,172 C -88,132 -100,86 -106,36 "
              "C -112,-14 -98,-58 -74,-88 Z", JHAIR, OUTLINE, 5),
         path("M -78,-52 C -90,-8 -94,44 -82,92", "none", JHAIR_HI, 4.5),
         ellipse(34, 6, 22, 8, "#D2CBC1", None, 0, opacity=0.6)]
    sclera = "M 8,-6 C 18,-26 44,-28 60,-8 C 46,10 20,12 8,-6 Z"
    o.append(path(sclera, "#F7F2E7", OUTLINE, 4.5))
    o.append('<defs><clipPath id="' + uid + '-eyeclip"><path d="' + sclera + '"/></clipPath></defs>')
    iris = (circle(36, -8, 11.5, "#2A2030", OUTLINE, 3) + circle(36, -8, 5.2, "#0C0A10", None, 0) +
            circle(31.5, -12, 3.4, CREAM, None, 0))
    o.append(g(iris, clip_path="url(#" + uid + "-eyeclip)"))
    o.append(path("M 6,-7 C 17,-29 45,-31 63,-9", "none", OUTLINE, 5.5))
    o.append(path("M 12,2 C 24,10 44,9 56,-2", "none", JFACE_SH, 3.5))
    o.append(path("M 8,-36 Q 32,-46 60,-34", "none", JHAIR, 7))
    o.append(path("M 0,22 Q 8,32 0,38", "none", "#B7B0A6", 4))
    o.append(path("M -12,64 Q 0,70 12,64", "none", "#8A6E78", 6))
    o.append(path("M -8,76 Q 0,79 8,76", "none", "#C7A6AA", 4))
    return g("".join(o), id=uid + "-june-head", transform="translate(%s,%s) scale(%s)" % (cx, cy, s))

def june_figure(cx=540, cy=900, s=1.0, uid="june"):
    dress = path("M -34,116 L 34,116 L 96,246 C 122,336 142,470 152,588 C 96,616 -96,616 -152,588 "
                 "C -142,470 -122,336 -96,246 Z", JDRESS, OUTLINE, 6)
    dress += path("M 152,588 C 142,470 122,336 96,246 L 62,196 C 98,300 110,470 108,606 C 90,610 70,612 52,612 Z",
                  JDRESS_SH, None, 0)
    dress += path("M -58,300 C -66,390 -66,500 -52,596 M -16,260 C -22,380 -22,500 -10,606 M 30,300 C 36,400 38,510 30,600",
                  "none", JDRESS_SH, 4.5)
    dress += path("M -34,116 L 0,158 L 34,116 L 46,126 L 0,184 L -46,126 Z", JDRESS_SH, OUTLINE, 5)
    dress += path("M -74,160 C -112,214 -126,320 -120,446 L -84,450 C -84,344 -74,242 -48,184 Z", JDRESS, OUTLINE, 6)
    dress += path("M 74,160 C 112,214 126,320 120,446 L 84,450 C 84,344 74,242 48,184 Z", JDRESS, OUTLINE, 6)
    dress += rect(-120, 446, 36, 20, JDRESS_SH, rx=4, stroke=OUTLINE, sw=4) + rect(84, 446, 36, 20, JDRESS_SH, rx=4, stroke=OUTLINE, sw=4)
    dress += ellipse(-102, 486, 17, 26, JFACE, OUTLINE, 5) + ellipse(102, 486, 17, 26, JFACE, OUTLINE, 5)
    dress += path("M -108,496 Q -102,504 -94,502 M 108,496 Q 102,504 94,502", "none", JFACE_SH, 3.5)
    return g(dress + june_head(0, 0, 1.0, uid), id=uid + "-june", transform="translate(%s,%s) scale(%s)" % (cx, cy, s))

def attic_june_far():
    uid = "af"
    d = [lg(uid + "-bg", [(0, "#151826"), (0.6, "#0C0E17"), (1, "#06070C")]),
         rg(uid + "-moon", [(0, PHONE, 0.34), (0.55, PHONE, 0.1), (1, PHONE, 0)])]
    o = [hall_defs("hall"), "<defs>" + "".join(d) + "</defs>",
         rect(0, 0, 1080, 1920, "url(#" + uid + "-bg)", stroke=None, sw=None),
         rect(0, 380, 1080, 1080, "#10131F", stroke=None, sw=None)]
    o.append(polygon([(0, 0), (1080, 0), (1080, 250), (0, 560)], "#2A1B12", None, 0, opacity=0.92))
    o.append(line(0, 560, 1080, 250, OUTLINE, 12))
    for x in range(80, 1080, 150):
        o.append(line(x, 0, x + 40, 520 - x * 0.28, "#40291B", 16))
    o.append(rect(94, 380, 52, 1120, "#2E1D13", stroke=OUTLINE, sw=8) + rect(934, 380, 52, 1120, "#2E1D13", stroke=OUTLINE, sw=8))
    o.append(rect(0, 1450, 1080, 470, "#12151F", stroke=None, sw=None) + line(0, 1450, 1080, 1450, OUTLINE, 10))
    o.append(rect(408, 1520, 264, 100, "#2B2F39", stroke=OUTLINE, sw=8) + rect(408, 1520, 264, 16, "#414859", stroke=OUTLINE, sw=6))
    o.append(rect(340, 1610, 400, 110, "#262B36", stroke=OUTLINE, sw=8) + rect(340, 1610, 400, 16, "#3B4254", stroke=OUTLINE, sw=6))
    o.append(rect(250, 1710, 580, 120, "#222733", stroke=OUTLINE, sw=8) + rect(250, 1710, 580, 16, "#343B4C", stroke=OUTLINE, sw=6))
    o.append(rect(140, 1820, 800, 110, "#1E222E", stroke=OUTLINE, sw=8) + rect(140, 1820, 800, 16, "#2F3545", stroke=OUTLINE, sw=6))
    o.append(circle(560, 980, 420, "url(#" + uid + "-moon)", None, 0) + ellipse(560, 1462, 150, 20, "#000000", None, 0, opacity=0.5))
    o.append(june_figure(560, 910, s=0.95, uid=uid + "-j"))
    o.append(bare_bulb(540, 250, uid=uid + "-bulb"))
    o.append(vignette(uid + "-v", 0.6, 0.46, 0.82))
    o.append(tag_top(rules=1, uid=uid + "-tag"))
    return "".join(o)

def attic_june_mid():
    uid = "am"
    d = [lg(uid + "-bg", [(0, "#171A29"), (0.6, "#0C0E17"), (1, "#06070C")]),
         rg(uid + "-moon", [(0, PHONE, 0.36), (0.55, PHONE, 0.1), (1, PHONE, 0)])]
    o = [hall_defs("hall"), "<defs>" + "".join(d) + "</defs>",
         rect(0, 0, 1080, 1920, "url(#" + uid + "-bg)", stroke=None, sw=None),
         polygon([(0, 0), (1080, 0), (1080, 420), (0, 760)], "#2A1B12", None, 0, opacity=0.92),
         line(0, 760, 1080, 420, OUTLINE, 14)]
    for x in range(60, 1100, 170):
        o.append(line(x, 0, x + 60, 700 - x * 0.3, "#40291B", 20))
    o.append(circle(540, 1040, 560, "url(#" + uid + "-moon)", None, 0))
    o.append(june_figure(540, 900, s=1.7, uid=uid + "-j"))
    o.append(bare_bulb(190, 250, uid=uid + "-bulb"))
    o.append(vignette(uid + "-v", 0.58, 0.46, 0.84))
    o.append(tag_top(rules=1, uid=uid + "-tag"))
    return "".join(o)

def june_eye_cu():
    uid = "je"
    d = [lg(uid + "-skin", [(0, "#F4F0EA"), (1, "#D6D2CC")]),
         rg(uid + "-vg", [(0.5, "#1E140C", 0.0), (1, "#120C07", 0.66)])]
    o = ["<defs>" + "".join(d) + "</defs>", rect(0, 0, 1080, 1920, "url(#" + uid + "-skin)", stroke=None, sw=None)]
    o.append(path("M 0,0 L 1080,0 L 1080,420 C 900,520 780,660 700,860 C 640,700 520,560 360,470 C 230,390 110,360 0,370 Z",
                  JHAIR, OUTLINE, 14))
    o.append(path("M 0,370 C 110,700 170,1050 150,1920 L 0,1920 Z", JHAIR, OUTLINE, 14))
    o.append(path("M 940,420 C 800,600 760,860 790,1100 C 810,1300 880,1500 960,1680 L 1080,1560 L 1080,420 Z",
                  JHAIR, OUTLINE, 14))
    o.append(path("M 262,1170 C 400,1290 630,1286 790,1130 C 700,1216 430,1246 262,1170 Z", "#CCC6BC", None, 0, opacity=0.75))
    sclera = "M 250,980 C 340,760 650,720 800,950 C 690,1140 380,1160 250,980 Z"
    o.append(path(sclera, "#FCF9F1", OUTLINE, 16))
    o.append('<defs><clipPath id="' + uid + '-clip"><path d="' + sclera + '"/></clipPath></defs>')
    iris = (circle(556, 962, 142, "#3A2C46", OUTLINE, 12) + circle(556, 962, 92, "#281D31", None, 0) +
            circle(556, 962, 54, "#0B0810", None, 0) +
            path("M 452,904 C 500,846 616,836 674,888", "none", "#77628A", 15, opacity=0.8) +
            circle(504, 916, 34, CREAM, None, 0) + circle(606, 1004, 15, CREAM, None, 0, opacity=0.85) +
            circle(640, 924, 10, AMBER_L, None, 0))
    o.append(g(iris, clip_path="url(#" + uid + "-clip)"))
    o.append(path("M 242,982 C 336,750 656,710 812,948", "none", OUTLINE, 22))
    o.append(path("M 256,1018 C 394,1176 686,1148 798,970", "none", OUTLINE, 13))
    for lx, ly, dx, dy in [(766, 826, 54, -52), (802, 886, 60, -26), (816, 946, 62, 4)]:
        o.append(line(lx, ly, lx + dx, ly + dy, OUTLINE, 16))
    o.append(path("M 260,664 C 440,548 700,566 870,742", "none", JHAIR, 46))
    o.append(path("M 720,300 C 790,470 800,660 770,860 M 880,320 C 900,500 890,680 850,850", "none", JHAIR_HI, 7, opacity=0.7))
    o.append(vignette(uid + "-v", 0.62, 0.46, 0.84))
    o.append(tag_top(rules=1, uid=uid + "-tag"))
    return "".join(o)
