"""Consistent characters for THE 3:33 CALL v2.

- The Sitter: warm tan skin, dark centre-parted hair with one thick braid over her
  shoulder, rust-orange cardigan. One face model is reused in every shot (front,
  phone-call pose, back view, eye close-up, choice-card panel).
- June: pale girl, long straight black hair with a lock over one eye, white nightdress.
- Family photo kids.

Style: clean shapes, gradient shading, thin line work, no thick comic outlines.
"""
from vlib import *  # noqa: F401,F403

# ---- sitter palette -------------------------------------------------------
S_SKIN_HI, S_SKIN, S_SKIN_SH = "#F3CBAD", "#E3AE8D", "#C4896B"
S_BLUSH = "#DD8E76"
S_LIP, S_LIP_DK, S_MOUTH = "#BC625C", "#8A3A3C", "#3A161C"
S_HAIR, S_HAIR_HI, S_HAIR_DK = "#221F33", "#443E63", "#131120"
S_RUST, S_RUST_SH, S_RUST_HI = "#D06A36", "#A24621", "#E88650"
S_TOP = "#1D2838"
S_IRIS, S_IRIS_L, S_IRIS_DK = "#6A452C", "#8A5E3E", "#2C1A10"
S_BROW, S_LASH = "#231C2B", "#17131F"

# ---- june palette ---------------------------------------------------------
J_SKIN_HI, J_SKIN, J_SKIN_SH = "#F4F7F8", "#DCE4E8", "#B9C5CF"
J_HAIR, J_HAIR_HI, J_HAIR_DK = "#171A26", "#343B58", "#0C0E16"
J_DRESS, J_DRESS_SH, J_DRESS_HI = "#E8EDF0", "#B7C3CD", "#FAFCFD"
J_IRIS, J_IRIS_L, J_IRIS_DK = "#5D4C7C", "#7D6AA0", "#231B33"


def _sitter_defs(uid):
    d = [grad_lin(uid + "-skin", [(0, S_SKIN_HI), (0.6, S_SKIN), (1, "#D79F7F")]),
         grad_lin(uid + "-hair", [(0, "#2A2642"), (0.55, S_HAIR), (1, S_HAIR_DK)]),
         grad_lin(uid + "-rust", [(0, "#DE7741"), (0.5, S_RUST), (1, "#B45329")]),
         grad_lin(uid + "-rust2", [(0, S_RUST_HI), (1, "#C05A2C")]),
         grad_lin(uid + "-top", [(0, "#26334A"), (1, "#141C29")]),
         grad_lin(uid + "-graph", [(0, "#4C5A72"), (0.45, "#2C3649"), (1, "#141A27")]),
         grad_lin(uid + "-scl", [(0, "#FFFDF7"), (1, "#E9DFD0")]),
         grad_lin(uid + "-iris", [(0, S_IRIS_L), (0.55, S_IRIS), (1, S_IRIS_DK)]),
         grad_lin(uid + "-screen", [(0, "#F2FAFF"), (1, "#A8D3EC")]),
         grad_lin(uid + "-cord", [(0, "#39445A"), (1, "#101622")])]
    return defs(*d)


def sitter_defs(uid):
    """Public wrapper: gradients for the sitter face model (needed by eye close-ups)."""
    return _sitter_defs(uid)


def _eye(kind, uid, gaze=0.0):
    """One eye, local coords, centred on 0,0."""
    if kind == "closed":
        # keep the same eye-socket footprint as the open eye: lid tone + upper crease
        o = ellipse(0, -2, 33, 25, "#EFC5A8", None, 0, opacity=0.95)
        o += ellipse(0, 5, 25, 14, "#D7A082", None, 0, opacity=0.5)
        o += path("M -36,0 C -31,-22 -15,-30 1,-30 C 17,-30 32,-20 37,-1", "none", "#C08A6E", 3.2, opacity=0.6)
        o += path("M -30,1 C -18,15 16,15 30,1", "none", S_LASH, 6.2)
        o += line(-30, 2, -40, 0, S_LASH, 4.5) + line(-26, 8, -33, 15, S_LASH, 4)
        o += path("M -24,-13 Q 0,-21 24,-13", "none", S_SKIN_SH, 3.4, opacity=0.8)
        o += path("M -16,18 Q 0,23 17,17", "none", S_SKIN_SH, 2.6, opacity=0.5)
        return o
    if kind == "wide":
        scl = "M -32,2 C -29,-19 -15,-28 0,-28 C 16,-28 30,-18 33,0 C 30,16 16,23 0,23 C -16,23 -29,15 -32,2 Z"
        ir, pr, hr = 12.0, 4.8, 3.8
        lash = "M -36,0 C -31,-23 -15,-32 1,-32 C 17,-32 33,-22 38,-2"
        crease = "M -24,-36 Q 0,-44 25,-35"
        lower = "M -20,21 Q 0,28 22,19"
    else:
        scl = "M -31,2 C -27,-13 -13,-20 0,-20 C 14,-20 27,-13 31,0 C 27,13 14,19 0,19 C -13,19 -27,13 -31,2 Z"
        ir, pr, hr = 13.5, 6.2, 3.6
        lash = "M -34,0 C -28,-16 -12,-23 1,-23 C 16,-23 30,-15 35,-1"
        crease = "M -23,-27 Q 0,-34 23,-26"
        lower = "M -20,17 Q 0,23 21,16"
    cid = uid + "-eclip"
    out = '<defs><clipPath id="%s"><path d="%s"/></clipPath></defs>' % (cid, scl)
    out += path(scl, "url(#%s-scl)" % uid, "#3A2A26", 2.6)
    gx, gy = gaze, (1.0 if kind == "wide" else 1.5)
    iris = circle(gx, gy, ir + 1.6, S_IRIS_DK, None, 0)
    iris += circle(gx, gy, ir, "url(#%s-iris)" % uid, None, 0)
    iris += path("M %s,%s A %s %s 0 0 1 %s,%s" % (gx - ir + 2.5, gy + 2, ir - 2.5, ir - 2.5, gx + ir - 2.5, gy + 2),
                 "none", "#B98A5E", 2.4, opacity=0.55)
    iris += circle(gx, gy, pr, "#0B0806", None, 0)
    iris += circle(gx - hr * 1.05, gy - hr * 1.0, hr, "#FFFAF0", None, 0)
    iris += circle(gx + hr * 1.25, gy + hr * 1.1, hr * 0.42, "#FFFAF0", None, 0, opacity=0.8)
    out += g(iris, clip_path="url(#%s)" % cid)
    out += path(lash, "none", S_LASH, 6.2)
    out += line(33, -5, 43, -11, S_LASH, 5)
    out += line(31, -2, 40, -3, S_LASH, 4)
    out += path(lower, "none", S_SKIN_SH, 2.6, opacity=0.55)
    out += path(crease, "none", S_SKIN_SH, 3.2, opacity=0.8)
    return out


def _brows(kind):
    L = {"neutral": "M -78,-45 Q -50,-60 -20,-53",
         "raised": "M -78,-60 Q -50,-78 -20,-68",
         "worried": "M -78,-42 Q -54,-46 -21,-62"}[kind]
    R = {"neutral": "M 78,-45 Q 50,-60 20,-53",
         "raised": "M 78,-60 Q 50,-78 20,-68",
         "worried": "M 78,-42 Q 54,-46 21,-62"}[kind]
    return path(L, "none", S_BROW, 9.5) + path(R, "none", S_BROW, 9.5)


def _mouth(kind):
    if kind == "neutral":
        o = path("M -22,56 Q -11,50 0,53 Q 11,50 22,56 Q 12,62 0,62 Q -12,62 -22,56 Z", S_LIP, None, 0)
        o += path("M -24,55 Q 0,63 24,55", "none", S_LIP_DK, 2.8)
        o += path("M -9,66 Q 0,69 9,66", "none", S_SKIN_SH, 2.6, opacity=0.6)
        return o
    if kind == "parted":
        o = ellipse(0, 63, 11.5, 9.5, S_MOUTH, None, 0)
        o += ellipse(0, 67, 6, 4, "#6E2A31", None, 0)
        o += path("M -24,56 Q -11,49 0,52 Q 11,49 24,56 Q 12,55 0,56 Q -12,55 -24,56 Z", S_LIP, None, 0)
        o += path("M -17,70 Q 0,81 17,70 Q 0,75 -17,70 Z", S_LIP, None, 0)
        o += path("M -23,56 Q 0,78 23,56", "none", S_LIP_DK, 2.4, opacity=0.8)
        return o
    if kind == "worried":
        o = path("M -21,65 Q -9,57 0,60 Q 9,57 21,65 Q 10,68 0,67 Q -10,68 -21,65 Z", S_LIP, None, 0)
        o += path("M -23,65 Q 0,66 23,65", "none", S_LIP_DK, 2.8)
        o += path("M -8,72 Q 0,74 8,72", "none", S_SKIN_SH, 2.4, opacity=0.55)
        return o
    raise ValueError(kind)


def _braid(x0, y0, n=5, step=46, size=1.0, uid="sit"):
    """Thick braid hanging down from (x0, y0). Draws over the shoulder."""
    o, x = [], x0
    for i in range(n):
        y = y0 + i * step
        x += (7 if i % 2 == 0 else -7) * size
        rx, ry = 31 * size, 25 * size
        rot = -22 if i % 2 == 0 else 22
        link = ellipse(0, 0, rx, ry, "url(#%s-hair)" % uid, "#0B0912", 2.2)
        link += path("M %s,%s Q 0,%s %s,%s" % (-rx * 0.5, -ry * 0.28, -ry * 0.62, rx * 0.52, -ry * 0.28),
                     "none", S_HAIR_HI, 5 * size, opacity=0.75)
        link += path("M %s,%s Q 0,%s %s,%s" % (-rx * 0.36, ry * 0.36, ry * 0.5, rx * 0.4, ry * 0.34),
                     "none", S_HAIR_DK, 4 * size, opacity=0.6)
        o.append(g(link, transform="translate(%s,%s) rotate(%s)" % (x, y, rot)))
    ty = y0 + (n - 1) * step + 28 * size
    o.append(ellipse(x, ty, 17 * size, 11 * size, AMBER, "#7A5418", 2))
    o.append(path("M %s,%s C %s,%s %s,%s %s,%s C %s,%s %s,%s %s,%s Z" % (
        x - 13 * size, ty + 8 * size, x - 19 * size, ty + 32 * size, x - 7 * size, ty + 42 * size, x - 2 * size, ty + 58 * size,
        x + 7 * size, ty + 40 * size, x + 18 * size, ty + 30 * size, x + 13 * size, ty + 8 * size),
        "url(#%s-hair)" % uid, "#0B0912", 2))
    return "".join(o), x


def sitter_head(eyes="open", brows="neutral", mouth="neutral", uid="sit", hair=True, braid=True,
                braid_top=(112, 98), braid_n=5, braid_size=1.0, ears=True):
    """The Sitter's head in local coords (centre of face at 0,0). Same model every time."""
    o = []
    if hair:
        o.append(path("M 0,-168 C -80,-168 -132,-118 -132,-44 C -132,26 -124,96 -106,158 "
                      "C -96,184 -62,196 -30,190 L 30,190 C 62,196 96,184 106,158 "
                      "C 124,96 132,26 132,-44 C 132,-118 80,-168 0,-168 Z", "url(#%s-hair)" % uid, "#0B0912", 2.6))
        o.append(path("M -108,-56 C -116,2 -110,70 -92,128", "none", S_HAIR_HI, 8, opacity=0.35))
    # neck
    o.append(path("M -34,84 L -42,158 Q 0,178 42,158 L 34,84 Z", "#D7A080", None, 0))
    o.append(path("M -34,86 L -30,122 Q 0,142 30,122 L 34,86 Z", "#B97F62", None, 0, opacity=0.5))
    # face
    o.append(path("M 0,-126 C 66,-126 104,-84 104,-24 C 104,30 86,76 46,100 "
                  "C 22,114 -22,114 -46,100 C -86,76 -104,30 -104,-24 C -104,-84 -66,-126 0,-126 Z",
                  "url(#%s-skin)" % uid, "#8F5C48", 2.4))
    o.append(path("M 104,-24 C 104,30 86,76 46,100 C 60,66 68,22 66,-12 C 64,-46 52,-82 26,-108 "
                  "C 68,-98 104,-70 104,-24 Z", "#B77D61", None, 0, opacity=0.42))
    o.append(ellipse(-20, -66, 48, 24, "#FFE4CB", None, 0, opacity=0.34))
    o.append(ellipse(-58, 34, 17, 8.5, S_BLUSH, None, 0, opacity=0.36))
    o.append(ellipse(58, 34, 17, 8.5, S_BLUSH, None, 0, opacity=0.36))
    # side strands framing the face
    o.append(path("M -112,-46 C -119,4 -113,56 -98,96", "none", "url(#%s-hair)" % uid, 13))
    o.append(path("M 112,-46 C 119,4 113,56 98,96", "none", "url(#%s-hair)" % uid, 13))
    # ears (peek under hair)
    if ears:
        o.append(ellipse(-102, 18, 12, 19, S_SKIN, "#8F5C48", 2))
        o.append(ellipse(102, 18, 12, 19, S_SKIN, "#8F5C48", 2))
    if hair:
        # top hair cap with a centre part and hairline over the forehead
        o.append(path("M -118,-40 C -113,-104 -64,-166 0,-166 C 64,-166 113,-104 118,-40 "
                      "C 104,-74 84,-96 56,-106 C 34,-113 16,-124 6,-139 L -6,-139 "
                      "C -16,-124 -34,-113 -56,-106 C -84,-96 -104,-74 -118,-40 Z",
                      "url(#%s-hair)" % uid, "#0B0912", 2.4))
        # centre-parted side curtains framing the face
        o.append(path("M 0,-162 C -68,-162 -116,-116 -116,-44 C -112,-84 -92,-108 -62,-116 "
                      "C -38,-122 -14,-134 -2,-152 Z", "url(#%s-hair)" % uid, None, 0))
        o.append(path("M 0,-162 C 68,-162 116,-116 116,-44 C 112,-84 92,-108 62,-116 "
                      "C 38,-122 14,-134 2,-152 Z", "url(#%s-hair)" % uid, None, 0))
        o.append(path("M 0,-160 L 0,-136", "none", "#0B0912", 3.4))
        o.append(path("M -72,-124 C -42,-150 -6,-154 20,-146", "none", S_HAIR_HI, 7, opacity=0.75))
        o.append(path("M 40,-142 C 70,-128 92,-102 100,-72", "none", S_HAIR_HI, 5, opacity=0.45))
        o.append(path("M -98,-80 C -106,-54 -108,-26 -104,2", "none", S_HAIR_HI, 4.5, opacity=0.4))
    # brows + eyes
    o.append(_brows(brows))
    gx = {"open": 0.0, "wide": 0.0, "left": -8.5, "right": 8.5, "closed": 0.0}[eyes]
    eyeL = _eye(eyes, uid, gaze=gx)
    eyeR = _eye(eyes, uid, gaze=-gx)
    o.append(g(eyeL, transform="translate(-42,-6)"))
    o.append(g(eyeR, transform="translate(42,-6) scale(-1,1)"))
    # nose
    o.append(path("M 5,-6 Q 11,10 3,17 Q -3,22 -9,16", "none", "#AD775E", 3.6, opacity=0.95))
    o.append(ellipse(-5, 18.5, 4, 2, "#965F4B", None, 0, opacity=0.55))
    o.append(path("M 1,-12 Q 4,-2 4,6", "none", "#FFE6D0", 4.5, opacity=0.4))
    # mouth
    o.append(_mouth(mouth))
    # braid over her right shoulder (viewer's left)
    if braid:
        b, bx = _braid(-braid_top[0], braid_top[1], n=braid_n, step=46 * braid_size, size=braid_size, uid=uid)
        o.append(b)
    return "".join(o)


def _handset(uid, hx=134.0, hy=-2.0, rot=6.0):
    """Vintage handset held to her left ear (viewer's right). Local coords around the earpiece."""
    hs = [path("M -8,-30 C 14,-34 28,-14 26,8 C 24,30 12,46 18,66 C 26,88 18,108 -2,116 "
               "C -18,122 -34,110 -34,96 C -34,86 -24,82 -16,86 C -6,90 -4,80 -12,70 "
               "C -24,56 -30,38 -26,16 C -24,-4 -18,-20 -8,-30 Z", "url(#%s-graph)" % uid, "#0C111B", 2.6),
          ellipse(0, 0, 29, 38, "url(#%s-graph)" % uid, "#0C111B", 2.6, transform="rotate(8)"),
          ellipse(1, 0, 19, 27, "#222B3D", "#0C111B", 2, transform="rotate(8)")]
    for dx, dy in [(-8, -15), (0, -20), (8, -15), (-6, -4), (6, -4), (0, 7), (-8, -27), (8, -27)]:
        hs.append(circle(1 + dx, dy, 2.5, "#0C111B", None, 0, opacity=0.85))
    hs.append(path("M 20,-26 C 28,-8 28,10 22,26", "none", "#7B8CA8", 4, opacity=0.7))
    hs.append(path("M -24,104 C -30,108 -36,102 -34,94", "none", "#0C111B", 7))
    # cyan rim light from the earpiece
    hs.append(path("M 34,-22 C 44,-2 44,18 36,36", "none", GLOW_HI, 4.5, opacity=0.65))
    hs.append(path("M 28,62 C 36,80 34,98 20,108", "none", GLOW_HI, 4, opacity=0.5))
    return g("".join(hs), transform="translate(%s,%s) rotate(%s)" % (hx, hy, rot))


def _call_arm(uid):
    """Her raised arm, sleeve, hand and the handset at her ear (viewer's right)."""
    o = []
    # coiled cord from the handset, falling down past her shoulder
    cord = (path("M 122,112 C 102,150 134,178 114,214 C 98,246 130,274 112,308 C 98,338 126,368 108,404 "
                 "C 96,430 118,454 108,486", "none", "#0B111C", 12, stroke_dasharray="13 4") +
            path("M 122,112 C 102,150 134,178 114,214 C 98,246 130,274 112,308 C 98,338 126,368 108,404 "
                 "C 96,430 118,454 108,486", "none", "#3A4860", 3.4, opacity=0.9))
    o.append(cord)
    # sleeve rising from the shoulder to the wrist
    sleeve = (path("M 176,446 C 174,360 170,262 162,176 C 158,136 154,104 150,84 L 196,70 "
                   "C 216,116 236,184 250,262 C 262,326 270,390 272,446 Z",
                   "url(#%s-rust)" % uid, "#6E2C14", 2.6) +
              path("M 160,88 C 170,150 186,240 198,340", "none", "#8E3A1C", 5, opacity=0.45) +
              path("M 150,84 L 196,70 L 202,92 L 156,106 Z", "url(#%s-rust2)" % uid, "#7A3016", 2.2) +
              "".join(line(162 + i * 8, 78 + i * 6, 168 + i * 8, 94 + i * 6, "#9A421F", 3) for i in range(4)))
    o.append(sleeve)
    # palm + fingers wrapping the handset, handset on top
    o.append(ellipse(178, 56, 27, 31, S_SKIN, "#8F5C48", 2.2, transform="rotate(-16 178 56)"))
    o.append(_handset(uid))
    for fx, fy, fr in [(146, 30, -22), (139, 46, -16), (136, 62, -10), (137, 78, -4)]:
        o.append(ellipse(fx, fy, 20, 8.8, S_SKIN, "#8F5C48", 2, transform="rotate(%s %s %s)" % (fr, fx, fy)))
        o.append(path("M %s,%s Q %s,%s %s,%s" % (fx - 11, fy - 2, fx, fy + 2.5, fx + 11, fy), "none", "#B77D61", 1.8,
                      opacity=0.7, transform="rotate(%s %s %s)" % (fr, fx, fy)))
    o.append(ellipse(164, 84, 23, 19, S_SKIN, "#8F5C48", 2.2, transform="rotate(-24 164 84)"))
    o.append(path("M 152,88 Q 164,96 176,88", "none", "#B77D61", 2, opacity=0.6))
    return "".join(o)


def sitter_bust(eyes="open", brows="neutral", mouth="neutral", uid="sit", call=False, cardigan=True,
                shadow=True):
    """Head + shoulders bust, origin at face centre. Local width ~ 536."""
    o = [_sitter_defs(uid)]
    if cardigan:
        # shoulders
        body = (path("M -268,446 C -260,316 -200,228 -86,190 C -60,180 -40,166 -30,146 L 0,268 L 30,146 "
                     "C 40,166 60,180 86,190 C 200,228 260,316 268,446 Z", "url(#%s-rust)" % uid, "#6E2C14", 2.6) +
                path("M 268,446 C 260,316 200,228 86,190 L 72,202 C 162,236 214,312 226,446 Z", "#8E3A1C", None, 0, opacity=0.5) +
                path("M -268,446 C -260,316 -200,228 -86,190 L -78,202 C -170,238 -220,314 -230,446 Z", "#E88650", None, 0, opacity=0.28) +
                path("M -30,146 L 0,268 L -20,278 L -64,172 Z", "url(#%s-rust2)" % uid, "#7A3016", 2.2) +
                path("M 30,146 L 0,268 L 20,278 L 64,172 Z", "url(#%s-rust2)" % uid, "#7A3016", 2.2) +
                path("M -46,164 L -28,214 M 46,164 L 28,214", "none", "#8E3A1C", 3.5, opacity=0.6) +
                line(0, 280, 0, 446, "#8E3A1C", 4, opacity=0.65) +
                "".join(circle(0, by, 7.5, AMBER, "#7A5218", 2) for by in (312, 362, 412)) +
                path("M -176,340 Q -150,356 -132,388 M 176,340 Q 150,356 132,388", "none", "#8E3A1C", 4, opacity=0.4))
        o.append(body)
        # dark top under the cardigan opening
        o.append(polygon([(-30, 146), (0, 268), (30, 146), (46, 176), (0, 312), (-46, 176)],
                         "url(#%s-top)" % uid, "#0C111B", 2))
        # collar
        o.append(path("M -62,168 C -30,186 30,186 62,168 L 58,190 C 26,208 -26,208 -58,190 Z",
                      "url(#%s-rust2)" % uid, "#7A3016", 2.2))
        # re-draw lapels over the top
        o.append(path("M -30,146 L 0,268 L -20,278 L -64,172 Z", "url(#%s-rust2)" % uid, "#7A3016", 2.2))
        o.append(path("M 30,146 L 0,268 L 20,278 L 64,172 Z", "url(#%s-rust2)" % uid, "#7A3016", 2.2))
    o.append(sitter_head(eyes=eyes, brows=brows, mouth=mouth, uid=uid))
    if call:
        o.append(_call_arm(uid))
        # soft glow on top (pale phone light from the handset, upper right)
        o.append(halo(uid + "-gl", 150, 6, 240, GLOW, 0.42, 0.36))
        o.append(path("M 104,-42 C 116,4 108,62 66,98", "none", GLOW_HI, 6, opacity=0.45))
        o.append(path("M 126,-66 C 138,-26 136,20 126,62", "none", GLOW_HI, 5, opacity=0.38))
        o.append(halo(uid + "-gl2", 136, -2, 86, GLOW_HI, 0.18, 0.42))
    if shadow:
        pass
    return "".join(o)


def sitter_back(uid="sb", phone=True, braid_side=1):
    """Back view bust, origin at back of head centre. Holds a glowing phone in her right hand."""
    o = [_sitter_defs(uid)]
    # cardigan back
    body = (path("M -246,430 C -238,280 -176,176 -64,142 L -34,128 L 34,128 L 64,142 "
                 "C 176,176 238,280 246,430 Z", "url(#%s-rust)" % uid, "#6E2C14", 2.6) +
            path("M 246,430 C 238,280 176,176 64,142 L 48,150 C 128,190 180,294 188,430 Z",
                 "#8E3A1C", None, 0, opacity=0.5) +
            path("M -246,430 C -238,280 -176,176 -64,142 L -56,152 C -140,192 -190,296 -198,430 Z",
                 "#E88650", None, 0, opacity=0.25) +
            line(0, 168, 0, 430, "#8E3A1C", 4.5, opacity=0.7) +
            path("M -64,146 C -26,168 26,168 64,146 L 74,170 C 28,196 -28,196 -74,170 Z",
                 "url(#%s-rust2)" % uid, "#7A3016", 2.4) +
            path("M -80,300 Q -56,316 -46,350 M 80,300 Q 56,316 46,350", "none", "#8E3A1C", 4, opacity=0.45))
    o.append(body)
    # ears
    o.append(ellipse(-118, 8, 13, 21, S_SKIN, "#8F5C48", 2))
    o.append(ellipse(118, 8, 13, 21, S_SKIN, "#8F5C48", 2))
    # hair back
    o.append(path("M 0,-160 C -78,-160 -124,-108 -124,-38 C -124,24 -116,84 -96,128 "
                  "C -74,158 -34,170 0,170 C 34,170 74,158 96,128 C 116,84 124,24 124,-38 "
                  "C 124,-108 78,-160 0,-160 Z", "url(#%s-hair)" % uid, "#0B0912", 2.6))
    o.append(path("M -66,-124 C -38,-148 8,-152 46,-136", "none", S_HAIR_HI, 8, opacity=0.65))
    o.append(path("M -96,-42 C -102,2 -98,42 -86,74", "none", S_HAIR_HI, 6, opacity=0.45))
    o.append(path("M 84,-100 C 100,-80 108,-50 106,-22", "none", S_HAIR_HI, 5.5, opacity=0.45))
    o.append(path("M -10,-150 C -18,-86 -22,-20 -14,40", "none", S_HAIR_DK, 4.5, opacity=0.6))
    # braid down the back (slightly off-centre)
    b, bx = _braid(10 * braid_side, 148, n=5, step=43, size=0.94, uid=uid)
    o.append(b)
    if phone:
        # raised right arm with the phone
        arm = (path("M 118,180 C 168,196 212,246 236,300 L 190,330 C 170,282 140,240 102,216 Z",
                    "url(#%s-rust)" % uid, "#6E2C14", 2.6) +
               path("M 190,330 C 216,342 242,334 254,310 L 270,262 L 226,246 L 212,296 Z",
                    "#C05A2C", "#7A3016", 2.4) +
               line(228, 252, 268, 266, "#7A3016", 3.2))
        o.append(arm)
        o.append(ellipse(242, 270, 24, 29, S_SKIN, "#8F5C48", 2.2, transform="rotate(24 242 270)"))
        # phone with glowing screen (seen from behind-side)
        ph = (rect(-26, -50, 52, 100, "#0A0F1B", rx=11, stroke="#05070C", sw=2.4) +
              rect(-19, -41, 38, 76, "url(#%s-screen)" % uid, rx=5, stroke=None, sw=None) +
              circle(0, 42, 4.5, "#05070C", None, 0))
        o.append(g(ph, transform="translate(250,246) rotate(-14)"))
        o.append(halo(uid + "-pgl", 250, 246, 190, GLOW, 0.55, 0.4))
        o.append(path("M 224,252 C 208,262 196,276 192,292", "none", GLOW_HI, 4.5, opacity=0.5))
    return "".join(o)


# ===========================================================================
#  JUNE
# ===========================================================================

def _june_defs(uid):
    d = [grad_lin(uid + "-jskin", [(0, J_SKIN_HI), (0.6, J_SKIN), (1, "#C9D3DB")]),
         grad_lin(uid + "-jhair", [(0, "#262C40"), (0.5, J_HAIR), (1, J_HAIR_DK)]),
         grad_lin(uid + "-jdress", [(0, J_DRESS_HI), (0.45, J_DRESS), (1, J_DRESS_SH)]),
         grad_lin(uid + "-jscl", [(0, "#FFFFFF"), (1, "#DDE6EC")]),
         grad_lin(uid + "-jiris", [(0, J_IRIS_L), (0.6, J_IRIS), (1, J_IRIS_DK)])]
    return defs(*d)


def june_head(uid="june", glint=True, visible="right"):
    """June's head, local coords, face centre at 0,0."""
    o = [_june_defs(uid)]
    # long straight hair behind
    o.append(path("M 0,-152 C 92,-152 140,-94 136,-8 C 132,70 146,170 152,282 L 86,282 "
                  "C 98,190 100,104 92,34 C 86,-12 74,-48 44,-72 C 18,-92 -18,-92 -44,-72 "
                  "C -74,-48 -86,-12 -92,34 C -100,104 -98,190 -86,282 L -152,282 "
                  "C -146,170 -132,70 -136,-8 C -140,-94 -92,-152 0,-152 Z", "url(#%s-jhair)" % uid, "#070910", 2.6))
    o.append(path("M -72,-118 C -36,-142 8,-146 46,-130", "none", J_HAIR_HI, 7, opacity=0.55))
    o.append(path("M 112,40 C 118,110 118,190 112,262", "none", J_HAIR_HI, 5, opacity=0.35))
    # neck + shoulders hint
    o.append(rect(-21, 80, 42, 52, J_SKIN_SH, rx=8, stroke=None, sw=None))
    # face
    o.append(path("M 0,-108 C 56,-108 90,-66 90,-14 C 90,34 68,84 28,104 C 12,112 -12,112 -28,104 "
                  "C -68,84 -90,34 -90,-14 C -90,-66 -56,-108 0,-108 Z", "url(#%s-jskin)" % uid, "#7E8B98", 2.4))
    o.append(path("M 90,-14 C 90,34 68,84 28,104 C 40,72 48,30 46,-6 C 44,-44 32,-78 8,-102 "
                  "C 52,-94 90,-66 90,-14 Z", "#AEBBC6", None, 0, opacity=0.5))
    o.append(ellipse(36, 22, 15, 7, "#C9B6C0", None, 0, opacity=0.35))
    # top hair
    o.append(path("M -98,-42 C -84,-116 -28,-150 28,-144 C 84,-138 124,-96 128,-42 "
                  "C 102,-76 62,-86 30,-76 C -2,-66 -36,-66 -56,-78 C -74,-68 -90,-56 -98,-42 Z",
                  "url(#%s-jhair)" % uid, "#070910", 2.4))
    o.append(path("M -60,-118 C -24,-140 24,-140 62,-118", "none", J_HAIR_HI, 6, opacity=0.55))
    # heavy lock of hair over her right eye (viewer's left)
    o.append(path("M -14,-142 C -60,-130 -96,-84 -102,-22 C -106,18 -98,64 -80,100 "
                  "C -70,120 -52,146 -46,178 C -66,168 -86,146 -98,118 C -120,68 -128,8 -120,-38 "
                  "C -112,-92 -74,-134 -14,-142 Z", "url(#%s-jhair)" % uid, "#070910", 2.4))
    o.append(path("M -96,-18 C -102,26 -94,70 -78,102", "none", J_HAIR_HI, 4.5, opacity=0.45))
    o.append(path("M -40,-80 C -66,-54 -82,-16 -84,26", "none", J_HAIR_HI, 4, opacity=0.35))
    # visible eye (her left eye, viewer's right)
    scl = "M 14,-8 C 24,-28 54,-28 68,-8 C 54,8 26,10 14,-8 Z"
    cid = uid + "-eye"
    o.append('<defs><clipPath id="%s"><path d="%s"/></clipPath></defs>' % (cid, scl))
    o.append(path(scl, "url(#%s-jscl)" % uid, "#3C4452", 2.4))
    iris = (circle(42, -9, 12.5, J_IRIS_DK, None, 0) +
            circle(42, -9, 11, "url(#%s-jiris)" % uid, None, 0) +
            circle(42, -9, 5.2, "#08070D", None, 0) +
            circle(37, -13, 3.6, "#FFFFFF", None, 0) +
            circle(47.5, -4, 1.7, "#E8F6FF", None, 0, opacity=0.9))
    o.append(g(iris, clip_path="url(#%s)" % cid))
    o.append(path("M 11,-8 C 23,-31 56,-31 72,-9", "none", "#171B27", 5))
    o.append(line(66, -14, 78, -22, "#171B27", 4))
    o.append(line(63, -10, 74, -11, "#171B27", 3.2))
    o.append(path("M 16,4 C 30,12 52,11 64,-1", "none", "#7E8B98", 2.4, opacity=0.7))
    o.append(path("M 14,-38 Q 42,-48 68,-36", "none", "#2A3047", 5.5, opacity=0.9))
    o.append(path("M 68,-30 Q 82,-24 88,-10", "none", J_HAIR_HI, 3.5, opacity=0.55))
    # nose + mouth (small, pale)
    o.append(path("M 2,10 Q 8,22 0,28 Q -5,31 -10,27", "none", "#98A5B1", 2.8, opacity=0.9))
    o.append(path("M -13,58 Q -6,54 0,56 Q 6,54 13,58 Q 6,62 0,62 Q -6,62 -13,58 Z", "#A98A96", None, 0))
    o.append(path("M -14,58 Q 0,63 14,58", "none", "#7C5F6C", 2.2))
    o.append(path("M -5,68 Q 0,70 5,68", "none", "#98A5B1", 2, opacity=0.6))
    if glint:
        o.append(circle(37, -13, 5.5, "#FFFFFF", None, 0, opacity=0.22))
    return "".join(o)


def june_figure(cx=540, cy=900, s=1.0, uid="june", glint=True):
    """June standing, full figure. Local origin at face centre; dress hem near y=600."""
    P = [_june_defs(uid)]
    # nightdress body
    dress = (path("M -34,104 L 34,104 L 98,232 C 126,326 148,470 160,596 C 100,626 -100,626 -160,596 "
                  "C -148,470 -126,326 -98,232 Z", "url(#%s-jdress)" % uid, "#8C99A6", 2.6) +
             path("M 160,596 C 148,470 126,326 98,232 L 64,184 C 102,296 116,470 114,614 "
                  "C 96,618 74,620 54,620 Z", "#A5B2BE", None, 0, opacity=0.55) +
             path("M -62,292 C -72,392 -72,504 -56,604 M -18,252 C -24,382 -24,506 -12,616 "
                  "M 32,292 C 38,402 40,516 32,612", "none", "#A9B6C1", 4.5, opacity=0.7) +
             path("M -34,104 L 0,152 L 34,104 L 48,116 L 0,178 L -48,116 Z", "#C4CFD8", "#8C99A6", 2.2) +
             "".join(ellipse(0, 186 + i * 26, 3.2, 3.2, "#B5C1CB", None, 0) for i in range(4)))
    # sleeves + hands
    sleeves = (path("M -70,150 C -108,208 -124,318 -118,446 L -80,450 C -80,342 -70,240 -44,174 Z",
                    "url(#%s-jdress)" % uid, "#8C99A6", 2.4) +
               path("M 70,150 C 108,208 124,318 118,446 L 80,450 C 80,342 70,240 44,174 Z",
                    "url(#%s-jdress)" % uid, "#8C99A6", 2.4) +
               rect(-120, 444, 40, 22, "#C4CFD8", rx=6, stroke="#8C99A6", sw=2) +
               rect(80, 444, 40, 22, "#C4CFD8", rx=6, stroke="#8C99A6", sw=2) +
               ellipse(-100, 490, 17, 27, J_SKIN, "#7E8B98", 2) +
               ellipse(100, 490, 17, 27, J_SKIN, "#7E8B98", 2) +
               path("M -106,500 Q -100,508 -92,506 M 106,500 Q 100,508 92,506", "none", "#98A5B1", 2.2))
    P.append(sleeves)
    P.append(dress)
    P.append(june_head(uid=uid, glint=glint))
    return defs(*[]) + g("".join(P), transform="translate(%s,%s) scale(%s)" % (cx, cy, s))


# ===========================================================================
#  FAMILY PHOTO KIDS
# ===========================================================================

KID_SPEC = [
    # x, skin, hair, shirt, style ("boy"|"girl"|"bob"), height scale
    (72, "#D9A17F", "#2B2019", "#3E7C7E", "boy", 0.92),
    (186, "#E3B08E", "#5A3A24", "#C56A33", "girl", 0.96),
    (300, "#E6DDE0", "#17161F", "#D9D2C2", "june", 1.02),
    (414, "#D49B79", "#241B15", "#D8B04A", "boy", 0.94),
    (528, "#E1AC8A", "#3A2A1D", "#4C5C9E", "bob", 0.9),
]


def _kid(cx, base, s, skin, hair, shirt, style, uid, eye_right=False, glint=True):
    """Child bust for the photo. base = y of the bottom edge (~470)."""
    def f(v):
        return round(v, 1)
    o = []
    top = base - 300 * s
    # shoulders / top
    x0, x1 = cx - 56 * s, cx + 56 * s
    o.append(path(f"M {f(x0)},{f(base)} C {f(cx-52*s)},{f(base-58*s)} {f(cx-24*s)},{f(base-78*s)} {f(cx-12*s)},{f(base-84*s)} "
                  f"L {f(cx+12*s)},{f(base-84*s)} C {f(cx+24*s)},{f(base-78*s)} {f(cx+52*s)},{f(base-58*s)} {f(x1)},{f(base)} Z",
                  shirt, "#2A241E", 2))
    o.append(path(f"M {f(x1)},{f(base)} C {f(cx+52*s)},{f(base-58*s)} {f(cx+24*s)},{f(base-78*s)} {f(cx+12*s)},{f(base-84*s)} "
                  f"L {f(cx+12*s)},{f(base-84*s)} C {f(cx+24*s)},{f(base-70*s)} {f(cx+44*s)},{f(base-54*s)} {f(cx+46*s)},{f(base)} Z",
                  "#000000", None, 0, opacity=0.18))
    # neck
    o.append(rect(f(cx - 9 * s), f(base - 108 * s), f(18 * s), f(30 * s), skin, rx=6, stroke=None, sw=None))
    # long hair behind for girls
    if style in ("girl", "bob", "june"):
        long = 92 if style == "june" else (58 if style == "bob" else 0)
        yb = top + 40 * s
        y2 = top + (92 + long) * s
        y1 = top + 70 * s
        for sx in (-1, 1):
            o.append(path(f"M {f(cx+sx*38*s)},{f(yb)} C {f(cx+sx*47*s)},{f(yb+4*s)} {f(cx+sx*47*s)},{f(y1)} {f(cx+sx*40*s)},{f(y2)} "
                          f"L {f(cx+sx*24*s)},{f(y2)} C {f(cx+sx*32*s)},{f(y1)} {f(cx+sx*34*s)},{f(yb+12*s)} {f(cx+sx*38*s)},{f(yb)} Z",
                          hair, "#1A1410", 2))
    # head
    o.append(ellipse(f(cx), f(top + 46 * s), f(36 * s), f(40 * s), skin, "#32261F", 2.2))
    # hair cap
    if style == "boy":
        o.append(path(f"M {f(cx-36*s)},{f(top+40*s)} C {f(cx-38*s)},{f(top+12*s)} {f(cx-18*s)},{f(top+2*s)} {f(cx+2*s)},{f(top+4*s)} "
                      f"C {f(cx+26*s)},{f(top+4*s)} {f(cx+38*s)},{f(top+18*s)} {f(cx+36*s)},{f(top+40*s)} Z", hair, None, 0))
    elif style == "bob":
        o.append(path(f"M {f(cx-38*s)},{f(top+56*s)} C {f(cx-46*s)},{f(top+24*s)} {f(cx-26*s)},{f(top+2*s)} {f(cx)},{f(top+2*s)} "
                      f"C {f(cx+26*s)},{f(top+2*s)} {f(cx+46*s)},{f(top+24*s)} {f(cx+38*s)},{f(top+56*s)} "
                      f"L {f(cx+36*s)},{f(top+30*s)} L {f(cx+22*s)},{f(top+18*s)} L {f(cx-22*s)},{f(top+18*s)} L {f(cx-36*s)},{f(top+30*s)} Z",
                      hair, None, 0))
    elif style == "girl":
        o.append(path(f"M {f(cx-37*s)},{f(top+44*s)} C {f(cx-40*s)},{f(top+14*s)} {f(cx-20*s)},{f(top+2*s)} {f(cx)},{f(top+4*s)} "
                      f"C {f(cx+22*s)},{f(top+2*s)} {f(cx+40*s)},{f(top+14*s)} {f(cx+37*s)},{f(top+44*s)} Z", hair, None, 0))
        for sx in (-1, 1):
            o.append(ellipse(f(cx + sx * 42 * s), f(top + 46 * s), f(10 * s), f(20 * s), hair, None, 0))
    else:  # june: long dark hair + lock over one eye (viewer's right)
        o.append(path(f"M {f(cx-40*s)},{f(top+46*s)} C {f(cx-42*s)},{f(top+12*s)} {f(cx-20*s)},{f(top)} {f(cx)},{f(top+2*s)} "
                      f"C {f(cx+22*s)},{f(top)} {f(cx+42*s)},{f(top+12*s)} {f(cx+40*s)},{f(top+46*s)} Z", hair, None, 0))
        o.append(path(f"M {f(cx-8*s)},{f(top+2*s)} C {f(cx-34*s)},{f(top+10*s)} {f(cx-42*s)},{f(top+44*s)} {f(cx-34*s)},{f(top+66*s)} "
                      f"C {f(cx-28*s)},{f(top+48*s)} {f(cx-20*s)},{f(top+28*s)} {f(cx-8*s)},{f(top+2*s)} Z", hair, None, 0))
    # face features
    if style == "june":
        ex, ey = cx + 13 * s, top + 46 * s
        o.append(ellipse(f(ex), f(ey), f(8 * s), f(6 * s), "#F8F5EE", "#2A2320", 1.6))
        o.append(circle(f(ex + 1 * s), f(ey), f(3.6 * s), "#4B3D68", None, 0))
        o.append(circle(f(ex + 0.5 * s), f(ey), f(1.7 * s), "#09080C", None, 0))
        o.append(circle(f(ex - 1 * s), f(ey - 1.6 * s), f(1.2 * s), "#FFFFFF", None, 0))
        o.append(path(f"M {f(ex-9*s)},{f(ey-4*s)} Q {f(ex)},{f(ey-9*s)} {f(ex+9*s)},{f(ey-3*s)}", "none", "#1A1614", 2.4))
        o.append(path(f"M {f(cx-8*s)},{f(top+74*s)} Q {f(cx)},{f(top+72*s)} {f(cx+8*s)},{f(top+74*s)}", "none", "#8A6A72", 2.2))
    else:
        for sx in (-1, 1):
            ex, ey = cx + sx * 13 * s, top + 46 * s
            o.append(ellipse(f(ex), f(ey), f(5 * s), f(6.2 * s), "#2A2019", None, 0))
            o.append(circle(f(ex - 1.4 * s), f(ey - 2 * s), f(1.5 * s), "#FFF6E6", None, 0, opacity=0.9))
            o.append(path(f"M {f(ex-6*s)},{f(ey-9*s)} Q {f(ex)},{f(ey-12*s)} {f(ex+6*s)},{f(ey-9*s)}", "none", hair, 2.2))
        o.append(path(f"M {f(cx-11*s)},{f(top+64*s)} Q {f(cx)},{f(top+76*s)} {f(cx+11*s)},{f(top+64*s)}", "none", "#5A3A2E", 3.2))
        for sx in (-1, 1):
            o.append(ellipse(f(cx + sx * 23 * s), f(top + 62 * s), f(6 * s), f(3.4 * s), "#D98C74", None, 0, opacity=0.45))
        o.append(path(f"M {f(cx-2*s)},{f(top+50*s)} Q {f(cx+2*s)},{f(top+56*s)} {f(cx-2*s)},{f(top+58*s)}", "none", "#8F5C48", 2, opacity=0.8))
    return "".join(o)


def photo_content(uid="ph", w=600, h=470):
    """The family photo (local 600x470): five kids, the middle girl's face scratched out except one eye."""
    d = [grad_lin(uid + "-paper", [(0, "#E4D2AE"), (0.55, "#D2BC94"), (1, "#B79E76")]),
         grad_rad(uid + "-vig", [(0.55, "#3A2B1A", 0.0), (1, "#2A1E10", 0.55)]),
         grad_lin(uid + "-ft", [(0, "#F4E7C9"), (1, "#E3D0A9")])]
    o = [defs(*d), rect(0, 0, w, h, "url(#%s-ft)" % uid, stroke=None, sw=None),
         rect(0, 330, w, 140, "#C9B48C", stroke=None, sw=None, opacity=0.55),
         ellipse(300, 430, 280, 40, "#3A2B1A", None, 0, opacity=0.18)]
    base = 470
    for i, (x, skin, hair, shirt, style, hs) in enumerate(KID_SPEC):
        o.append(_kid(x, base, 1.1 * hs, skin, hair, shirt, style, uid + "-k%d" % i))
    # scratches over the middle girl's face (keep her one visible eye clear)
    jx, jtop = 300, base - 300 * 1.1 * 1.02
    rnd = [(-26, -4, 22, 78, 9), (4, -10, -14, 82, 8), (18, -12, -24, 74, 7), (26, 4, -2, 66, 8),
           (-14, 18, 16, 44, 7), (-22, 30, 10, 28, 6), (2, 20, 20, 74, 6), (-8, 44, 22, 60, 7)]
    for dx, dy, ex, ey, sw_ in rnd:
        x1, y1 = jx + dx, jtop + 46 + dy
        x2, y2 = jx + ex, jtop + 46 + ey
        # keep the visible eye (jx+13, jtop+46) clear: skip strokes crossing its box
        if min(x1, x2) < jx + 13 < max(x1, x2) and abs((y1 + y2) / 2 - (jtop + 46)) < 10:
            continue
        o.append(line(x1 + 2, y1 + 3, x2 + 2, y2 + 3, "#4A3826", sw_ * 0.9, opacity=0.55))
        o.append(line(x1, y1, x2, y2, "#F6EEDC", sw_, opacity=0.96))
        o.append(line(x1 - 1, y1 - 1.5, x2 - 1, y2 - 1.5, "#FFFFFF", max(1.5, sw_ * 0.3), opacity=0.7))
    o.append(rect(0, 0, w, h, "url(#%s-vig)" % uid, stroke=None, sw=None))
    o.append(rect(14, 14, w - 28, h - 28, "none", rx=3, stroke="#6B563C", sw=3, opacity=0.35))
    # photo grain / vertical paper streaks
    for i in range(7):
        o.append(rect(40 + i * 88, 0, 3, h, "#FFFFFF", stroke=None, sw=None, opacity=0.035))
    return "".join(o)
