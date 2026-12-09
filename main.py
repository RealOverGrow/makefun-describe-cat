#!/usr/bin/env python3
"""Describe Your Cat in One Line — entry generator.

Writes one line (the cat, in the cat's own voice) to /output/entry.txt
and asserts the competition gate in code: UTF-8 text, 1-200 chars,
not only whitespace. Bounty: u-jackxyz72-describe-your-cat-in-one-line-96d0b02e
"""

import os
import sys

# The line: one scene, one punch, in the cat's voice.
# Named person (Sari) + escalation (basket -> blouse -> apology letter
# -> interview in a towel) + kicker in the last clause.
ENTRY = (
    "They call me Chairman Meow; I claimed the laundry basket at noon, "
    "shredded Sari's only interview blouse by six, and now I sleep on "
    "her apology letter like a throne while she interviews in a towel."
)

GATE_MIN = 1
GATE_MAX = 200


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Gate check BEFORE writing: length and non-blank, per competition.yaml.
    text = ENTRY.strip()
    assert GATE_MIN <= len(text) <= GATE_MAX, (
        f"gate failed: entry is {len(text)} chars, must be {GATE_MIN}-{GATE_MAX}"
    )
    assert text.strip(), "gate failed: entry is only whitespace"

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Verify what was actually written: read back, re-check the gate.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read().strip()
    assert written == text, "verify failed: entry.txt does not match ENTRY"
    assert GATE_MIN <= len(written) <= GATE_MAX, (
        f"verify failed: written entry is {len(written)} chars"
    )
    print(f"Wrote {path}: {len(written)} chars")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
