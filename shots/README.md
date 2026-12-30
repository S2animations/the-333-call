# Shots — Episode 1 (v2 rebuild)

45 stills + 2 RGBA tokens (1080x1920) rendered from layered SVG. `shotlist.md` is the shot list: 51 segments, 50 shot changes, 60.00 s.

This v2 rebuild replaces the first flat-cartoon pass after feedback: one consistent character model, cleaner cinematic light, scenes tied to the script, and smoother motion.

## Files
- `shotlist.md` — shot list: times, camera move, FX, beat, transition.
- `shotlist.json` — machine shot list for the Step 6 renderer (written by `make_shots_v2.py`; local only).
- `v2/` — generated stills and tokens (local only; rebuild with `make_shots_v2.py`).
- `make_shots_v2.py` — builds all stills and `shotlist.json`.

## Build
- `art/v2/vlib.py` — style helpers: gradients, halos, damask wall, top tag, pills, shadows.
- `art/v2/chars.py` — characters: one sitter model (front, phone-call, back, eye close-up, choice panel), June, family-photo kids, the rule cards.
- `art/v2/scenes_v2.py` — every scene: kitchen/fridge, hall and wall phone, clock, sitter shots, photo wall, fifth girl close-ups, caller-ID screen, handset, attic stairs, mirror, June, fridge card lift, choice card.
- `shots/make_shots_v2.py` writes `v2/svg/*.svg`, rasterises `v2/*.png` with `rsvg-convert`, checks the timeline covers frames 0–1800 with no gap, and writes `shotlist.json`.

## Timeline rules
- 1080x1920, 30 fps, 60.00 s. 51 segments, 50 shot changes; soft cross-dissolves on most scene changes, hard cuts on key beats.
- Eased cameras (zoom and focus point). In-shot FX: ring shake + ring waves, whisper arcs, ticking second hand, eye glints, dust, light pulse, animated card lift (47.05–48.32 s).
- Top tag HOUSE RULES / 1 RULE, pops to 2 RULES at 48.47 s (frame 1454, as "Underneath" starts); gold 3:33 AM badge on line 3.
- Tags pop 0.15 s apart (FAMILY 4, PHOTO 5). Choice card beats, eye darts and one blink run from 55.57 s, then hold. Blink beats (0.1 s) on the sitter at 13.30 s, 32.57 s and 57.73 s.
- Bottom 18% and right 12% of every frame stay clear; caption zone at about 64% of frame height.

The larger v2 art sources live in the local working copy (payload limits); the repo keeps this list and the docs.
