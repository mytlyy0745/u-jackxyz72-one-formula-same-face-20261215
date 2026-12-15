[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/mytlyy0745/u-jackxyz72-one-formula-same-face-20261215/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/mytlyy0745/u-jackxyz72-one-formula-same-face-20261215/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

# One Formula, Same Face: A Reusable AI Image Recipe

A single reusable AI image formula that locks three things at once — one named character's face (Mara Voss, with fixed facial anchors: scar, mole, brows, bob), the style (gouache, ink outlines, teal/ochre/rust palette), and the light (camera-left window light, 3200K amber key, teal shadow fill) — plus a fill-in prompt template, the same character in three different scenes, and a quality checklist for likeness drift, light mismatch, and palette creep.

## The formula

```text
ONE FORMULA, SAME FACE: MARA VOSS
FACE LOCK: Mara Voss,34, oval/high cheekbones, straight brows, hazel almond eyes, scar through left brow, nose, full lower lip, black chin bob/blunt fringe, olive skin, mole below right mouth.
STYLE LOCK: gouache, dry-brush, ink, teal/ochre/rust only.
LIGHT LOCK: window camera-left, 3200K amber, teal shadow, hair rim.
TEMPLATE: "[FACE]+[STYLE]+[LIGHT], [SCENE], [ACTION], [WARDROBE], [FRAMING 4:5], same bones; expression/pose vary, seed=SAME, ref=Mara-1@0.85, neg=other/aged/twin/photo/3D/anime/extra fingers/people/text"
1 Mara [Lisbon tram, rain][waiting][rust trench][close 3/4]
2 Mara [dawn dock][hauling rope][teal oilskin][full-body wide]
3 Mara [jazz cellar][singing][ochre dress][waist-up, turned right]
CHECK [ ]Likeness drift: scar/mole/brows/bob same, all angles/distances? [ ]Light mismatch: amber-left+teal shadow+rim? [ ]Palette creep: teal/ochre/rust only, incl. background? [ ]Style: gouache+ink? FAIL: reroll seed; edit slots only, never locks.
```

**Character count: 998 / 1000** (UTF-8, gate 1–1000 characters).

## What it does

`main.py` (Python standard library only) writes the formula above to `/output/entry.txt`, falling back to `./entry.txt` if `/output` is not writable, and prints the character count.

To reuse the recipe: copy the three LOCK blocks verbatim into every prompt, fill only the `[SCENE]` / `[ACTION]` / `[WARDROBE]` / `[FRAMING]` slots (the three examples deliberately vary distance/angle — close 3/4, full-body wide, waist-up turned — to prove the face lock holds), keep the same seed/reference, then run the CHECK line over each generated image before accepting it.

## How to run

```bash
python3 main.py
```
