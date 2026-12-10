#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes one excuse, a single line under the 200-character cap, to
/output/entry.txt, exactly as the competition rules require.
"""

from pathlib import Path

EXCUSE = "I'd have been here at nine, but my bed filed for custody of me and won."
# The joke lands on the custody twist: the bed is not a place, it is a party
# to the dispute, and it won the case before the meeting even started.


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 200, f"excuse is {len(text)} chars, must be 1-200"
    assert "\n" not in text, "excuse must be a single line"
    output.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} characters to {output}")


if __name__ == "__main__":
    main()
