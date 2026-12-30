# THE 3:33 CALL — Episode 2: "Left Years Ago" (Path A)

Path: **A — RUN FOR THE DOOR** won the Episode 1 vote. Episode 2 opens with "You picked A" and follows the brief's Path A: you are on the drive, Mrs. Pell from across the road says the Hollis family left years ago, your caller ID shows your number again, and the episode ends on a new choice: **A, go back in and answer. B, drive to the end of the road.**

Format: vertical motion comic, 1080×1920, 30 fps, 58–63 s.
Voice: Kokoro, American English female (`lang_code="a"`), speed 1.1, same `af_heart` voice as Episode 1.
Spoken words: 148. At the Episode 1 pace (176 wpm; 150 words = 51.15 s of speech) that is about 50.5 s of speech, plus the same layout (0.2 s lead-in, 0.45 s between lines, 1.0 s total silence before line 14, tail about 2.9 s): **about 60.0 s**. Times below are estimates from the Episode 1 word rate.

## Script (exact words)

| # | Spoken line | Words | ≈ start–end (s) |
|---|---|---:|---|
| 1 | You picked A. You run for the door. | 8 | 0.2–2.9 |
| 2 | You're on the drive. A woman calls out from across the road. | 12 | 3.4–7.5 |
| 3 | "The Hollis family left years ago," says Mrs. Pell. | 9 | 7.9–11.0 |
| 4 | "I'm house-sitting," you tell her. She frowns. "Who hired you, love?" | 11 | 11.4–15.2 |
| 5 | You open the message that brought you here. It came yesterday. | 11 | 15.6–19.4 |
| 6 | "House-sit for us. Never answer the landline." Signed: the Hollis family. | 11 | 19.8–23.6 |
| 7 | Mrs. Pell steps back. "Then somebody is in that house." | 10 | 24.0–27.5 |
| 8 | You both look up. Every window is dark. Then the porch light comes on. | 14 | 27.9–32.7 |
| 9 | Your phone buzzes. Same sender. "Answer it." | 7 | 33.1–35.5 |
| 10 | You don't answer. Inside the house, the old landline starts to ring. | 12 | 36.0–40.1 |
| 11 | "Don't," Mrs. Pell says. She runs home and locks her door. | 11 | 40.5–44.3 |
| 12 | You're alone on the drive. Your phone rings. Caller ID: your number again. | 13 | 44.7–49.1 |
| 13 | Then a photo arrives. You, on the drive. Taken from inside the house. | 13 | 49.6–54.0 |
| 14 | Your call. Comment A or B! | 6 | 55.0–57.1 |

The choice card holds from the end of line 14 (about 57.1 s) to 60.0 s.

## Voice notes

- Same narrator as Episode 1: young woman, hushed urgency, second person. Same `af_heart` voice, speed 1.1, 24 kHz mono.
- Mrs. Pell's quoted lines (3, 4, 7, 11) use the same narrator voice, a little softer and slower, like the phone voice in Episode 1. No new voice model.
- Line 14 is slightly brighter, after 1.0 s of total silence (the drone is off).
- No lip-sync. Captions are timed to the saved word timings, same rules as Episode 1.

## Choice card

- Line 14 plays over the choice card: **A "GO BACK IN"** (orange) vs **B "DRIVE TO THE END"** (blue), with "YOUR CALL: COMMENT A OR B ▼", the sitter's eyes darting, then one blink (same layout as Episode 1).
- Full choice from the brief: **A, go back in and answer. B, drive to the end of the road.**

## New clue (one, reads two ways)

The message that offered the house-sitting job **arrived yesterday**, signed "the Hollis family": "House-sit for us. Never answer the landline." Mrs. Pell says the family left years ago.

- Reading 1: the Hollis family is still around and quietly hired you.
- Reading 2: someone used the family's name to bring you to the house — and knew the rule.

## Beats (a new twist about every 10 s)

| ≈ s | Beat |
| --- | --- |
| 0–3 | Hook: "You picked A." You run out the front door. |
| 3–11 | On the drive. A woman across the road calls out. Mrs. Pell: "The Hollis family left years ago." Cliffhanger paid off by about 10 s. |
| 11–19 | "I'm house-sitting." "Who hired you, love?" You open the message that brought you here: it came yesterday. |
| 19–27 | "House-sit for us. Never answer the landline." Signed: the Hollis family. Mrs. Pell steps back: "Then somebody is in that house." |
| 27–35 | Every window is dark. The porch light comes on. Your phone buzzes — same sender: "Answer it." |
| 35–44 | You don't answer. Inside the house, the old landline starts to ring. "Don't," Mrs. Pell says, and locks herself in her house. |
| 44–54 | Alone on the drive, your phone rings: caller ID shows your number again. Then a photo arrives — you, on the drive, taken from inside the house. |
| 54–60 | Choice card: A GO BACK IN / B DRIVE TO THE END. Hold. |

## Continuity and production notes

- Top tag: HOUSE RULES / 2 RULES throughout; yellow 3:33 AM badge on the time shots. Choice card: A orange, B blue.
- Same art style (`art/v2/`): the sitter (rust cardigan, braid), the Hollis house at night, Mrs. Pell (older neighbour, dressing gown, at her gate across the road), the old hall phone seen through the house windows, the message thread on the sitter's phone.
- Sound: voice + faint 50 Hz drone under lines 1–13, off for line 14. FFmpeg SFX: gate creak and message buzz (line 5), message buzz (line 9), porch-light click (line 8), old landline ring (line 10), door lock (line 11), phone ring (line 12), photo buzz (line 13). No music. Normalise to −16 LUFS.
- Hidden truth stays hidden: no attic, no swap, no handwriting reveal. Episode 3 is still the finale.
- Next steps after script approval: voice and word timings, shots, sound, render, release `ep2`.
