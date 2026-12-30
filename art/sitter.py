"""The sitter (narrator) — layered SVG character.

Full face layers: eyes (open, closed, wide, looking-left, looking-right),
mouth (neutral, o, worried), brows (neutral, raised, worried).
Also: back view (braid + cardigan + phone), profile view (handset to ear)
and a full-body front view (cardigan, dark jeans, boots, phone).
"""
from lib import *

# Sitter colours
SKIN = "#E3AC8A"
SKIN_SH = "#C2886B"
SKIN_BLUSH = "#D18C70"
HAIR = "#1B1A28"
HAIR_HI = "#393552"
HAIR_SH = "#111019"
RUST = "#C95F30"
RUST_SH = "#9C4523"
RUST_HI = "#DD7440"
JEANS = "#232B3E"
JEANS_SH = "#171D2C"
UNDER = "#1E2C37"
BROW = "#14131D"
IRIS = "#4A2D20"
MOUTH_IN = "#2B1117"


def _eye(kind, uid, gaze=0.0):
    cid = f"{uid}-clip"
    if kind == "closed":
        out = path("M -34,-2 C -24,16 -2,21 14,17 C 24,14 31,6 36,-2", "none", OUTLINE, 9)
        out += line(-34, -1, -45, 3, OUTLINE, 7)
        out += line(-27, 9, -35, 17, OUTLINE, 5.5)
        out += path("M -25,-15 Q 2,-23 27,-13", "none", SKIN_SH, 4.5)
        return out
    if kind == "wide":
        sclera = ("M -33,2 C -28,-18 -14,-28 0,-28 C 15,-28 28,-17 32,0 "
                  "C 28,14 15,21 0,21 C -15,21 -28,13 -33,2 Z")
        gx, gy, ir, pr, hr = gaze, 0.0, 10.5, 4.8, 3.4
    else:
        sclera = ("M -32,2 C -26,-12 -12,-21 0,-21 C 14,-21 26,-11 31,0 "
                  "C 26,11 14,16 0,16 C -14,16 -26,10 -32,2 Z")
        gx, gy, ir, pr, hr = gaze, 1.0, 12.5, 6.2, 4.0
    out = f'<defs><clipPath id="{cid}"><path d="{sclera}"/></clipPath></defs>'
    out += path(sclera, CREAM, OUTLINE, 5)
    iris = (circle(gx, gy, ir, IRIS, OUTLINE, 3) +
            circle(gx, gy, pr, OUTLINE, None, 0) +
            circle(gx - hr * 0.95, gy - hr * 0.85, hr, CREAM, None, 0) +
            circle(gx + hr * 1.15, gy + hr * 1.05, hr * 0.45, CREAM, None, 0))
    out += g(iris, clip_path=f"url(#{cid})")
    if kind == "wide":
        out += path("M -34,2 C -28,-18 -14,-29 0,-29 C 15,-29 29,-18 34,0", "none", OUTLINE, 9)
        out += line(-33, 0, -45, -7, OUTLINE, 7)
        out += line(-27, -8, -37, -17, OUTLINE, 6)
        out += path("M -26,-39 Q 0,-50 26,-39", "none", SKIN_SH, 4.5)
    else:
        out += path("M -34,2 C -28,-12 -14,-22 0,-22 C 15,-22 28,-12 33,0 L 30,0 "
                    "C 24,-8 13,-13 0,-13 C -12,-13 -23,-8 -29,2 Z", SKIN, None, 0)
        out += path("M -30,2 C -23,-8 -13,-13 0,-13 C 13,-13 24,-8 30,0", "none", OUTLINE, 9)
        out += line(-32, 0, -44, -7, OUTLINE, 7.5)
        out += line(-24, -5, -33, -16, OUTLINE, 5.5)
        out += path("M -24,-28 C -12,-36 12,-36 25,-28", "none", SKIN_SH, 4.5)
    return out


def eyes_layer(kind, uid="sit"):
    if kind == "closed":
        eye = _eye("closed", f"{uid}-ecl")
        L = g(eye, id=f"{uid}-eye-closed-l", transform="translate(-42,-8)")
        R = g(eye, id=f"{uid}-eye-closed-r", transform="translate(42,-8) scale(-1,1)")
        return g(L + R, id=f"{uid}-eyes-closed")
    if kind == "wide":
        eye = _eye("wide", f"{uid}-ewi", 0)
        L = g(eye, id=f"{uid}-eye-wide-l", transform="translate(-42,-8)")
        R = g(eye, id=f"{uid}-eye-wide-r", transform="translate(42,-8) scale(-1,1)")
        return g(L + R, id=f"{uid}-eyes-wide")
    look = {"open": 0, "left": -1, "right": 1}[kind]
    eyeL = _eye("open", f"{uid}-eop-l", look * 9)
    eyeR = _eye("open", f"{uid}-eop-r", -look * 9)
    L = g(eyeL, id=f"{uid}-eye-open-l", transform="translate(-42,-8)")
    R = g(eyeR, id=f"{uid}-eye-open-r", transform="translate(42,-8) scale(-1,1)")
    name = {"open": "open", "left": "looking-left", "right": "looking-right"}[kind]
    return g(L + R, id=f"{uid}-eyes-{name}")


def brows_layer(kind, uid="sit"):
    L = {
        "neutral": "M -70,-44 Q -46,-58 -18,-51",
        "raised": "M -70,-58 Q -46,-78 -18,-68",
        "worried": "M -72,-40 Q -48,-46 -17,-62",
    }[kind]
    R = {
        "neutral": "M 70,-44 Q 46,-58 18,-51",
        "raised": "M 70,-58 Q 46,-78 18,-68",
        "worried": "M 72,-40 Q 48,-46 17,-62",
    }[kind]
    out = path(L, "none", BROW, 11) + path(R, "none", BROW, 11)
    return g(out, id=f"{uid}-brows-{kind}")


def mouth_layer(kind, uid="sit"):
    if kind == "neutral":
        out = path("M -22,56 Q 0,61 22,56", "none", OUTLINE, 7)
        out += path("M -8,67 Q 0,70 8,67", "none", SKIN_SH, 4)
    elif kind == "o":
        out = ellipse(0, 62, 13, 17, MOUTH_IN, OUTLINE, 6)
        out += ellipse(0, 70, 7, 5, "#8E3B3F", None, 0)
        out += path("M -8,50 Q 0,47 8,50", "none", SKIN_SH, 4)
    elif kind == "worried":
        out = path("M -25,68 Q 0,50 25,68", "none", OUTLINE, 7)
        out += path("M -9,77 Q 0,80 9,77", "none", SKIN_SH, 4)
        out += line(-28, 70, -31, 75, OUTLINE, 5)
        out += line(28, 70, 31, 75, OUTLINE, 5)
    else:
        raise ValueError(kind)
    return g(out, id=f"{uid}-mouth-{kind}")


def braid_svg(cx=-112, top=124, n=4, step=38, uid="sit", ident="braid"):
    out = []
    x = cx
    for i in range(n):
        y = top + i * step
        x += 9 if i % 2 == 0 else -9
        rot = -24 if i % 2 == 0 else 24
        link = ellipse(x, y, 30, 21, HAIR, OUTLINE, 6)
        link += path(f"M {x-11},{y-6} Q {x},{y-13} {x+12},{y-6}", "none", HAIR_HI, 5)
        out.append(f'<g transform="rotate({rot} {x} {y})">{link}</g>')
    ty = top + (n - 1) * step + 24
    tx = x
    out.append(ellipse(tx, ty, 17, 10, AMBER, OUTLINE, 5))
    out.append(path(f"M {tx-13},{ty+8} C {tx-18},{ty+30} {tx-6},{ty+40} {tx-2},{ty+54} "
                    f"C {tx+6},{ty+38} {tx+16},{ty+28} {tx+13},{ty+8} Z", HAIR, OUTLINE, 6))
    return g("".join(out), id=f"{uid}-{ident}")


def sitter_face(eyes="open", mouth="neutral", brows="neutral", cx=0, cy=0, s=1.0, uid="sit",
                cardigan=True):
    P = []
    P.append(g(path("M 0,-162 C -72,-162 -122,-112 -124,-40 C -126,12 -120,80 -104,152 "
                    "C -96,180 -68,192 -36,186 L 36,186 C 68,192 96,180 104,152 "
                    "C 120,80 126,12 124,-40 C 122,-112 72,-162 0,-162 Z", HAIR, OUTLINE, 6),
               id=f"{uid}-hair-back"))
    if cardigan:
        P.append(g(path("M -232,372 C -228,256 -172,188 -60,162 L 60,162 C 172,188 228,256 232,372 Z",
                        RUST, OUTLINE, 6) +
                   path("M 232,372 C 228,256 172,188 60,162 L 42,166 C 118,196 170,264 184,372 Z",
                        RUST_SH, None, 0) +
                   path("M -58,164 L -6,258 L -22,266 L -78,172 Z", RUST_HI, OUTLINE, 5) +
                   path("M 58,164 L 6,258 L 22,266 L 78,172 Z", RUST_HI, OUTLINE, 5) +
                   circle(0, 282, 9, AMBER, OUTLINE, 5) +
                   circle(0, 326, 9, AMBER, OUTLINE, 5),
                   id=f"{uid}-cardigan"))
    P.append(g(path("M -36,86 L -46,168 L 0,248 L 46,168 L 36,86 Z", SKIN, OUTLINE, 6) +
               path("M -38,96 L -43,140 Q 0,164 43,140 L 38,96 Z", SKIN_SH, None, 0),
               id=f"{uid}-neck"))
    ear = ellipse(-96, 16, 14, 22, SKIN, OUTLINE, 6) + path("M -98,8 Q -88,16 -96,26", "none", SKIN_SH, 4)
    P.append(g(ear + f'<g transform="scale(-1,1)">{ear}</g>', id=f"{uid}-ears"))
    P.append(g(path("M 0,-122 C -54,-122 -92,-84 -94,-24 C -96,30 -80,78 -40,104 "
                    "C -22,116 22,116 40,104 C 80,78 96,30 94,-24 C 92,-84 54,-122 0,-122 Z",
                    SKIN, OUTLINE, 6) +
               path("M 94,-40 C 96,14 82,76 40,104 C 54,68 62,22 60,-12 C 58,-46 46,-80 22,-108 "
                    "C 66,-98 92,-74 94,-40 Z", SKIN_SH, None, 0) +
               ellipse(-60, 30, 15, 8, SKIN_BLUSH, None, 0, opacity=0.65) +
               ellipse(60, 30, 15, 8, SKIN_BLUSH, None, 0, opacity=0.65) +
               circle(-9, 10, 2.2, SKIN_SH, None, 0) + circle(0, 14, 2.2, SKIN_SH, None, 0) +
               circle(9, 10, 2.2, SKIN_SH, None, 0),
               id=f"{uid}-face-skin"))
    P.append(g(path("M -110,-20 C -120,-96 -74,-162 0,-162 C 74,-162 120,-96 110,-20 "
                    "C 104,-46 96,-64 82,-76 C 60,-94 24,-98 -10,-90 C -40,-82 -68,-88 -86,-68 "
                    "C -96,-58 -104,-40 -110,-20 Z", HAIR, OUTLINE, 6) +
               path("M -60,-128 C -34,-146 2,-152 36,-142", "none", HAIR_HI, 7) +
               path("M -96,-52 C -104,-84 -96,-112 -80,-128", "none", HAIR_HI, 6) +
               path("M 84,-112 C 98,-96 104,-76 104,-58", "none", HAIR_HI, 5),
               id=f"{uid}-hair-front"))
    P.append(brows_layer(brows, uid))
    P.append(eyes_layer(eyes, uid))
    P.append(g(path("M 3,-4 Q 10,12 4,20 Q -2,25 -9,21", "none", OUTLINE, 5) +
               path("M -4,22 Q 1,25 5,22", "none", SKIN_SH, 3.5), id=f"{uid}-nose"))
    P.append(mouth_layer(mouth, uid))
    P.append(braid_svg(cx=-112, top=124, n=4, step=38, uid=uid))
    return g("".join(P), id=f"{uid}-sitter-face",
             transform=f"translate({cx},{cy}) scale({s})")


def sitter_full(cx=0, cy=0, s=1.0, uid="full", glow=True, phone=True):
    """Front full-body view: braid, rust cardigan, dark jeans, boots, phone."""
    P, D = [], []
    if glow:
        D.append(rg(f"{uid}-glow", [(0, PHONE, 0.8), (0.45, PHONE, 0.3), (1, PHONE, 0)]))
    if phone:
        D.append(lg(f"{uid}-screen", [(0, "#EAF4FC"), (1, "#A9C9DF")], x1=0, y1=0, x2=0, y2=1))

    if glow and phone:
        P.append(circle(214, 464, 150, f"url(#{uid}-glow)", None, 0))
    P.append(ellipse(0, 872, 150, 14, "#0A0C12", None, 0, opacity=0.55))

    # ---- dark jeans (straight leg, turned-up cuffs)
    jeans = path("M -148,430 L 148,430 C 152,520 148,640 142,744 L 138,808 L 32,808 "
                 "C 32,748 28,664 18,576 L 0,546 L -18,576 C -28,664 -32,748 -32,808 "
                 "L -138,808 L -142,744 C -148,640 -152,520 -148,430 Z", JEANS, OUTLINE, 6)
    jeans += path("M 148,430 C 152,520 148,640 142,744 L 138,808 L 94,808 "
                  "C 102,700 102,560 92,430 Z", JEANS_SH, None, 0)
    jeans += path("M -126,520 C -132,610 -130,720 -122,796 C -128,720 -126,610 -114,520 Z",
                  "#2E3B55", None, 0)
    jeans += path("M -84,544 C -86,622 -86,712 -82,798 M 84,544 C 86,622 86,712 82,798",
                  "none", "#35435E", 4)
    jeans += line(0, 512, 0, 546, OUTLINE, 4.5)
    jeans += path("M -130,526 Q -106,544 -78,550 M 130,526 Q 106,544 78,550", "none", "#3A4A66", 4)
    P.append(g(jeans, id=f"{uid}-jeans-full"))
    cuffs = path("M -140,802 L -31,802 L -33,832 L -137,832 Z", "#2C3852", OUTLINE, 5)
    cuffs += path("M 31,802 L 140,802 L 137,832 L 33,832 Z", "#2C3852", OUTLINE, 5)
    cuffs += line(-132, 817, -39, 817, "#4B5F82", 3) + line(39, 817, 132, 817, "#4B5F82", 3)
    P.append(g(cuffs, id=f"{uid}-jeans-cuffs"))

    # ---- dark ankle boots
    bootL = path("M -134,824 L -32,824 C -28,842 -26,854 -30,866 C -42,878 -98,882 -128,876 "
                 "C -146,870 -148,854 -142,840 C -138,832 -136,828 -134,824 Z", "#1A1C2A", OUTLINE, 6)
    bootL += path("M -132,842 C -116,836 -96,838 -84,846", "none", "#3C425A", 4)
    bootL += path("M -144,862 C -112,876 -58,876 -30,862", "none", "#3B4258", 5)
    bootR = path("M 32,824 L 134,824 C 136,828 138,832 142,840 C 148,854 146,870 128,876 "
                 "C 98,882 42,878 30,866 C 26,854 28,842 32,824 Z", "#1A1C2A", OUTLINE, 6)
    bootR += path("M 132,842 C 116,836 96,838 84,846", "none", "#3C425A", 4)
    bootR += path("M 144,862 C 112,876 58,876 30,862", "none", "#3B4258", 5)
    P.append(g(bootL + bootR, id=f"{uid}-boots"))

    # ---- sleeves (arms hang down, right arm holds the phone)
    sleeveL = path("M -154,176 C -196,186 -226,232 -236,300 C -240,346 -238,392 -232,430 "
                   "L -172,434 C -174,394 -176,344 -176,298 C -176,250 -168,210 -148,188 Z",
                   RUST, OUTLINE, 6)
    sleeveL += path("M -196,226 C -216,252 -228,288 -232,326 C -236,362 -234,398 -230,426 "
                    "L -216,427 C -220,392 -220,350 -214,314 C -208,272 -192,240 -176,214 Z",
                    RUST_HI, None, 0)
    sleeveR = path("M 154,176 C 196,186 226,232 236,300 C 240,346 238,392 232,430 "
                   "L 172,434 C 174,394 176,344 176,298 C 176,250 168,210 148,188 Z",
                   RUST, OUTLINE, 6)
    sleeveR += path("M 196,210 C 220,244 234,286 238,330 C 240,366 238,400 232,430 "
                    "L 212,431 C 220,392 222,342 216,294 C 210,252 196,222 180,204 Z",
                    RUST_SH, None, 0)
    P.append(g(sleeveL + sleeveR, id=f"{uid}-sleeves"))

    def rib_cuff(x0, y0, x1, y1, iid):
        cw = rect(x0, y0, x1 - x0, 22, RUST_HI, rx=8, stroke=OUTLINE, sw=5)
        cw += "".join(line(x, y0 + 5, x, y1 - 3, RUST_SH, 3.5) for x in range(x0 + 12, x1 - 8, 12))
        return g(cw, id=iid)
    P.append(rib_cuff(-238, 420, -170, 442, f"{uid}-cuff-l"))
    P.append(rib_cuff(170, 420, 238, 442, f"{uid}-cuff-r"))

    # ---- rust-orange cardigan body (long, to the hips)
    body = path("M -58,156 L -166,180 C -178,198 -186,234 -188,286 C -190,348 -186,430 -178,492 "
                "C -110,512 110,512 178,492 C 186,430 190,348 188,286 C 186,234 178,198 166,180 "
                "L 58,156 Z", RUST, OUTLINE, 6)
    body += path("M 188,260 C 190,340 186,430 178,492 C 152,499 126,504 96,506 "
                 "C 132,438 146,330 122,194 C 158,208 184,228 188,260 Z", RUST_SH, None, 0)
    body += path("M -172,214 C -180,286 -182,384 -176,466 C -172,390 -168,294 -154,226 Z",
                 RUST_HI, None, 0)
    body += path("M -154,412 C -134,406 -110,404 -84,406 L -82,458 C -108,462 -132,462 -152,458 Z "
                 "M 154,412 C 134,406 110,404 84,406 L 82,458 C 108,462 132,462 152,458 Z",
                 "none", RUST_SH, 4.5)
    body += line(0, 262, 0, 492, RUST_SH, 5)
    for by in (315, 365, 415, 462):
        body += circle(0, by, 9, AMBER, OUTLINE, 5)
    body += path("M -180,468 C -110,486 110,486 180,468 L 178,492 C 110,512 -110,512 -178,492 Z",
                 RUST_SH, OUTLINE, 5)
    for rx_ in range(-154, 158, 28):
        t = 1 - (rx_ / 180.0) ** 2
        body += line(rx_, 475 + 11 * t, rx_, 493 + 14 * t, RUST_HI, 3.5)
    body += path("M -58,160 L -86,174 L -18,286 L 0,258 Z", RUST_HI, OUTLINE, 5)
    body += path("M 58,160 L 86,174 L 18,286 L 0,258 Z", RUST_HI, OUTLINE, 5)
    P.append(g(body, id=f"{uid}-cardigan-full"))

    # ---- hands + phone
    handL = ellipse(-203, 462, 20, 27, SKIN, OUTLINE, 6, transform="rotate(6 -203 462)")
    handL += ellipse(-186, 458, 7.5, 14, SKIN, OUTLINE, 4.5, transform="rotate(-18 -186 458)")
    handL += path("M -212,462 Q -204,472 -192,474", "none", SKIN_SH, 4)
    P.append(g(handL, id=f"{uid}-hand-l"))
    if phone:
        handR = ellipse(202, 460, 20, 27, SKIN, OUTLINE, 6, transform="rotate(-8 202 460)")
        P.append(g(handR, id=f"{uid}-hand-r"))
        ph = rect(-27, -50, 54, 100, "#0D0F1C", rx=11, stroke=OUTLINE, sw=6)
        ph += rect(-19, -40, 38, 72, f"url(#{uid}-screen)", rx=5, stroke=None, sw=None)
        ph += line(0, -45, 0, -43, OUTLINE, 3)
        ph += circle(0, 41, 4.5, None, OUTLINE, 3)
        P.append(g(ph, id=f"{uid}-phone-full", transform="translate(216,466) rotate(9)"))
        thumb = ellipse(190, 482, 9, 16, SKIN, OUTLINE, 5, transform="rotate(28 190 482)")
        thumb += path("M 186,478 Q 192,484 196,492", "none", SKIN_SH, 3)
        P.append(g(thumb, id=f"{uid}-thumb-r"))
    else:
        handR = ellipse(203, 462, 20, 27, SKIN, OUTLINE, 6, transform="rotate(-6 203 462)")
        P.append(g(handR, id=f"{uid}-hand-r"))

    # ---- head, neck and braid (head layers without the bust cardigan)
    P.append(sitter_face(eyes="open", mouth="neutral", brows="neutral", cx=0, cy=0, s=1.0,
                         uid=uid, cardigan=False))

    inner = (f"<defs>{''.join(D)}</defs>" if D else "") + "".join(P)
    return g(inner, id=f"{uid}-sitter-full", transform=f"translate({cx},{cy}) scale({s})")


def sitter_back(cx=0, cy=0, s=1.0, uid="back", glow=True, phone=True):
    P = []
    D = []
    if glow:
        D.append(rg(f"{uid}-glow", [(0, PHONE, 0.78), (0.45, PHONE, 0.3), (1, PHONE, 0)]))
    P.append(ellipse(-114, 6, 13, 21, SKIN, OUTLINE, 6) + ellipse(114, 6, 13, 21, SKIN, OUTLINE, 6))
    P.append(g(path("M -122,330 L 122,330 C 130,420 132,520 130,640 L 16,640 L 0,486 L -16,640 L -130,640 "
                    "C -132,520 -130,420 -122,330 Z", JEANS, OUTLINE, 6) +
               path("M -122,330 L -80,330 C -86,430 -86,540 -82,640 L -130,640 C -132,520 -130,420 -122,330 Z",
                    JEANS_SH, None, 0) +
               line(0, 380, 0, 486, OUTLINE, 5) +
               path("M -74,360 Q -52,384 -30,392 M 74,360 Q 52,384 30,392", "none", OUTLINE, 5),
               id=f"{uid}-jeans"))
    P.append(g(path("M -208,372 C -204,240 -150,156 -58,128 L -36,110 L 36,110 L 58,128 "
                    "C 150,156 204,240 208,372 Z", RUST, OUTLINE, 6) +
               path("M 208,372 C 204,240 150,156 58,128 L 40,132 C 104,164 152,250 160,372 Z",
                    RUST_SH, None, 0) +
               line(0, 156, 0, 340, RUST_SH, 5) +
               path("M -58,130 C -24,150 24,150 58,130 L 64,144 C 26,166 -26,166 -64,144 Z",
                    RUST_HI, OUTLINE, 6) +
               path("M -208,372 L -208,344 L 208,344 L 208,372 Z", RUST_SH, OUTLINE, 6) +
               "".join(line(x, 348, x, 370, RUST, 4) for x in range(-190, 200, 26)),
               id=f"{uid}-cardigan-back"))
    if phone:
        P.append(g(path("M 132,168 C 182,190 214,248 228,300 L 176,318 C 162,270 142,226 112,196 Z",
                        RUST, OUTLINE, 6),
                   id=f"{uid}-arm-right"))
        D.append(lg(f"{uid}-screen", [(0, "#EAF4FC"), (1, "#A9C9DF")], x1=0, y1=0, x2=0, y2=1))
        arm2 = path("M 190,306 C 214,318 240,312 252,290 L 268,238 L 222,224 L 208,276 Z", RUST_SH, OUTLINE, 6)
        arm2 += line(226, 232, 266, 246, OUTLINE, 5)
        hand = ellipse(240, 250, 22, 27, SKIN, OUTLINE, 6)
        phone_svg = g(rect(-27, -52, 54, 104, "#0D0F1C", rx=11, stroke=OUTLINE, sw=6) +
                      rect(-19, -42, 38, 76, f"url(#{uid}-screen)", rx=5, stroke=None, sw=None) +
                      line(0, -47, 0, -45, OUTLINE, 3) +
                      circle(0, 42, 5, None, OUTLINE, 3.5),
                      id=f"{uid}-phone", transform="translate(246,232) rotate(10)")
        fingers = "".join(ellipse(216, y, 8, 12, SKIN, OUTLINE, 4.5) for y in (224, 240, 256, 271))
        P.append(g(arm2 + hand + phone_svg + fingers, id=f"{uid}-handset-side"))
        if glow:
            P.append(circle(246, 232, 120, f"url(#{uid}-glow)", None, 0))
    P.append(g(path("M 0,-152 C -74,-152 -116,-100 -116,-34 C -116,22 -108,74 -92,110 "
                    "C -72,130 -34,136 0,136 C 34,136 72,130 92,110 C 108,74 116,22 116,-34 "
                    "C 116,-100 74,-152 0,-152 Z", HAIR, OUTLINE, 6) +
               path("M -64,-112 C -36,-136 10,-140 44,-122", "none", HAIR_HI, 7) +
               path("M -88,-40 C -93,-8 -89,22 -79,48", "none", HAIR_HI, 6) +
               path("M 76,-96 C 94,-76 100,-48 98,-24", "none", HAIR_HI, 5) +
               path("M -8,-142 C -16,-80 -20,-10 -10,60", "none", HAIR_SH, 5),
               id=f"{uid}-hair-back-head"))
    P.append(braid_svg(cx=6, top=120, n=5, step=40, uid=uid, ident="braid-back"))
    inner = (f"<defs>{''.join(D)}</defs>" if D else "") + "".join(P)
    return g(inner, id=f"{uid}-sitter-back", transform=f"translate({cx},{cy}) scale({s})")


def _profile_eye(kind, uid):
    if kind == "closed":
        out = path("M 28,-40 C 40,-30 56,-30 64,-40", "none", OUTLINE, 9)
        out += line(63, -42, 73, -48, OUTLINE, 6.5)
        out += path("M 34,-58 Q 48,-64 60,-56", "none", SKIN_SH, 4.5)
        return out
    if kind == "wide":
        sclera = "M 28,-40 C 38,-58 58,-58 64,-40 C 58,-30 38,-28 28,-40 Z"
        gx, gy, ir, pr, hr = 51, -42, 8.4, 3.8, 2.8
    else:
        sclera = "M 29,-40 C 39,-52 57,-53 64,-40 C 57,-32 39,-31 29,-40 Z"
        gx, gy, ir, pr, hr = 51, -40, 8.8, 4.1, 2.9
        if kind == "left":
            gx, gy = 45, -40
    cid = f"{uid}-pclip"
    out = f'<defs><clipPath id="{cid}"><path d="{sclera}"/></clipPath></defs>'
    out += path(sclera, CREAM, OUTLINE, 5)
    out += g(circle(gx, gy, ir, IRIS, OUTLINE, 2.5) + circle(gx, gy, pr, OUTLINE, None, 0) +
             circle(gx - hr, gy - hr * 0.8, hr, CREAM, None, 0), clip_path=f"url(#{cid})")
    if kind == "wide":
        out += path("M 27,-41 C 38,-60 59,-60 66,-41", "none", OUTLINE, 9)
        out += line(64, -45, 74, -51, OUTLINE, 6.5)
        out += path("M 36,-66 Q 50,-72 62,-64", "none", SKIN_SH, 4.5)
    else:
        out += path("M 28,-40 C 38,-56 58,-57 65,-40 L 61,-39 C 55,-49 42,-49 32,-39 Z", SKIN, None, 0)
        out += path("M 31,-40 C 39,-49 53,-50 61,-39", "none", OUTLINE, 8.5)
        out += line(63, -43, 73, -49, OUTLINE, 6.5)
        out += path("M 34,-60 Q 48,-66 60,-58", "none", SKIN_SH, 4.5)
    return out


def sitter_profile(cx=0, cy=0, s=1.0, facing="right", eyes="wide", mouth="worried", brows="worried",
                   uid="prof", handset=True, glow=True):
    P, D = [], []
    if glow:
        D.append(rg(f"{uid}-glow", [(0, PHONE, 0.85), (0.42, PHONE, 0.34), (1, PHONE, 0)], r=0.5))
    if glow and handset:
        P.append(circle(26, -4, 230, f"url(#{uid}-glow)", None, 0))
    P.append(g(path("M 30,-104 C 44,-116 36,-142 8,-150 C -40,-160 -88,-128 -94,-70 "
                    "C -98,-28 -94,30 -82,82 C -78,98 -62,102 -50,92 C -60,60 -66,20 -62,-8 "
                    "C -58,-32 -46,-52 -28,-64 C -12,-74 2,-86 8,-98 C 14,-108 22,-110 30,-104 Z",
                    HAIR, OUTLINE, 6) +
               path("M -64,-118 C -42,-138 -12,-144 10,-138", "none", HAIR_HI, 7) +
               path("M -88,-44 C -92,-12 -88,20 -80,48", "none", HAIR_HI, 6),
               id=f"{uid}-hair-profile"))
    P.append(g(path("M -196,360 C -190,250 -140,172 -62,128 C -30,112 30,110 58,128 "
                    "C 104,154 136,236 144,360 Z", RUST, OUTLINE, 6) +
               path("M 144,360 C 136,236 104,154 58,128 L 44,134 C 90,164 118,248 124,360 Z",
                    RUST_SH, None, 0) +
               path("M -74,132 C -40,148 8,150 46,136 L 52,152 C 12,168 -44,166 -82,146 Z",
                    RUST_HI, OUTLINE, 6),
               id=f"{uid}-cardigan-profile"))
    P.append(braid_svg(cx=-132, top=84, n=5, step=40, uid=uid, ident="braid-profile"))
    P.append(g(path("M -26,78 L -40,128 C -16,146 22,150 46,142 L 44,88 Z", SKIN, OUTLINE, 6) +
               path("M -24,86 L -34,116 Q -4,132 24,128 L 40,100 Z", SKIN_SH, None, 0),
               id=f"{uid}-neck-profile"))
    P.append(g(path("M 30,-104 C 56,-98 72,-80 72,-56 C 72,-44 66,-36 66,-24 C 66,-14 70,-6 78,2 "
                    "C 86,10 96,18 94,26 C 92,32 82,32 72,28 C 68,34 76,38 80,42 C 82,46 78,48 74,50 "
                    "C 80,52 84,58 80,66 C 76,76 70,84 56,88 C 34,96 6,96 -16,88 C -44,78 -62,50 -68,20 "
                    "C -74,-24 -72,-70 -48,-96 C -28,-116 2,-118 30,-104 Z", SKIN, OUTLINE, 6) +
               path("M 30,-102 C 54,-96 70,-78 71,-56 C 60,-74 40,-84 18,-80 C 2,-76 -10,-64 -18,-50 "
                    "C -34,-70 -46,-86 -48,-94 C -28,-114 2,-116 30,-102 Z", SKIN_SH, None, 0) +
               path("M -62,48 C -46,72 -18,90 22,92 C -6,86 -30,66 -44,42 Z", SKIN_SH, None, 0) +
               ellipse(40, 14, 12, 7.5, SKIN_BLUSH, None, 0, opacity=0.65) +
               path("M 80,24 Q 86,27 90,23", "none", OUTLINE, 4),
               id=f"{uid}-face-skin-profile"))
    P.append(g(ellipse(-14, 2, 13, 19, SKIN, OUTLINE, 6) +
               path("M -18,-8 Q -6,-2 -12,12", "none", SKIN_SH, 4),
               id=f"{uid}-ear-profile"))
    bmap = {
        "neutral": "M 24,-64 Q 46,-74 66,-64",
        "raised": "M 24,-70 Q 46,-86 66,-72",
        "worried": "M 22,-56 Q 42,-62 62,-74",
    }
    P.append(g(path(bmap[brows], "none", BROW, 10), id=f"{uid}-brows-{brows}"))
    P.append(g(_profile_eye(eyes, uid), id=f"{uid}-eyes-{eyes}"))
    if mouth == "neutral":
        m = path("M 66,46 Q 76,50 84,44", "none", OUTLINE, 6.5)
    elif mouth == "o":
        m = ellipse(75, 46, 7, 8.5, MOUTH_IN, OUTLINE, 5.5)
        m += ellipse(75, 50, 3.8, 2.8, "#8E3B3F", None, 0)
    else:
        m = path("M 64,54 Q 74,44 84,50", "none", OUTLINE, 6.5)
    P.append(g(m, id=f"{uid}-mouth-{mouth}"))
    if handset:
        sleeve = path("M 0,360 C 12,250 22,150 34,70 L 92,84 C 94,160 102,256 112,360 Z",
                      RUST, OUTLINE, 6)
        sleeve += path("M 34,70 L 92,84 L 90,102 L 32,88 Z", RUST_HI, OUTLINE, 5)
        sleeve += "".join(line(x, 100 + (x - 36) * 0.22, x + 2, 140 + (x - 36) * 0.2, RUST_SH, 4)
                           for x in (46, 58, 70, 82))
        P.append(g(sleeve, id=f"{uid}-sleeve"))
        P.append(g(path("M 62,70 C 54,100 86,114 78,144 C 72,172 104,184 96,214 C 90,238 112,250 106,272",
                        "none", "#141926", 8) +
                   path("M 62,70 C 54,100 86,114 78,144 C 72,172 104,184 96,214 C 90,238 112,250 106,272",
                        "none", NIGHT3, 3),
                   id=f"{uid}-cord"))
        P.append(g(ellipse(36, 66, 25, 20, SKIN, OUTLINE, 6), id=f"{uid}-palm"))
        hs = ellipse(-12, -8, 27, 35, NIGHT3, OUTLINE, 6, transform="rotate(8 -12 -8)")
        hs += ellipse(-12, -8, 13, 20, NIGHT2, OUTLINE, 4, transform="rotate(8 -12 -8)")
        hs += path("M -24,20 C -6,44 20,60 52,62 L 57,42 C 33,40 12,30 -4,8 Z", "#343A48", OUTLINE, 6)
        hs += ellipse(64, 56, 17, 15, NIGHT3, OUTLINE, 6, transform="rotate(-10 64 56)")
        hs += ellipse(67, 56, 8.5, 7.5, NIGHT2, OUTLINE, 4, transform="rotate(-10 67 56)")
        P.append(g(hs, id=f"{uid}-handset"))
        fingers = ""
        for (fx, fy) in [(16, 42), (27, 48), (38, 54), (49, 59)]:
            fingers += (f'<g transform="rotate(36 {fx} {fy})">' +
                        ellipse(fx, fy, 8.5, 12.5, SKIN, OUTLINE, 5) + '</g>')
        P.append(g(fingers, id=f"{uid}-fingers"))
        if glow:
            P.append(g(path("M -28,-32 C -34,-14 -34,8 -24,24", "none", PHONE, 4, opacity=0.75) +
                       path("M 50,46 C 54,52 56,58 56,64", "none", PHONE, 4, opacity=0.75),
                       id=f"{uid}-rim-light"))
    inner = (f"<defs>{''.join(D)}</defs>" if D else "") + "".join(P)
    wrap = "" if facing == "right" else "scale(-1,1)"
    tf = f"translate({cx},{cy}) scale({s}) {wrap}".strip()
    return g(inner, id=f"{uid}-sitter-profile", transform=tf)
