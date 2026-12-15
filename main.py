# One Formula, Same Face: a reusable AI image recipe.
import os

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
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
