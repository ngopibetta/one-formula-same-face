#!/usr/bin/env python3
"""One Formula, Same Face — writes a reusable AI image formula.

The lock block below is pasted verbatim into every prompt. Only the
scene slot changes, so face, style and light cannot drift between
images. Run: python3 main.py  (writes formula.md, prints it too)
"""
import os

# --- THE LOCK: never edit per scene. Edit once, regenerate the set. ---
FACE = (
    "Nara Kirana, 34, Indonesian woman: oval face, warm medium-brown skin, "
    "straight black hair in a low side braid over her left shoulder, "
    "dark-brown almond eyes with a slight left-eye squint when smiling, "
    "straight brows, small mole 4 mm below the left corner of her mouth, "
    "short straight nose, full lips, one chipped upper-right incisor "
    "visible only in open smiles, gold stud in her left ear only"
)
STYLE = (
    "cinematic 2D illustration, clean ink outlines, soft cel shading with "
    "one warm bounce layer, visible paper grain, palette locked to "
    "#2E4A4F deep teal, #C96F2E burnt orange, #E8DCC8 warm cream, "
    "#7A4A2B skin shadow, #1C1C1E ink; no other hues"
)
LIGHT = (
    "single key light from camera-left at 45 degrees, late-afternoon "
    "warmth (approx. 4300K), soft shadow falling to camera-right, "
    "gentle rim light on hair and left shoulder, exposure held so skin "
    "keeps its medium-brown value in every scene"
)
LOCK = f"FACE LOCK: {FACE}. STYLE LOCK: {STYLE}. LIGHT LOCK: {LIGHT}."
NEGATIVE = (
    "different woman, changed face, mole moved or missing, braid on the "
    "right shoulder, earring in right ear, blue or purple palette, neon, "
    "photorealistic, 3D render, harsh noon light, light from camera-right, "
    "extra fingers, text, watermark"
)

TEMPLATE = """\
PROMPT TEMPLATE (fill only the bracketed slots; paste the lock verbatim)

[LOCK — paste FACE LOCK + STYLE LOCK + LIGHT LOCK exactly as written]
Scene: [place + time, one sentence]. Action: [one verb phrase].
Wardrobe: [garment in locked palette colours only].
Framing: [shot size], eye-level, 85 mm feel, subject left of centre,
looking [direction]. Mood: [one word].
Negative: [paste NEGATIVE exactly]. Aspect: [9:16 / 4:5 / 16:9].

Rules: same reference sheet every time (front/three-quarter/profile
headshots + palette strip, one composite, output aspect); change one
slot per generation; regenerate a drifted face, never inpaint it
(inpainting moves the mole); seed family and sampler fixed per set.
"""

SCENES = [
    (
        "Scene 1 — Dawn market",
        "a covered morning market, steam over spice stalls",
        "weighing chillies into a woven basket, half-smiling at a customer",
        "burnt-orange kebaya top, deep-teal sarong",
        "medium shot", "toward camera-right", "warm",
    ),
    (
        "Scene 2 — Rainy workshop",
        "a small motorcycle workshop doorway, rain curtain behind her",
        "wiping her hands on a cream cloth, laughing at an off-screen joke",
        "deep-teal work shirt with sleeves rolled to the elbow, cream apron",
        "medium close-up", "just past the camera", "bright",
    ),
    (
        "Scene 3 — Night train",
        "a night-train window seat, dark teal landscape sliding past",
        "reading a paperback, braid resting on the page corner",
        "cream knit cardigan over a burnt-orange dress",
        "close-up", "down at the book", "quiet",
    ),
]

CHECKLIST = """\
QUALITY CHECKLIST (score each generated image; reject below 8/10)

Face (likeness drift)
[ ] Mole below the left mouth corner, same size and place
[ ] Braid over the LEFT shoulder; gold stud in LEFT ear only
[ ] Same oval face, almond eyes, straight brows; age reads 34, not 24/44
[ ] Skin stays warm medium-brown, not lightened or greyed
Style (palette creep)
[ ] Only the five locked hex hues; no blue/purple/neon intruders
[ ] Ink outlines + cel shading + paper grain; not photo, not 3D
Light (light mismatch)
[ ] Key light from camera-left; shadow falls camera-right
[ ] Warm late-afternoon cast even in night/rain scenes (lamp = same warmth)
[ ] Rim light on hair/left shoulder present, exposure matches the set
Craft
[ ] Hands correct, no text/watermark, wardrobe in locked colours
Fix map: face drift -> restore lock verbatim, drop scene adjectives;
palette creep -> name the intruding hue in Negative; light flipped ->
add "shadow to camera-right" to the scene slot, never edit LIGHT LOCK.
"""


def build_formula() -> str:
    lines = [
        "# One Formula, Same Face — a reusable AI image recipe",
        "",
        "One lock, pasted verbatim; only the scene slot changes. That is",
        "the whole trick: consistency comes from never re-describing her.",
        "",
        "## The lock (face + style + light, in one block)",
        "",
        LOCK,
        "",
        f"NEGATIVE: {NEGATIVE}.",
        "",
        "## " + TEMPLATE.splitlines()[0],
        "",
        "\n".join(TEMPLATE.splitlines()[1:]),
        "## The same character in three scenes (lock held verbatim)",
        "",
    ]
    for title, place, action, wardrobe, shot, gaze, mood in SCENES:
        prompt = (
            f"{LOCK} Scene: {place}. Action: {action}. "
            f"Wardrobe: {wardrobe}. Framing: {shot}, eye-level, 85 mm "
            f"feel, subject left of centre, looking {gaze}. "
            f"Mood: {mood}. Negative: {NEGATIVE}. Aspect: 4:5."
        )
        assert prompt.count(FACE) == 1 and prompt.count(LIGHT) == 1
        lines += [f"### {title}", "", prompt, ""]
    lines += ["## " + CHECKLIST.splitlines()[0], "",
              "\n".join(CHECKLIST.splitlines()[1:])]
    return "\n".join(lines).rstrip() + "\n"


def main() -> None:
    formula = build_formula()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "formula.md")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(formula)
    os.chmod(path, 0o644)
    print(formula, end="")


if __name__ == "__main__":
    main()
