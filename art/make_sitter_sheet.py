"""Build the sitter expression sheet (1080x1920 PNG) from layered SVG."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from sitter import sitter_face, sitter_back, sitter_profile, sitter_full

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

TW, TH = 512, 446
COLS = [20, 548]
ROWS = [150, 608, 1066]

TILES = [
    ("NEUTRAL", dict(eyes="open", mouth="neutral", brows="neutral")),
    ("WIDE-EYED / O", dict(eyes="wide", mouth="o", brows="raised")),
    ("WORRIED", dict(eyes="open", mouth="worried", brows="worried")),
    ("LOOKING LEFT", dict(eyes="left", mouth="neutral", brows="neutral")),
    ("LOOKING RIGHT", dict(eyes="right", mouth="neutral", brows="neutral")),
    ("BLINK / CLOSED", dict(eyes="closed", mouth="neutral", brows="neutral")),
]


def pill(x, y, label, size=21, pad=14, h=34, fill=RED, color=CREAM, font="Anton", weight=None, anchor="start"):
    # approximate width: Anton ~0.6em per char, Inter ~0.62em
    cw = 0.60 if font == "Anton" else 0.62
    w = int(len(label) * size * cw + pad * 2)
    if anchor == "middle":
        x = x - w / 2
    txt_x = x + w / 2
    out = rect(x, y, w, h, fill, rx=h / 2, stroke=None, sw=None)
    out += text(txt_x, y + h / 2 + size * 0.34, label, size=size, fill=color, font=font, weight=weight)
    return out, w


def tile_bg(x, y, w, h, uid):
    cid = f"{uid}-clip"
    clip = f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22"/></clipPath></defs>'
    bg = rect(x, y, w, h, NIGHT1, rx=22, stroke=OUTLINE, sw=6)
    bg += rect(x + 7, y + 7, w - 14, h - 14, "none", rx=17, stroke=NIGHT3, sw=3)
    return clip + bg, cid


def build():
    out = []
    defs = []
    defs.append(lg("sheet-bg", [(0, "#12141D"), (1, "#0C0E15")], x1=0, y1=0, x2=0, y2=1))
    defs.append(rg("tile-glow", [(0, TEAL, 0.35), (0.6, TEAL, 0.12), (1, TEAL, 0)]))
    out.append(f"<defs>{''.join(defs)}</defs>")
    out.append(rect(0, 0, W, H, "url(#sheet-bg)", stroke=None, sw=None))

    # faint diamond wallpaper nod
    out.append(g(
        "".join(f'<path d="M {x} 0 L {x+90} 90 M {x+90} 0 L {x} 90" stroke="{TEAL_L}" stroke-width="2" '
                f'fill="none" opacity="0.05"/>' for x in range(-180, W + 180, 90)),
        id="bg-diamonds", opacity=0.9))

    # ---- header
    p, _ = pill(W / 2, 18, "THE 3:33 CALL  ·  EPISODE 1  ·  SHEET 01", size=20, h=36, anchor="middle")
    out.append(g(p, id="sheet-pill"))
    out.append(text(W / 2, 108, "THE SITTER — EXPRESSION SHEET", size=58, fill=CREAM, font="Anton"))
    out.append(text(W / 2, 134, "flat 2D vector · 6px outline #0C0E14 · layer swaps: eyes / mouth / brows",
                    size=17, fill=TEAL_L, weight=600))

    # ---- six expression tiles
    for i, (name, kw) in enumerate(TILES):
        tx, ty = COLS[i % 2], ROWS[i // 2]
        uid = f"t{i+1}"
        bg, cid = tile_bg(tx, ty, TW, TH, uid)
        content = bg
        # soft teal glow behind the head
        content += f'<circle cx="{tx + 256}" cy="{ty + 216}" r="190" fill="url(#tile-glow)"/>'
        content += sitter_face(cx=tx + 256, cy=ty + 200, s=0.78, uid=uid, **kw)
        out.append(g(content, id=f"{uid}-tile", clip_path=f"url(#{cid})"))
        out.append(rect(tx, ty, TW, TH, "none", rx=22, stroke=OUTLINE, sw=6, id=f"{uid}-frame"))
        # labels outside the clip so they stay crisp on the border
        lp, _ = pill(tx + 16, ty + 12, f"{i+1:02d}  {name}", size=21, pad=14, h=34)
        out.append(g(lp, id=f"{uid}-label"))
        layers = "eyes:" + kw["eyes"] + "  ·  mouth:" + kw["mouth"] + "  ·  brows:" + kw["brows"]
        out.append(text(tx + 20, ty + 70, layers, size=15, fill=TEAL_L, weight=600, anchor="start"))

    # ---- bottom panels: back view, profile, small full-body front view
    py, ph = 1520, 370
    bw, bxs = 336, [20, 372, 724]
    panels = [
        ("BACK VIEW", "braid · phone glow", "pback"),
        ("PROFILE", "handset · pale halo", "pprof"),
        ("FULL BODY", "front · jeans · boots", "pfull"),
    ]
    for j, (name, sub, uid) in enumerate(panels):
        px = bxs[j]
        bg, cid = tile_bg(px, py, bw, ph, uid)
        if j == 0:
            fig = sitter_back(cx=px + 168, cy=py + 154, s=0.54, uid=uid)
            halo_y = 196
        elif j == 1:
            fig = sitter_profile(cx=px + 182, cy=py + 154, s=0.54, uid=uid)
            halo_y = 150
        else:
            fig = sitter_full(cx=px + 168, cy=py + 98, s=0.30, uid=uid)
            halo_y = 232
        halo = (f'<circle cx="{px + 168}" cy="{py + halo_y}" r="150" fill="url(#tile-glow)"/>')
        out.append(g(bg + halo + fig, id=f"{uid}-panel", clip_path=f"url(#{cid})"))
        out.append(rect(px, py, bw, ph, "none", rx=22, stroke=OUTLINE, sw=6, id=f"{uid}-frame"))
        lp, _ = pill(px + 14, py + 12, name, size=20, pad=12, h=32)
        out.append(g(lp, id=f"{uid}-label"))
        out.append(text(px + bw - 14, py + 34, sub, size=14, fill=TEAL_L, weight=600, anchor="end"))

    # ---- footer
    out.append(text(W / 2, 1908, "THE 3:33 CALL  ·  original characters and art  ·  palette #0F1119 #437374 #CFE3F2 #E9A54B",
                    size=15, fill="#6E7F8F", weight=600))
    return "".join(out)


def main():
    content = build()
    svg_path = os.path.join(HERE, "sitter_sheet.svg")
    png_path = os.path.join(HERE, "sitter_sheet.png")
    write_svg(svg_path, content)
    render_svg(svg_path, png_path)
    prev = os.path.join(HERE, "_preview")
    os.makedirs(prev, exist_ok=True)
    render_svg(svg_path, os.path.join(prev, "sitter_sheet_half.png"), width=540)
    print("wrote", png_path)


if __name__ == "__main__":
    main()
