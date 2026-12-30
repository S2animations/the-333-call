# THE 3:33 CALL — Series Story (Step 9)

3-part vertical horror motion comic for Reels and TikTok. 1080 × 1920, 30 fps, 58–63 s per episode.
Same voice (Kokoro `af_heart`, American English female, `lang_code="a"`, speed 1.1) and same art style in every episode.

This file keeps the characters, every clue shown so far, the vote results and the hidden truth.
**The hidden truth must not be revealed before Episode 3.**

## Characters

- **The sitter ("you")** — the narrator. House-sitting a family home for a week. Warm tan skin, dark centre-parted hair with one thick braid, rust-orange cardigan, brown eyes. She is never named on screen.
- **June** — the fifth child of the family. Pale girl, long straight black hair with a lock over one eye, white nightdress. Her face is scratched out of the hall photo, all except one eye. She says: "My name is June. I've been waiting in the attic."
- **The voice on the phone** — soft, knows your real name, the name nobody in this house knows. Whispers: "Don't turn around. I can hear you breathing." Its name is June.
- **The family (Hollis family)** — four children in the hall photo, though five kids are in it. They left the house years ago (Mrs. Pell, Episode 2 path A).
- **Mrs. Pell** — neighbour from across the road (Episode 2, path A only).
- **The old hall phone** — wall phone with an LCD caller ID and a cut coiled cord. It was cut off years ago, yet at 3:33 AM it rings, and the caller ID glows.
- **The fridge rule cards** — Card 1: "HOUSE RULES — NEVER ANSWER THE LANDLINE." Under it, Card 2 in your handwriting: "RULE #2 — ANSWER IT. LET HER OUT."

## Art and sound locks

- Look: cinematic flat vector illustration with soft gradients, volumetric light and thin line work (`art/v2/`). Top tag: HOUSE RULES / 1 RULE → 2 RULES; yellow 3:33 AM badge.
- Captions: Anton uppercase, white with black outline, yellow #F3BA2A / red #EE594C highlights. Choice card: A orange, B blue, "YOUR CALL: COMMENT A OR B ▼".
- Sound: voice + faint 50 Hz drone + four FFmpeg SFX (ring, handset click, stair creak, door creak). No music. Target −16 LUFS.

## Clues shown so far (Episode 1)

Every clue must read two ways, so viewers argue in the comments.

| Clue (as shown) | Reading 1 | Reading 2 |
| --- | --- | --- |
| "Never answer the landline." | A safety rule. | They're keeping June quiet. |
| "The hall phone was cut off." | A dead line. | It still works for June. |
| "Five kids. The family has four." | A printing error. | June was scratched out. |
| "Your own number on the caller ID." | A glitch. | The caller is copying you. |
| "The stairs are empty in the mirror." | Glare. | Something in the attic can't be seen. |
| "Rule two in your handwriting." | You forgot writing it. | June is copying you. |

Also shown in Episode 1:

- The house rules tag changes from 1 RULE to 2 RULES when the second card is lifted.
- At 3:33 AM the phone rings; a soft voice says your real name, the name nobody in this house knows.
- The caller ID glows (in the video: 07700 900 123); the voice whispers "Don't turn around. I can hear you breathing."
- The attic stairs creak behind you; in the hall mirror they are empty.
- June: "I've been waiting in the attic." Rule two: "Answer it. Let her out."
- Episode 1 choice card: **A — RUN FOR THE DOOR** (orange) vs **B — LET HER OUT** (blue).

## Hidden truth (do not reveal before Episode 3)

June went up to the attic 12 years ago and never came down. The hall line was cut the same year. She can only come back down when someone answers the phone and opens the attic. Whoever answers swaps places with her and becomes the one in the attic. June copies the handwriting of whoever is in the house last, so the rule in "your" handwriting is hers. It isn't proof you've been here before.

### Episode 2 (Path A script, `series/episode-02-script.md`)

| Clue (as shown) | Reading 1 | Reading 2 |
| --- | --- | --- |
| "House-sit for us. Never answer the landline." The job message came yesterday, signed "the Hollis family". | The family is still around and quietly hired you. | Someone used the family's name to bring you there — and knew the rule. |

## Vote results

- **Episode 1 vote (A: RUN FOR THE DOOR vs B: LET HER OUT):** **A — RUN FOR THE DOOR won.** Confirmed by the user on 2026-12-30 (no other vote count was received). Winning path: Episode 2 = Path A.
- **Episode 2 vote:** _pending (new A/B at the end of Episode 2: A, go back in and answer. B, drive to the end of the road)._

## Episode 2 paths

Rules for the winning path: open with "You picked A" or "You picked B". Pay off the cliffhanger within 10 seconds, add one new clue, and end on a worse problem with a new A/B. Show the script before animating.

### If A wins (run for the door) — **winner**

- You're on the drive. Mrs. Pell from across the road says the Hollis family left years ago.
- Your caller ID shows your number again.
- New clue (one, reads two ways): the job message came yesterday, signed "the Hollis family": "House-sit for us. Never answer the landline." (The family is still around / someone used their name and knew the rule.)
- New choice: **A, go back in and answer. B, drive to the end of the road.**
- Script: `series/episode-02-script.md` — "Left Years Ago", 14 lines, 148 words, about 60 s. Written and waiting for review before voice and animation.

### If B wins (let her out) — not used (A won)

- You open the attic. June walks past you and down the stairs.
- The attic bed is made up, and the pillow has your real name on it.
- New clue (one, reading two ways): _to write in the Episode 2 script._
- New choice: **A, shut the front door on her. B, follow her outside.**

## Episode 3 (finale)

- Reveal the hidden truth.
- The fridge holds a stack of old rule cards, each with a rule two in a different handwriting. Yours is the newest.
- Final twist: your phone rings, and the caller ID shows your own number.
- Final choice: **A, let it ring. B, answer.**

## Rules for every episode

- 58 to 63 seconds, 1080 × 1920, 30 fps, H.264 + AAC.
- The same voice and style as Episode 1.
- Open with "You picked A" or "You picked B".
- Pay off the previous cliffhanger within 10 seconds.
- Add one new clue, and make it read two ways.
- A new twist about every 10 seconds.
- End on a worse problem with a final twist and a new A/B.
- Show the script before animating.
- Keep the hidden truth for Episode 3.
