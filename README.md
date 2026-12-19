# A Friendly Robot Trying to Bake Bread

[![make.fun](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/tongsang199712-cyber/makefun-robot-bake-febbcbef-r5/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/tongsang199712-cyber/makefun-robot-bake-febbcbef-r5/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

An entry for the make.fun one-image bounty: a tiny, earnest kitchen robot
dusted in flour, proudly holding a hilariously lopsided sourdough loaf —
one side risen tall and golden, the other collapsed flat like a deflated
balloon.

## How it works

The picture ships in this repository at `assets/entry.png` (1024×1024 PNG).
`main.py` warms it up with a bakery colour grade (saturation and contrast
lift, warm tint, soft vignette, sharpening), frames it, adds a
"FRESH FROM THE OVEN!" caption ribbon, and writes the result as `entry.png`
inside the output directory named by `MAKEFUN_OUTPUT_DIR`, falling back to
`/output` when the variable is unset. Without Pillow it ships the bundled
picture untouched.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see `LICENSE`.
