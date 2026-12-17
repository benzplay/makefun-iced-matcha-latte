#!/usr/bin/env python3
"""Write the iced matcha latte recipe entry for a make.fun bounty.

Competition: "The Perfect Iced Matcha Latte in Grams"
Slug: u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0
Bounty: https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0

The gate (from the kit RULES.txt): a sealed scorer checks that
``/output/entry.txt`` is UTF-8 text of 1 to 500 characters, not only
white space, and gives the entry a Valid column of 1 or 0. Only a valid
entry goes before the judge, who compares recipes two at a time on the
accuracy of the ratios, the clarity of the steps, and how easy the
recipe is to follow at home.

The task asks for one short, simple do-it-yourself iced matcha latte
recipe, written in grams, built from ceremonial matcha, water, milk and
sweetener, with plain whisking and layering steps and one sharp
temperature or ratio tip that makes the drink taste better.

Recipe design notes (why these numbers, all in grams so a kitchen scale
is the only measuring tool a home reader needs):

* 4 g ceremonial matcha is about two level teaspoons, the standard
  single-serving dose for a latte that still tastes like matcha once
  milk and ice dilute it. Less disappears; more turns grassy and harsh.
* 60 g water is fifteen times the matcha weight, enough liquid to whisk
  the powder into a smooth, pourable concentrate without clumps, but
  not so much that the finished drink tastes watery.
* 75 degrees Celsius is the sweet spot for ceremonial matcha: hot
  enough to bloom the powder and build foam, cool enough to avoid the
  bitterness and dull colour that boiling water causes. This doubles as
  the recipe's temperature tip.
* 180 g cold milk gives the headline ratio of 1 g matcha per 45 g milk,
  rich and milky while the matcha stays clearly present. Cold milk also
  protects the ice from melting too fast.
* 12 g honey is a gentle sweetness, roughly a tablespoon, enough to
  round off matcha's natural astringency without turning the drink
  into dessert. It dissolves in the milk before the matcha is layered.
* 120 g ice fills a tall glass about two thirds full, chilling the
  drink and giving the green layer something to rest on, while leaving
  room for the milk and matcha.

Method notes: sifting first is what prevents the stubborn clumps that
ruin home matcha; a fast W-shaped whisking motion (bamboo whisk or a
small electric frother) builds the thin foam in about 30 seconds.
Pouring the whisked matcha slowly over the back of a spoon spreads it
across the milk's surface instead of plunging through it, which is how
the clean two-tone layer forms. The reader stirs before drinking, so
the layer is presentation, not a flavour compromise.

This program is deliberately boring: standard library only, no network,
no randomness, no clock. The same entry text comes out on every run, so
what was checked locally is exactly what the harness scores. The output
directory honours the MAKEFUN_OUTPUT_DIR environment variable when set
(used for local test runs) and otherwise defaults to /output, matching
the harness contract in the kit rules.
"""

from __future__ import annotations

import os
from pathlib import Path

# The gate limits, copied from RULES.txt: UTF-8 text, 1 to 500
# characters, not only white space. The entry below is 480 characters,
# comfortably inside the limit with room to spare, so no trimming or
# truncation logic is needed anywhere in this program.
MIN_CHARS = 1
MAX_CHARS = 500

# The recipe itself, one line per ingredient line or step. Keeping the
# lines in a tuple makes the structure obvious and lets the validation
# below count the exact joined text that will be written to disk.
# Every quantity is in grams, as the task requires; the only other
# numbers are the water temperature, the whisking time, and the final
# matcha-to-milk ratio in the tip.
ENTRY_LINES = (
    "Iced Matcha Latte (1 glass)",
    "4g ceremonial matcha, 60g water (75°C), 180g cold milk, "
    "12g sweetener (honey), 120g ice.",
    "1. Sift matcha into a bowl, add water, whisk (bamboo whisk or "
    "frother) in a fast W motion 30 seconds until smooth, frothy, "
    "no clumps.",
    "2. Add ice, milk and honey to a glass; stir.",
    "3. Pour matcha slowly over a spoon's back to layer it on top. "
    "Stir, then drink.",
    "Tip: 75°C water, never boiling, keeps it sweet not bitter; "
    "1g matcha per 45g milk is the balanced ratio.",
)

# Join once at import time. The degree sign is a single Unicode code
# point, and the file is written as UTF-8, so the character count the
# gate sees is len(ENTRY) regardless of the byte length on disk.
ENTRY = "\n".join(ENTRY_LINES)


def validate_entry(text: str) -> str:
    """Check ``text`` against the gate and return it unchanged.

    The sealed scorer accepts UTF-8 text of 1 to 500 characters that is
    not only white space. Mirroring that check here means a bad edit to
    the recipe fails loudly at build or test time instead of silently
    scoring Valid = 0 in the harness. Three separate assertions keep
    the failure message specific about which part of the gate broke:
    empty or whitespace-only text, text under the minimum, and text
    over the 500-character ceiling.
    """
    assert text.strip(), "entry must not be empty or only white space"
    assert len(text) >= MIN_CHARS, (
        f"entry is {len(text)} characters, below the {MIN_CHARS} minimum"
    )
    assert len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, over the {MAX_CHARS} maximum"
    )
    # The recipe contract from the task: grams, the four named
    # ingredients, a whisking step, a layering step, and a tip. These
    # substring checks guard against an accidental edit dropping one of
    # the elements the judge brief explicitly weighs.
    lowered = text.lower()
    for required in ("matcha", "water", "milk", "honey", "whisk",
                     "layer", "tip:", "75°c"):
        assert required in lowered, f"entry is missing {required!r}"
    return text


def output_path() -> Path:
    """Return where entry.txt should be written.

    The harness reads /output/entry.txt. Local runs (and the kit check)
    set MAKEFUN_OUTPUT_DIR to a scratch directory so the same program
    can be exercised without touching the real /output. An empty value
    is treated as unset, since an empty path would write into the
    current directory by accident.
    """
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    directory = Path(override) if override else Path("/output")
    return directory / "entry.txt"


def write_entry() -> Path:
    """Validate the recipe and write it as UTF-8, returning the path.

    The parent directory is created if needed: the harness normally
    provides /output, but a fresh local directory may not exist yet,
    and creating it is harmless in both cases. No trailing newline is
    added, so the character count on disk matches len(ENTRY) exactly
    and the gate arithmetic stays trivial to audit.
    """
    text = validate_entry(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def main() -> None:
    """Entry point: write the recipe and report where it landed.

    The printed line is for humans running the program locally; the
    harness only reads the file. Including the character count makes
    the gate margin visible at a glance (480 of 500 at authoring time).
    """
    path = write_entry()
    print(f"wrote {path} ({len(ENTRY)} characters, gate {MIN_CHARS}-{MAX_CHARS})")


if __name__ == "__main__":
    main()
