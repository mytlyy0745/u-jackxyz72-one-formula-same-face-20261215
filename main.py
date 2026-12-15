#!/usr/bin/env python3
"""Write the reusable AI image formula to /output/entry.txt (fallback ./entry.txt)."""

import os

ENTRY = """ONE FORMULA, SAME FACE: MARA VOSS
FACE LOCK (verbatim): Mara Voss,34, oval face/high cheekbones, straight brows, hazel almond eyes, scar through left brow, straight nose, full lower lip, chin-length black bob/blunt fringe, olive skin, mole below right mouth.
STYLE LOCK: gouache, dry-brush grain, ink outlines, teal/ochre/rust only; no photo/3D/anime.
LIGHT LOCK: window light camera-left, 3200K amber key, teal shadow fill, hair rim; no flash/neon/midday.
TEMPLATE: "[FACE]+[STYLE]+[LIGHT], [SCENE], [ACTION], [WARDROBE], [50mm eye-level waist-up], same woman, identical face, seed=_, ref=Mara-1"
1 Mara [rainy Lisbon tram stop][waiting, umbrella down][rust trench]
2 Mara [dawn fishing dock][hauling rope][teal oilskin]
3 Mara [jazz cellar][singing on mic][ochre dress]
CHECK [ ]Likeness drift: scar/mole/brows/bob same? [ ]Light mismatch: amber-left+teal shadow+rim? [ ]Palette creep: teal/ochre/rust only? [ ]Style: gouache+ink? Any x: regenerate; change only [SCENE]/[ACTION], never locks."""


def main() -> None:
    path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"Wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
