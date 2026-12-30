"""Build every v2 shot still (1080x1920) and shots/shotlist.json.

Run: .venv/bin/python shots/make_shots_v2.py
Outputs: shots/v2/*.png, shots/v2/card1_token.png, shots/v2/magnet_token.png,
         shots/shotlist.json, shots/_work/v2_sheet_*.png
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "art", "v2"))

from vlib import write_svg, render_svg, W, H  # noqa: E402
import scenes_v2 as V  # noqa: E402

OUT = os.path.join(ROOT, "shots", "v2")
SVG = os.path.join(OUT, "svg")

IMAGES = {
    "k_wide": V.k_wide,
    "k_fridge": V.k_fridge,
    "card1_cu": V.card1_cu,
    "hall_back": V.hall_back,
    "hall_phone": V.hall_phone,
    "clock": V.clock_scene,
    "phone_ring": V.phone_ring,
    "sitter_call": V.sitter_call,
    "sitter_call_closed": V.sitter_call_closed,
    "sitter_call_l": V.sitter_call_l,
    "dark_bust": V.dark_bust,
    "eye_ecu": V.eye_ecu,
    "photo_wall": V.photo_wall,
    "photo_close_t1p": lambda: V.photo_close(1.14, 0.0),
    "photo_close_t1": lambda: V.photo_close(1.0, 0.0),
    "photo_close_t2p": lambda: V.photo_close(1.0, 1.14),
    "photo_close_t2": lambda: V.photo_close(1.0, 1.0),
    "fifth_face": V.fifth_face,
    "fifth_eye": V.fifth_eye,
    "phone_lcd": V.phone_lcd,
    "sitter_eyes": V.sitter_eyes,
    "sitter_eyes_closed": V.sitter_eyes_closed,
    "handset_cu": V.handset_cu,
    "hall_stairs": V.hall_stairs,
    "stairs_close": V.stairs_close,
    "mirror": V.mirror,
    "june_far": V.june_far,
    "june_mid": V.june_mid,
    "june_eye": V.june_eye,
    "card_lift_base": V.card_lift_base,
    "card2_reveal_p": V.card2_reveal_p,
    "card2_reveal": V.card2_reveal,
    "card2_cu": V.card2_cu,
    "s14_bg": lambda: V.choice_frame("bg"),
    "s14_a_pop": lambda: V.choice_frame("a", a_s=1.10),
    "s14_a": lambda: V.choice_frame("a"),
    "s14_vs_pop": lambda: V.choice_frame("vs", vs_s=1.16),
    "s14_vs": lambda: V.choice_frame("vs"),
    "s14_b_pop": lambda: V.choice_frame("b", b_s=1.10),
    "s14_b": lambda: V.choice_frame("b"),
    "s14_ban_pop": lambda: V.choice_frame("final", ban_s=1.12),
    "s14_final": lambda: V.choice_frame("final", "open"),
    "s14_eyes_l": lambda: V.choice_frame("final", "left"),
    "s14_eyes_r": lambda: V.choice_frame("final", "right"),
    "s14_blink": lambda: V.choice_frame("final", "closed"),
}


def D(seed=3, n=22):
    return {"t": "dust", "n": n, "seed": seed}


# (img, f0, f1, cam=(z0,z1,cx0,cx1,cy0,cy1), xf_frames, fx, note)
SEGMENTS = [
    ("k_wide", 0, 51, (1.02, 1.09, .50, .535, .45, .44), 0, [D(1)], "Kitchen wide: dark kitchen, warm hall light, fridge with rule card."),
    ("k_fridge", 51, 81, (1.05, 1.12, .50, .56, .44, .44), 5, [D(2)], "Fridge closer: rule card under the red magnet."),
    ("card1_cu", 81, 145, (1.00, 1.08, .50, .50, .46, .44), 0, [D(3, 14)], "Close-up: NEVER ANSWER THE LANDLINE."),
    ("hall_back", 145, 195, (1.02, 1.10, .50, .56, .48, .45), 8, [D(4)], "Hall from behind the sitter: old wall phone, cut cord."),
    ("hall_phone", 195, 274, (1.00, 1.10, .50, .505, .47, .44), 6, [D(5)], "Old wall phone: cut coiled cord, dim screen."),
    ("clock", 274, 314, (1.04, 1.11, .50, .50, .50, .48), 8, [{"t": "clock", "cx": 540, "cy": 936, "r": 152}, D(6, 14)], "Wall clock at 3:33, badge 3:33 AM."),
    ("phone_ring", 314, 368, (1.02, 1.07, .50, .50, .46, .46), 3, [{"t": "ring", "cx": 540, "cy": 880, "s": 2.45, "amp": 1.0}, D(7, 14)], "Phone rings: bells shake, RING lamp, ring waves."),
    ("sitter_call", 368, 410, (1.00, 1.07, .50, .53, .46, .43), 6, [D(8, 14)], "Sitter, handset at ear, wide eyes; blinks once."),
    ("phone_ring", 410, 440, (1.06, 1.13, .50, .50, .47, .46), 0, [{"t": "ring", "cx": 540, "cy": 880, "s": 2.45, "amp": 1.35}, D(9, 12)], "It rings again: harder shake."),
    ("sitter_call", 440, 518, (1.16, 1.30, .535, .56, .40, .385), 4, [{"t": "whisper", "x": 792, "y": 772, "rot": -18}, D(10, 20)], "Sitter closer: soft voice whispers from the handset."),
    ("dark_bust", 518, 555, (1.02, 1.08, .50, .53, .46, .44), 8, [{"t": "whisper", "x": 856, "y": 892, "rot": -24, "op": 0.55}, D(11, 16)], "Dark room: only her face and the handset glow."),
    ("eye_ecu", 555, 602, (1.00, 1.10, .50, .505, .51, .50), 4, [{"t": "glint", "x": 506, "y": 985, "t0": 0.5, "t1": 2.0}, D(12, 12)], "Extreme close-up: her wide eye, pale phone light."),
    ("photo_wall", 602, 651, (1.02, 1.12, .50, .50, .50, .475), 8, [D(13)], "Hall wall: the framed family photo under a picture light."),
    ("photo_close_t1p", 651, 653, (1.03, 1.04, .50, .50, .47, .47), 0, [], "Photo closer: FAMILY 4 tag pops."),
    ("photo_close_t1", 653, 656, (1.03, 1.04, .50, .50, .47, .47), 0, [], "FAMILY 4 tag settles."),
    ("photo_close_t2p", 656, 658, (1.03, 1.04, .50, .50, .47, .47), 0, [], "PHOTO 5 tag pops."),
    ("photo_close_t2", 658, 749, (1.03, 1.10, .50, .50, .47, .445), 0, [D(14, 14)], "Five kids in the photo; the family has four."),
    ("fifth_face", 749, 794, (1.00, 1.10, .54, .56, .47, .455), 0, [D(15, 12)], "The fifth girl's face, scratched out except one eye."),
    ("fifth_eye", 794, 880, (1.00, 1.11, .50, .51, .495, .48), 4, [{"t": "glint", "x": 514, "y": 908, "t0": 0.85, "t1": 2.6}, D(16, 12)], "The one eye with a glint."),
    ("phone_lcd", 880, 932, (1.00, 1.09, .50, .50, .46, .45), 8, [{"t": "pulse", "amp": 0.035, "hz": 1.4}, D(17, 14)], "Caller ID glows: 07700 900 123."),
    ("sitter_eyes", 932, 1014, (1.00, 1.08, .50, .515, .47, .44), 5, [D(18, 14)], "Sitter's wide eyes lit by the phone; blinks."),
    ("sitter_call", 1014, 1032, (1.00, 1.04, .50, .505, .46, .455), 8, [D(19, 12)], "Sitter listening, handset at ear."),
    ("sitter_call_l", 1032, 1053, (1.03, 1.08, .505, .52, .455, .44), 0, [D(20, 12)], "Her eyes slide sideways: Don't turn around."),
    ("handset_cu", 1053, 1084, (1.00, 1.08, .50, .54, .46, .43), 0, [{"t": "whisper", "x": 650, "y": 780, "rot": -16}, D(21, 18)], "Handset close-up: whisper waves."),
    ("hall_back", 1084, 1142, (1.42, 1.58, .47, .50, .50, .48), 6, [{"t": "pulse", "amp": 0.03, "hz": 0.45}, D(22, 16)], "Over her shoulder toward the hall: I can hear you breathing."),
    ("hall_stairs", 1142, 1182, (1.00, 1.10, .50, .52, .46, .44), 8, [D(23, 14)], "Attic stairs at the end of the hall, door ajar."),
    ("stairs_close", 1182, 1210, (1.00, 1.08, .52, .53, .44, .42), 0, [D(24, 12)], "Attic door closer: dark gap, pale light."),
    ("mirror", 1210, 1280, (1.00, 1.10, .50, .50, .47, .455), 6, [D(25, 14)], "Hall mirror: it shows the attic stairs empty."),
    ("june_far", 1280, 1318, (1.00, 1.09, .50, .515, .46, .44), 10, [D(26, 16)], "Attic: June stands under the bare bulb."),
    ("june_mid", 1318, 1342, (1.00, 1.08, .50, .50, .46, .44), 6, [D(27, 12)], "June closer: dark hair over one eye."),
    ("june_eye", 1342, 1404, (1.00, 1.10, .50, .52, .49, .47), 4, [{"t": "glint", "x": 508, "y": 909, "t0": 0.15, "t1": 1.4}, D(28, 12)], "June's eye through her hair."),
    ("card_lift_base", 1404, 1454, (1.02, 1.10, .50, .52, .47, .44), 8, [{"t": "cardlift", "t0": 47.05, "t1": 48.32, "p0": [606, 800, 1.52, 2.0], "p1": [360, 452, 1.36, -26.0]}, D(29, 12)], "You lift the rule card: a second card is underneath."),
    ("card2_reveal_p", 1454, 1456, (1.09, 1.095, .51, .512, .445, .443), 0, [D(30, 10)], "Underneath: tag pops to 2 RULES."),
    ("card2_reveal", 1456, 1500, (1.095, 1.15, .512, .52, .443, .43), 0, [D(31, 10)], "Second card on the fridge: RULE #2, ANSWER IT. LET HER OUT."),
    ("card2_reveal", 1500, 1552, (1.30, 1.42, .505, .51, .42, .40), 0, [], "Closer on the second rule, in your handwriting."),
    ("card2_cu", 1552, 1667, (1.00, 1.05, .50, .50, .47, .46), 8, [], "Close-up of RULE #2; holds through the silence."),
    ("s14_bg", 1667, 1674, (1, 1, .5, .5, .5, .5), 8, [], "Choice card: background."),
    ("s14_a_pop", 1674, 1676, (1, 1, .5, .5, .5, .5), 0, [], "Card A pops: RUN FOR THE DOOR."),
    ("s14_a", 1676, 1683, (1, 1, .5, .5, .5, .5), 0, [], "Card A settled."),
    ("s14_vs_pop", 1683, 1685, (1, 1, .5, .5, .5, .5), 0, [], "VS pops."),
    ("s14_vs", 1685, 1690, (1, 1, .5, .5, .5, .5), 0, [], "VS settled."),
    ("s14_b_pop", 1690, 1692, (1, 1, .5, .5, .5, .5), 0, [], "Card B pops: LET HER OUT."),
    ("s14_b", 1692, 1701, (1, 1, .5, .5, .5, .5), 0, [], "Card B settled."),
    ("s14_ban_pop", 1701, 1703, (1, 1, .5, .5, .5, .5), 0, [], "YOUR CALL banner pops."),
    ("s14_final", 1703, 1709, (1, 1, .5, .5, .5, .5), 0, [], "Choice card complete, eyes open."),
    ("s14_eyes_l", 1709, 1713, (1, 1, .5, .5, .5, .5), 0, [], "Eyes dart left."),
    ("s14_eyes_r", 1713, 1717, (1, 1, .5, .5, .5, .5), 0, [], "Eyes dart right."),
    ("s14_eyes_l", 1717, 1721, (1, 1, .5, .5, .5, .5), 0, [], "Eyes dart left again."),
    ("s14_final", 1721, 1732, (1, 1, .5, .5, .5, .5), 0, [], "Eyes centre."),
    ("s14_blink", 1732, 1737, (1, 1, .5, .5, .5, .5), 0, [], "Sitter blinks once."),
    ("s14_final", 1737, 1800, (1, 1, .5, .5, .5, .5), 0, [], "Hold on the choice card."),
]

BLINKS = [
    {"seg": "sitter_call", "fa": 399, "fb": 403, "img": "sitter_call_closed"},
    {"seg": "sitter_eyes", "fa": 977, "fb": 980, "img": "sitter_eyes_closed"},
]


def build_tokens():
    for name, svg_text in [("card1_token", V.card1_token()), ("magnet_token", V.magnet_token())]:
        svg = os.path.join(SVG, name + ".svg")
        png = os.path.join(OUT, name + ".png")
        with open(svg, "w", encoding="utf-8") as f:
            f.write(svg_text)
        render_svg(svg, png)
        print("token", name)


def main():
    os.makedirs(SVG, exist_ok=True)
    # timeline check
    prev = 0
    for img, f0, f1, *_ in SEGMENTS:
        assert f0 == prev and f1 > f0, (img, f0, f1, prev)
        assert img in IMAGES, img
        prev = f1
    assert prev == 1800, prev

    only = set(sys.argv[1:])
    for name in IMAGES:
        if only and name not in only:
            continue
        svg = os.path.join(SVG, name + ".svg")
        png = os.path.join(OUT, name + ".png")
        write_svg(svg, IMAGES[name](), W, H)
        render_svg(svg, png)
        print("rendered", name, flush=True)
    if not only:
        build_tokens()

    segs = []
    for img, f0, f1, cam, xf, fx, note in SEGMENTS:
        segs.append({"img": "shots/v2/%s.png" % img, "f0": f0, "f1": f1,
                     "start": round(f0 / 30.0, 4), "end": round(f1 / 30.0, 4),
                     "z": [cam[0], cam[1]], "cx": [cam[2], cam[3]], "cy": [cam[4], cam[5]],
                     "xf": xf, "fx": fx, "note": note})
    data = {"episode": "THE 3:33 CALL - Episode 1: One Rule (v2)", "w": W, "h": H, "fps": 30,
            "duration": 60.0, "note": "v2: eased camera moves, cross-dissolves, animated fx layers. Cuts follow the voice words.",
            "segments": segs, "blinks": BLINKS}
    with open(os.path.join(ROOT, "shots", "shotlist.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1)
    print("wrote shots/shotlist.json:", len(segs), "segments")

    if only:
        return
    from PIL import Image
    work = os.path.join(ROOT, "shots", "_work")
    os.makedirs(work, exist_ok=True)
    names = list(IMAGES)
    cols, rows, tw, th = 4, 3, 270, 480
    for si in range(0, len(names), cols * rows):
        chunk = names[si:si + cols * rows]
        sheet = Image.new("RGB", (cols * tw, rows * th), "#000000")
        for i, nm in enumerate(chunk):
            im = Image.open(os.path.join(OUT, nm + ".png")).convert("RGB").resize((tw, th), Image.LANCZOS)
            sheet.paste(im, ((i % cols) * tw, (i // cols) * th))
        out = os.path.join(work, "v2_sheet_%d.png" % (si // (cols * rows) + 1))
        sheet.save(out)
        print("sheet", out, chunk[0], "..", chunk[-1])


if __name__ == "__main__":
    main()
