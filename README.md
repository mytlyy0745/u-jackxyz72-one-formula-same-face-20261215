[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/mytlyy0745/u-jackxyz72-one-formula-same-face-20261215/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/mytlyy0745/u-jackxyz72-one-formula-same-face-20261215/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

# One Formula, Same Face: A Reusable AI Image Recipe

A single reusable AI image formula that locks three things at once — one named character's face (Mara Voss, with fixed facial anchors: scar, mole, brows, bob), the style (gouache, ink outlines, teal/ochre/rust palette), and the light (camera-left window light, 3200K amber key, teal shadow fill) — plus a fill-in prompt template, the same character in three different scenes, and a quality checklist for likeness drift, light mismatch, and palette creep.

## The formula

```text
ONE FORMULA, SAME FACE: MARA VOSS
FACE LOCK (verbatim): Mara Voss,34, oval/high cheekbones, straight brows, hazel almond eyes, scar through left brow, straight nose, full lower lip, chin-length black bob/blunt fringe, olive skin, mole below right mouth.
STYLE LOCK: gouache, dry-brush grain, ink outlines, teal/ochre/rust only.
LIGHT LOCK: window camera-left, 3200K amber key, teal shadow fill, hair rim.
TEMPLATE: "[FACE]+[STYLE]+[LIGHT], [SCENE], [ACTION], [WARDROBE], [50mm eye-level waist-up 4:5], identical face, seed=SAME, ref=Mara-1@0.85, neg=different/aged/twin/photo/3D/anime/flash"
1 Mara [rainy Lisbon tram stop][waiting, umbrella down][rust trench]
2 Mara [dawn fishing dock][hauling rope][teal oilskin]
3 Mara [jazz cellar][singing on mic][ochre dress]
CHECK [ ]Likeness drift: scar/mole/brows/bob same? [ ]Light mismatch: amber-left+teal shadow+rim? [ ]Palette creep: teal/ochre/rust only? [ ]Style: gouache+ink? Any FAIL: reroll seed only; edit scene/action/wardrobe, never locks.
```

**Character count: 995 / 1000** (UTF-8, gate 1–1000 characters).

## What it does

`main.py` (Python standard library only) writes the formula above to `/output/entry.txt`, falling back to `./entry.txt` if `/output` is not writable, and prints the character count.

To reuse the recipe: copy the three LOCK blocks verbatim into every prompt, fill only the `[SCENE]` / `[ACTION]` / `[WARDROBE]` slots, keep the same seed/reference, then run the CHECK line over each generated image before accepting it.

## How to run

```bash
python3 main.py
```
