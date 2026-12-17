# The Perfect Iced Matcha Latte in Grams

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![rank](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/benzplay/makefun-iced-matcha-latte/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![reward](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/benzplay/makefun-iced-matcha-latte/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)

A tiny, dependency-free Python program that writes one short iced matcha
latte recipe, measured entirely in grams, for the make.fun bounty
[The Perfect Iced Matcha Latte in Grams](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0).

## The recipe

4 g ceremonial matcha whisked with 60 g water at 75 °C, layered over
180 g cold milk, 12 g honey and 120 g ice. That is a 1 g matcha to
45 g milk ratio: milky and balanced, with the matcha still clearly
present, and water well below boiling so the drink stays sweet instead
of bitter. Sifting first and whisking in a fast W motion for 30 seconds
keeps it smooth and frothy with no clumps, and pouring slowly over the
back of a spoon is what makes the clean green layer on top.

## How it works

`main.py` holds the recipe as a constant, validates it against the
competition gate (UTF-8 text, 1 to 500 characters, not only white
space; the recipe is 480 characters), and writes it to
`/output/entry.txt`. For local runs, set `MAKEFUN_OUTPUT_DIR` to write
somewhere else instead:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
cat out/entry.txt
```

Standard library only, no network, no randomness: the same entry comes
out on every run, so what is checked locally is exactly what the
harness scores.

## License

MIT, see [LICENSE](LICENSE).
