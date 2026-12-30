# THE 3:33 CALL — Art

Flat 2D vector cartoon drawn as layered SVG, rasterised with `rsvg-convert` (librsvg) to 1080x1920 PNG.

## Generated files

The SVG and PNG outputs (`sitter_sheet.svg`, `sitter_sheet.png`, `hall.svg`, `hall.png`) are **not committed**. They are rebuilt from the scripts below. Half-size previews in `_preview/` are local only.

## Look
- Outline `#0C0E14`, 6 px at 1080 wide. Flat fills, one darker shadow shape per form.
- Gradients only for light glows: doorway, bare bulb, phone light.
- Night palette `#0F1119 #181A22 #1E2230 #2B2F39`; teal walls `#437374` / `#618E8D`; phone light `#CFE3F2`;
  warm doorway/lamps `#E9A54B` → `#F6D08A`; accents: cream `#F6EAD5`, yellow `#F3BA2A`, red `#B5332E`,
  alert red `#EE594C`, orange `#E27329` (choice A), blue `#4463C0` (choice B).
- Fonts: Anton (captions, labels), Inter (phone screens, small text).

## Files
- `lib.py` — SVG helpers, palette, `rsvg-convert` wrapper.
- `sitter.py` — the sitter: full face with swap-able named layers (`<uid>-eyes-open|closed|wide|looking-left|looking-right`,
  `<uid>-mouth-neutral|o|worried`, `<uid>-brows-neutral|raised|worried`), braid, cardigan, back view, profile view with handset,
  front full-body view (cardigan, dark jeans, boots, phone).
- `hall.py` — the hall set: wallpaper, kitchen doorway with fridge + rule card, attic stairs + ajar attic door, bare bulb,
  wall clock (3:33), small frame, Hall family photo (four kids + fifth girl scratched out except one eye), wall phone
  (caller-ID screen `off|dim|on`, coiled cut cord, optional `LINE CUT` tag), arch hall mirror, runner rug, plank floor.
- `make_sitter_sheet.py` → `sitter_sheet.svg` / `sitter_sheet.png` (6 expression tiles + back view + profile + full-body front view).
- `make_hall.py` → `hall.svg` / `hall.png`.

## Rebuild
```bash
source .venv/bin/activate
python art/make_sitter_sheet.py
python art/make_hall.py
```

## Sitter sheet
- 01 NEUTRAL — eyes open / mouth neutral / brows neutral
- 02 WIDE-EYED / O — eyes wide / mouth o / brows raised
- 03 WORRIED — eyes open / mouth worried / brows worried
- 04 LOOKING LEFT — eyes looking-left
- 05 LOOKING RIGHT — eyes looking-right
- 06 BLINK / CLOSED — eyes closed
- BACK VIEW — braid, cardigan, phone glow
- PROFILE — handset at ear, pale halo
- FULL BODY — front view: cardigan, dark jeans with turned-up cuffs, ankle boots, phone

## v2 rebuild (`art/v2/`)

After feedback on the first render (character model broke in some shots, scenes did not read, look too rustic, motion too stiff), Episode 1 was rebuilt with a new style:

- `v2/vlib.py` — style helpers: gradients, halos, subtle damask wall, top tag, pills, soft shadows.
- `v2/chars.py` — one consistent sitter model (front, phone-call, back, eye close-up, choice panel), June, family-photo kids, rule cards.
- `v2/scenes_v2.py` — all scenes; built by `shots/make_shots_v2.py`.

Look: cinematic flat illustration. No heavy comic outlines; shapes are defined by tonal contrast, soft gradients, volumetric light, thin line work, film grain added in the render. One face model is reused in every sitter shot. The old `sitter.py` / `hall.py` / `scenes*.py` files stay for reference (v1 look).

Rebuild Episode 1 v2:

```bash
source .venv/bin/activate
python shots/make_shots_v2.py
python render/render.py
```

## Cover photo (`art/v2/cover.py`)

`python art/v2/cover.py` builds the Episode 1 cover photo (1080 × 1920) from the v2 art: the sitter on the handset, teal hall wall, pale ring arcs from the earpiece, 3:33 AM badge, red episode pill, the title `THE 3:33 CALL` (Anton, "3:33" yellow) and the hook `NEVER ANSWER THE LANDLINE.` ("NEVER" alert red). Outputs in `cover/`:

- `ep1_cover.jpg` — 1080 × 1920 deliverable. A copy is on the share page as `cover.jpg` (also the video poster).
- `ep1_cover_3x4.jpg` — 1080 × 1440 centre crop for Reels/TikTok profile grids. The layout keeps badge, title, face and hook inside this 3:4 box.
- `ep1_cover.png` and `svg/ep1_cover.svg` — PNG source render and SVG.

All `cover/` outputs are local only and ignored by Git, like the episode render builds.
