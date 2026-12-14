"""The Product Photo Prompt Formula.

Writes one reusable fill-in prompt formula plus one filled example to
/output/entry.txt: a studio-quality e-commerce product photo prompt with
every photographic decision locked as a slot (lighting, background, camera
angle, lens, style), so any small product drops in with one-word swaps.
"""

import os

ENTRY = (
    "Fill in the brackets \u2014 one word per slot \u2014 and paste into any image tool:\n"
    '"Studio photo of [PRODUCT], [LIGHTING], on [BACKGROUND], shot from [ANGLE] '
    "with [LENS], in [STYLE] style. Product centred, filling two-thirds of the "
    "frame, crisp details, true colours, soft shadows, clean e-commerce look.\"\n"
    'Example: "Studio photo of a matte sage-green ceramic mug, steam curling above '
    "it, soft diffused window light from the left, on a seamless warm-white "
    "backdrop, shot from a 45-degree three-quarter angle with an 85mm lens, in "
    "minimal Scandinavian style. Product centred, filling two-thirds of the frame, "
    "crisp details, true colours, soft shadows, clean e-commerce look.\"\n"
    "Swap one word per bracket for any small product.\n"
)


def main() -> None:
    # Gate self-check: entry.txt must be 1-780 UTF-8 chars, template + example
    # under 120 words (RULES.txt).
    if not 1 <= len(ENTRY) <= 780:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-780")
    if len(ENTRY.split()) >= 120:
        raise ValueError(f"entry is {len(ENTRY.split())} words, must be under 120")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
