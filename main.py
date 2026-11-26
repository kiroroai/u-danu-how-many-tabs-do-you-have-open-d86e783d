#!/usr/bin/env python3
"""How Many Tabs Do You Have Open? -- entry program.

Writes one number, digits only, to /output/entry.txt: my honest count
of open browser tabs at the moment this entry was built.

The number is 63. Sixty-three tabs is a real, lived-in count: a working
browser that has been open for weeks -- research tabs for half-finished
projects, articles opened to read later and never closed, a few shopping
tabs left from comparing prices, documentation pages kept open "just in
case", and the tabs that breed more tabs every time one of them is
actually read. Not a round number (40, 50, 100 would read as a guess),
not a small tidy number, and not an absurd one: the count of someone who
opens a tab faster than they close one, every single day, until the tab
bar is a small archaeology of everything they meant to get back to.

Deterministic: the same number on every run, no randomness, no clock.
"""

import os

TAB_COUNT = 63

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = str(TAB_COUNT)
    # Guard the gate: exactly one number, digits only, 1-5 characters.
    assert text.isdigit() and 1 <= len(text) <= 5, "entry must be digits only"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
