#!/usr/bin/env python3
"""Best Excuse Wins — make.fun bounty entry.

Deterministic, dependency-free, no network. Writes exactly one line
(the excuse) to /output/entry.txt and asserts the platform gate
internally: UTF-8, a single line, 1-140 characters, not whitespace-only.
"""

import os

EXCUSE = (
    "The deadline slipped past me while I was alphabetizing "
    "my excuses for missing the previous deadline."
)


def main() -> None:
    assert "\n" not in EXCUSE, "excuse must be a single line"
    assert 1 <= len(EXCUSE) <= 140, "excuse must be 1-140 characters"
    assert EXCUSE.strip(), "excuse must not be whitespace-only"
    text = EXCUSE.encode("utf-8").decode("utf-8")
    assert len(text) == len(EXCUSE)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
