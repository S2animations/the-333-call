"""Step 5: Build every shot image (SVG -> 1080x1920 PNG) and shots/shotlist.json.

Run: source .venv/bin/activate && python shots/make_shots.py
Every cut starts on a word from audio/timings.json. 64 segments in 40 cuts over 60.00 s.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "art"))

from lib import write_svg, render_svg, W, H  # noqa: E402
import scenes as S  # noqa: E402
import scenes_hall as SH  # noqa: E402

SVG_DIR = os.path.join(ROOT, "shots", "svg")
PNG_DIR = os.path.join(ROOT, "shots", "png")

# name -> builder returning the inner SVG for a 1080x1920 frame
IMAGES = {
    "s01_1": S.kitchen_wide,
    "s01_2": S.kitchen_fridge,
    "s01_3": S.card1_close,
    "s02_1": SH.hall_behind_sitter,
    "s02_2": lambda: SH.hall_phone_shot("s02_2", 2.4, 590, 760),
    "s02_3": lambda: SH.hall_phone_shot("s02_3", 3.2, 520, 620),
    "s03_1": SH.clock_cu,
    "s03_2": lambda: SH.bell_cu("s03_2", -24, -6, 0),
    "s03_3": lambda: SH.bell_cu("s03_3", 24, 6, 1),
    "s04_1": SH.profile_wide,
    "s04_1_blink": lambda: SH.profile_wide("closed"),
    "s04_2": SH.handset_glow_cu,
    "s04_3": lambda: SH.hall_wall_teal("s04_3", False),
    "s04_4": lambda: SH.hall_wall_teal("s04_4", True),
    "s05_1": SH.dark_room,
    "s05_2": SH.floor_glow,
    "s06_1": SH.photo_wall,
    "s06_2": lambda: SH.photo_frame("s06_2", 0.0, 0.0, False),
    "s06_3_t1p": lambda: SH.photo_frame("s06_3a", 1.14, 0.0, False),
    "s06_3_t1": lambda: SH.photo_frame("s06_3b", 1.0, 0.0, False),
    "s06_3_t2p": lambda: SH.photo_frame("s06_3c", 1.0, 1.14, False),
    "s06_3": lambda: SH.photo_frame("s06_3", 1.0, 1.0, False),
    "s06_4": lambda: SH.photo_frame("s06_4", 1.0, 1.0, True),
    "s07_1": SH.fifth_ecu,
    "s07_2": SH.scratches_macro,
    "s07_3": SH.eye_glint_cu,
    "s08_1": SH.phone_on,
    "s08_2": SH.lcd_cu,
    "s08_3": lambda: SH.sitter_eyes_cu("s08_3", "wide"),
    "s08_3_blink": lambda: SH.sitter_eyes_cu("s08_3b", "closed"),
    "s08_3b": lambda: SH.sitter_eyes_cu("s08_3b", "closed"),
    "s09_1": lambda: SH.shoulder_shot("s09_1", -10.0, False),
    "s09_2": lambda: SH.shoulder_shot("s09_2", 9.0, True),
    "s09_2_blink": lambda: SH.shoulder_shot("s09_2b", 9.0, True, "closed"),
    "s09_3": SH.handset_cu,
    "s10_1": lambda: SH.back_hall("s10_1", False),
    "s10_2": lambda: SH.back_hall("s10_2", True),
    "s10_3": SH.mirror_empty,
    "s11_1": SH.attic_june_far,
    "s11_2": SH.attic_june_mid,
    "s11_3": SH.june_eye_cu,
    "s12_1": S.fridge_lift,
    "s12_2p": lambda: S.fridge_second("s12_2p", 1.16),
    "s12_2": S.fridge_second,
    "s12_3": S.handwriting_cu,
    "s13_1": lambda: S.card2_close("s13_1", False),
    "s13_2": lambda: S.card2_close("s13_2", True),
    "s14_bg": lambda: S.choice_frame("bg"),
    "s14_a_pop": lambda: S.choice_frame("a", a_s=1.10),
    "s14_a": lambda: S.choice_frame("a"),
    "s14_vs_pop": lambda: S.choice_frame("vs", vs_s=1.18),
    "s14_vs": lambda: S.choice_frame("vs"),
    "s14_b_pop": lambda: S.choice_frame("b", b_s=1.10),
    "s14_b": lambda: S.choice_frame("b"),
    "s14_ban_pop": lambda: S.choice_frame("final", "open", ban_s=1.10),
    "s14_final": lambda: S.choice_frame("final", "open"),
    "s14_eyes_l": lambda: S.choice_frame("final", "looking-left"),
    "s14_eyes_r": lambda: S.choice_frame("final", "looking-right"),
    "s14_blink": lambda: S.choice_frame("final", "closed"),
}

# flat timeline: (img, start, end, push, cut_id, line, note)
SEGMENTS = [
    # ---- Line 1 (0.20-4.38)
    ("s01_1", 0.000, 1.480, "in", "s01_1", 1, "Kitchen wide: dark kitchen, fridge, cream rule card under a red magnet, thin strip of hall light."),
    ("s01_2", 1.480, 2.700, "in", "s01_2", 1, "Fridge closer: rule card under the red magnet, magnets, hall light strip."),
    ("s01_3", 2.700, 4.830, "in", "s01_3", 1, "Close-up of the rule card words: NEVER ANSWER THE LANDLINE."),
    # ---- Line 2 (4.83-8.68)
    ("s02_1", 4.830, 6.500, "in", "s02_1", 2, "Hall from behind the sitter; wall phone has a cut cord and a LINE CUT tag."),
    ("s02_2", 6.500, 7.330, "in", "s02_2", 2, "The wall phone: dim caller ID, coiled cord dangling, LINE CUT tag."),
    ("s02_3", 7.330, 9.120, "in", "s02_3", 2, "Phone closer: cut cord and LINE CUT tag."),
    # ---- Line 3 (9.12-11.80)
    ("s03_1", 9.120, 10.470, "in", "s03_1", 3, "Close-up of the wall clock at 3:33, gold 3:33 AM badge under the tag."),
    ("s03_2", 10.470, 10.840, "in", "s03_2", 3, "Phone bell shakes (cut 1)."),
    ("s03_3", 10.840, 12.250, "in", "s03_3", 3, "Phone bell shakes (cut 2), RING lamp lit."),
    # ---- Line 4 (12.25-16.82)
    ("s04_1", 12.250, 13.300, "in", "s04_1", 4, "Sitter's face in profile, eyes wide, handset to the ear."),
    ("s04_1_blink", 13.300, 13.400, "in", "s04_1", 4, "Sitter blinks (0.1 s)."),
    ("s04_1", 13.400, 13.810, "in", "s04_1", 4, "Eyes open again, handset to the ear."),
    ("s04_2", 13.810, 14.790, "in", "s04_2", 4, "Handset glow close-up."),
    ("s04_3", 14.790, 15.780, "in", "s04_3", 4, "Teal hall wall."),
    ("s04_4", 15.780, 17.270, "in", "s04_4", 4, "Teal wall closer: pale whisper halo and arcs."),
    # ---- Line 5 (17.27-19.62)
    ("s05_1", 17.270, 18.500, "in", "s05_1", 5, "Dark room, sitter's silhouette, pale glow from the handset."),
    ("s05_2", 18.500, 20.070, "in", "s05_2", 5, "Glow on the floor: pale pool of light, handset shadow."),
    # ---- Line 6 (20.07-24.52)
    ("s06_1", 20.070, 20.980, "in", "s06_1", 6, "Hall photo in its wooden frame on the teal wall."),
    ("s06_2", 20.980, 21.710, "in", "s06_2", 6, "Hall photo, framed, slow push-in."),
    ("s06_3_t1p", 21.710, 21.777, "none", "s06_3", 6, "Tag FAMILY 4 pops (overshoot)."),
    ("s06_3_t1", 21.777, 21.860, "in", "s06_3", 6, "Tag FAMILY 4 settled."),
    ("s06_3_t2p", 21.860, 21.927, "none", "s06_3", 6, "Tag PHOTO 5 pops 0.15 s later (overshoot)."),
    ("s06_3", 21.927, 23.020, "in", "s06_3", 6, "Both tags: FAMILY 4, PHOTO 5. Five kids in the photo."),
    ("s06_4", 23.020, 24.980, "in", "s06_4", 6, "Tighter on the photo: four smiling kids and the fifth, scratched out."),
    # ---- Line 7 (24.98-28.88)
    ("s07_1", 24.980, 26.820, "in", "s07_1", 7, "Extreme close-up of the fifth girl's face: scratched out, one eye with a glint."),
    ("s07_2", 26.820, 28.150, "in", "s07_2", 7, "Cut to the scratches: macro of gouges on photo paper."),
    ("s07_3", 28.150, 29.320, "in", "s07_3", 7, "The one eye showing a glint through the scratches."),
    # ---- Line 8 (29.32-33.35)
    ("s08_1", 29.320, 30.980, "in", "s08_1", 8, "Wall phone, caller-ID screen glowing cream: 07700 900 123."),
    ("s08_2", 30.980, 31.850, "in", "s08_2", 8, "Caller-ID screen close-up: 07700 900 123."),
    ("s08_3", 31.850, 32.567, "in", "s08_3", 8, "Sitter's eyes, wide, phone light on the face."),
    ("s08_3b", 32.567, 32.667, "in", "s08_3", 8, "Blink."),
    ("s08_3", 32.667, 33.800, "in", "s08_3", 8, "Sitter's eyes open again."),
    # ---- Line 9 (33.80-37.62)
    ("s09_1", 33.800, 35.100, "in", "s09_1", 9, "Tight on the sitter's shoulder: handset, cord swinging, blue-white halo."),
    ("s09_2", 35.100, 35.620, "in", "s09_2", 9, "Shoulder closer: cord swung the other way."),
    ("s09_2_blink", 35.620, 35.720, "in", "s09_2", 9, "Sitter blinks (0.1 s), cord still swung."),
    ("s09_2", 35.720, 36.120, "in", "s09_2", 9, "Eyes open, cord swung."),
    ("s09_3", 36.120, 38.080, "in", "s09_3", 9, "The handset close-up: whisper arcs, glow, cord."),
    # ---- Line 10 (38.08-42.20)
    ("s10_1", 38.080, 39.670, "in", "s10_1", 10, "Back of the hall: attic stairs in shadow, attic door ajar."),
    ("s10_2", 39.670, 40.750, "in", "s10_2", 10, "Attic stairs closer: door ajar, dark gap, creak."),
    ("s10_3", 40.750, 42.650, "in", "s10_3", 10, "Hall mirror: it shows the attic stairs empty."),
    # ---- Line 11 (42.65-46.35)
    ("s11_1", 42.650, 43.950, "in", "s11_1", 11, "Top of the attic stairs under a bare bulb: June's pale face, white nightdress."),
    ("s11_2", 43.950, 44.750, "in", "s11_2", 11, "June closer: dark hair over one eye."),
    ("s11_3", 44.750, 46.800, "in", "s11_3", 11, "June's eye close-up through her hair."),
    # ---- Line 12 (46.80-51.30)
    ("s12_1", 46.800, 48.450, "in", "s12_1", 12, "Fridge close-up: the rule card lifts; a second card sits underneath. Tag: 1 RULE."),
    ("s12_2p", 48.450, 48.517, "none", "s12_2", 12, "Top tag pops to 2 RULES (overshoot)."),
    ("s12_2", 48.517, 50.000, "in", "s12_2", 12, "Second card revealed under the red magnet: RULE #2, ANSWER IT. LET HER OUT."),
    ("s12_3", 50.000, 51.750, "in", "s12_3", 12, "Closer on the second card's handwriting. Tag: 2 RULES."),
    # ---- Line 13 (51.75-54.58)
    ("s13_1", 51.750, 53.580, "in", "s13_1", 13, "Close-up of the second card: red RULE #2 pill, ANSWER IT. LET HER OUT."),
    ("s13_2", 53.580, 55.580, "in", "s13_2", 13, "Tighter on the card text; holds through the 1 s of silence."),
    # ---- Line 14 (55.58-60.00) choice card
    ("s14_bg", 55.580, 55.800, "none", "s14", 14, "1 s silence ends. Background darkens."),
    ("s14_a_pop", 55.800, 55.867, "none", "s14", 14, "Card A (orange) pops: RUN FOR THE DOOR."),
    ("s14_a", 55.867, 56.100, "in", "s14", 14, "Card A settled."),
    ("s14_vs_pop", 56.100, 56.167, "none", "s14", 14, "VS circle pops."),
    ("s14_vs", 56.167, 56.330, "in", "s14", 14, "VS circle settled."),
    ("s14_b_pop", 56.330, 56.397, "none", "s14", 14, "Card B (blue) pops: LET HER OUT."),
    ("s14_b", 56.397, 56.700, "in", "s14", 14, "Card B settled."),
    ("s14_ban_pop", 56.700, 56.767, "none", "s14", 14, "YOUR CALL: COMMENT A OR B banner pops."),
    ("s14_final", 56.767, 56.980, "in", "s14", 14, "Choice card complete, sitter's eyes open."),
    ("s14_eyes_l", 56.980, 57.100, "none", "s14", 14, "Sitter's eyes dart left."),
    ("s14_eyes_r", 57.100, 57.240, "none", "s14", 14, "Sitter's eyes dart right."),
    ("s14_eyes_l", 57.240, 57.380, "none", "s14", 14, "Sitter's eyes dart left again."),
    ("s14_final", 57.380, 57.720, "none", "s14", 14, "Eyes open, centre."),
    ("s14_blink", 57.720, 57.900, "none", "s14", 14, "Sitter blinks once."),
    ("s14_final", 57.900, 60.000, "none", "s14", 14, "Hold on the choice card and the comment prompt."),
]


def build_cuts():
    cuts, order = {}, []
    for img, start, end, push, cut_id, line, note in SEGMENTS:
        if cut_id not in cuts:
            cuts[cut_id] = {"id": cut_id, "line": line, "start": start, "end": end,
                            "img": f"shots/png/{img}.png", "push": push, "desc": note, "beats": []}
            order.append(cut_id)
        c = cuts[cut_id]
        c["end"] = end
        if img != c["img"].split("/")[-1].replace(".png", "") or len(c["beats"]) or start != c["start"]:
            if not (c["img"] == f"shots/png/{img}.png" and start == c["start"]):
                c["beats"].append({"start": start, "end": end, "img": f"shots/png/{img}.png",
                                   "push": push, "note": note})
    for k in order:
        c = cuts[k]
        pushes = [b["push"] for b in c["beats"]] + [c["push"]]
        c["push"] = "none" if k == "s14" else ("in" if "in" in pushes else "none")
        c["dur"] = round(c["end"] - c["start"], 4)
    return [cuts[k] for k in order]


def main():
    os.makedirs(SVG_DIR, exist_ok=True)
    os.makedirs(PNG_DIR, exist_ok=True)
    names = list(IMAGES)
    for name in names:
        content = IMAGES[name]()
        svg = os.path.join(SVG_DIR, name + ".svg")
        png = os.path.join(PNG_DIR, name + ".png")
        write_svg(svg, content, W, H)
        render_svg(svg, png)
        print("rendered", name, flush=True)

    # validate timeline continuity
    t = 0.0
    for img, start, end, push, cut_id, line, note in SEGMENTS:
        assert abs(start - t) < 1e-6, f"gap/overlap before {img}: {start} != {t}"
        assert end > start, f"empty segment {img}"
        assert img in IMAGES, f"missing image {img}"
        t = end
    assert abs(t - 60.0) < 1e-6, f"timeline ends at {t}, want 60.0"

    cuts = build_cuts()
    data = {
        "episode": "THE 3:33 CALL - Episode 1: One Rule",
        "w": W, "h": H, "fps": 30, "duration": 60.0,
        "note": "Cuts start on words in audio/timings.json. push=in means a slow 100%->106% push-in; none = hold.",
        "cuts": cuts,
        "segments": [
            {"img": f"shots/png/{img}.png", "start": start, "end": end, "push": push,
             "cut": cut_id, "line": line, "note": note}
            for img, start, end, push, cut_id, line, note in SEGMENTS
        ],
    }
    with open(os.path.join(ROOT, "shots", "shotlist.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1)
    print(f"wrote shots/shotlist.json: {len(cuts)} cuts, {len(SEGMENTS)} segments, duration {t:.2f}s")

    # optional contact sheets for review
    try:
        from PIL import Image
    except Exception:
        print("PIL not available; skipping contact sheets")
        return
    work = os.path.join(ROOT, "shots", "_work")
    os.makedirs(work, exist_ok=True)
    cols, rows, tw, th = 4, 3, 270, 480
    for si in range(0, len(names), cols * rows):
        chunk = names[si:si + cols * rows]
        sheet = Image.new("RGB", (cols * tw, rows * th), "#000000")
        for i, nm in enumerate(chunk):
            im = Image.open(os.path.join(PNG_DIR, nm + ".png")).convert("RGB").resize((tw, th))
            sheet.paste(im, ((i % cols) * tw, (i // cols) * th))
        out = os.path.join(work, f"sheet_{si // (cols * rows) + 1}.png")
        sheet.save(out)
        print("sheet", out, chunk[0], "..", chunk[-1])


if __name__ == "__main__":
    main()
