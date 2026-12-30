# Shots — Episode 1

59 stills (55 shots + 4 blink variants, 1080x1920) rendered from layered SVG. `shotlist.md` is the shot list: 40 cuts, 64 segments, 60.00 s.

## Files
- `shotlist.md` — shot list: cuts, word-synced times, camera, tag and highlight notes.
- `shotlist.json` — machine shot list for the Step 6 renderer (written by `make_shots.py`).
- `svg/`, `png/` — generated stills (local only; rebuild with `make_shots.py`).

## Build
- `art/scenes.py`, `art/scenes_hall.py`, `art/scenes_hall2.py` and `art/scenes_june.py` build the inner SVG of each still from the shared shapes in `art/lib.py`, `art/sitter.py` and `art/hall.py`.
- `shots/make_shots.py` writes `svg/<name>.svg`, rasterises `png/<name>.png` with `rsvg-convert` (Anton for tags, Bradley Hand for the rule cards), checks the timeline is continuous 0 → 60.00 s, and writes `shotlist.json` (40 cuts, 64 segments, cut-level `push`).

## Timeline rules
- 1080x1920, 30 fps, 60.00 s. 40 hard cuts; each cut lands on a word from `audio/word_timings.json`.
- Push-ins 100% → 106% over the whole cut, holds elsewhere. Top tag HOUSE RULES / 1 RULE, pops to 2 RULES at 48.45 s; gold 3:33 AM badge on line 3.
- Tags pop 0.15 s apart (FAMILY 4, PHOTO 5). Choice card beats, eye darts and one blink run 55.80 → 57.90 s, then hold. Blink beats (0.1 s) sit in cuts s04_1, s08_3 and s09_2.
- Bottom 18% and right 12% of every frame stay clear for the app interface; the caption zone is at about 64% of frame height.

The scene modules, `make_shots.py` and the Step 6 renderer are committed to the repo.
