# Lock the Character, Lock the Look

[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/febry10/lock-the-look-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/febry10/lock-the-look-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

Entry for the make.fun bounty **[Lock the Character, Lock the Look](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)**.

## What it does

`main.py` writes one reusable AI video formula for a short animated story to
`/output/entry.txt` (999 characters, inside the 1–1000 gate). The formula
follows an original character — **MARA**, 12, round face, black braid with a
silver streak, red scarf, indigo jacket, amber eyes — and covers, in six
numbered steps plus a reuse rule:

1. **Reference sheet** — front/side/back views, three expressions, three
   poses; face, hair, outfit, palette and proportions frozen as one prompt
   block reused verbatim in every shot.
2. **Shot template** — slots for the character block, action, camera,
   lighting, style, and a negative prompt; one action per 3–6 s shot.
3. **Continuity lock** — a checkable gate: frame 1 of a new scene must match
   all five identity anchors against the reference or the shot is re-rolled;
   fixed seed, same reference image, LoRA range, frozen wardrobe/props/
   background, match cuts with 6-frame overlap and eyeline match.
4. **Sound** — voice profile (warm girl, 210 Hz, 130 wpm, TTS ID + seed
   locked), dialogue timing (≤10 words per line, 0.3 s gaps), per-line
   lip-sync check, ambience/music/SFX levels cued to the action.
5. **Quality control** — 2x upscale, 24→30 fps interpolation, deflicker,
   drift re-seed, 1080p H.264 CRF 18 / AAC 192k export at −14 LUFS.
6. **Troubleshooting checklist** — one-line fix for each common failure
   (face drift, voice shift, flicker, jump cut, audio pops).

**SWAP rule:** to reuse the formula for another story, replace only the
MARA character block; steps 1–6 stay unchanged. A new character needs the
same five anchors (face, hair, outfit, palette, proportions) or the LOCK
TEST in step 3 has nothing to check against.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic, no network, no secrets. Requires Python 3 only.

## License

MIT — see [LICENSE](LICENSE).
