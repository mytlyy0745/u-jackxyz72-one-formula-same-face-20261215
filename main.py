#!/usr/bin/env python3
"""Write the reusable AI image formula to /output/entry.txt (fallback ./entry.txt)."""

import os

ENTRY = """ONE FORMULA, SAME FACE: MARA VOSS
FACE LOCK: Mara Voss,34, oval/high cheekbones, straight brows, hazel almond eyes, scar through left brow, nose, full lower lip, black chin bob/blunt fringe, olive skin, mole below right mouth.
STYLE LOCK: gouache, dry-brush, ink, teal/ochre/rust only.
LIGHT LOCK: window camera-left, 3200K amber, teal shadow, hair rim.
TEMPLATE: "[FACE]+[STYLE]+[LIGHT], [SCENE], [ACTION], [WARDROBE], [FRAMING 4:5], same bones; expression/pose vary, seed=SAME, ref=Mara-1@0.85, neg=other/aged/twin/photo/3D/anime/extra fingers/people/text"
1 Mara [Lisbon tram, rain][waiting][rust trench][close 3/4]
2 Mara [dawn dock][hauling rope][teal oilskin][full-body wide]
3 Mara [jazz cellar][singing][ochre dress][waist-up, turned right]
CHECK [ ]Likeness drift: scar/mole/brows/bob same, all angles/distances? [ ]Light mismatch: amber-left+teal shadow+rim? [ ]Palette creep: teal/ochre/rust only, incl. background? [ ]Style: gouache+ink? FAIL: reroll seed; edit slots only, never locks."""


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
