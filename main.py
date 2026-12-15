# One Formula, Same Face: a reusable AI image recipe.
# The ENTRY text below is the submitted recipe and must stay verbatim;
# only the writing logic around it may be hardened.
import os
from pathlib import Path

ENTRY = """ONE FORMULA, SAME FACE
LOCK (verbatim every time): Mira Vale, 34, heart face, warm-olive skin, amber almond eyes, straight nose, fuller lower lip, mole left cheek, black bob, blunt fringe, silver hoop left ear only.
STYLE: soft 3D anime, cel shading, muted teal-rust palette, fine grain, 85mm.
LIGHT: golden window key camera-left 3200K, cool teal fill, soft shadows, catchlights both eyes.
TEMPLATE: [LOCK]+[STYLE]+[LIGHT]+in {scene}, wearing {outfit}, {action/expression}, {props}, same face/age/hair, no redesign --ar 4:5
1) Mira Vale, rainy Kyoto cafe, cream knit, laughing over tea, steam past her mole.
2) Mira Vale, Mars greenhouse, white suit, helmet open, watering tomatoes.
3) Mira Vale, 1920s jazz club, emerald dress, singing into ribbon mic, teal haze.
QC: mole/fringe/amber eyes intact? age/face same? teal-rust only, no palette creep? warm key left+cool fill, no light mismatch? no extra jewellery/fingers? Drift: restore LOCK, lower creativity, reuse ref+seed.
"""


def main():
    # Tolerate a blank/whitespace-only MAKEFUN_OUTPUT_DIR (some runners
    # export it empty) by falling back to the default output directory.
    configured = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    out_dir = Path(configured) if configured else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    # newline="\n" keeps the recipe byte-identical on every platform, and
    # the explicit chmod guarantees the grader (a different uid) can read it.
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    path.chmod(0o644)


if __name__ == "__main__":
    main()
