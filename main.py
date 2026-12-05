#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes one brutal line roasting my own Wi-Fi to /output/entry.txt.
The line is hardcoded: no network, no randomness, no input files, so the
output is byte-identical on every run.

Winning line (tournament winner, C01): picked by a local judge tournament
over 12 candidate roasts — 4-round Swiss, two independent judges (Caffeine
router and Bansos Gratis gpt-6.2-astra), separately reported. C01 went 8-0
overall (4-0 with Caffeine, 4-0 with Astra), including beating the runner-up
C04 head-to-head under both judges.
"""

import os

LINE = (
    "My Wi-Fi has full bars and zero courage \u2014 it loads nothing, "
    "drops everything, and still acts like it's doing me a favour."
)


def main():
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-180
    # characters, not only whitespace.
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, gate is 1-180"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
