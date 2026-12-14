# The Product Photo Prompt Formula

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/minhvo7332/product-photo-prompt-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/minhvo7332/product-photo-prompt-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

One reusable fill-in prompt formula plus one filled example that turns any
small product into a studio-quality e-commerce photo.

## The formula

Fill in the brackets — one word per slot — and paste into any image tool:

> "Studio photo of [PRODUCT], [LIGHTING], on [BACKGROUND], shot from [ANGLE] with [LENS], in [STYLE] style. Product centred, filling two-thirds of the frame, crisp details, true colours, soft shadows, clean e-commerce look."

Every photographic decision is locked as a slot: lighting, background, camera
angle, lens and style. A new product drops in with one word swapped per
bracket and nothing else rewritten.

## Filled example

> "Studio photo of a matte sage-green ceramic mug, steam curling above it, soft diffused window light from the left, on a seamless warm-white backdrop, shot from a 45-degree three-quarter angle with an 85mm lens, in minimal Scandinavian style. Product centred, filling two-thirds of the frame, crisp details, true colours, soft shadows, clean e-commerce look."

## How to run

```sh
python3 -P -s main.py
```

Writes the entry text (714 characters, 111 words) to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set).

Built for the make.fun competition
"The Product Photo Prompt Formula"
(`u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b`).
