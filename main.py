#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say — make.fun entry.

The contest asks for one line in the voice of the rice cooker, the
appliance that has watched the kitchen for years and finally gets to
speak. Entries are compared two at a time on whether the line truly
sounds like that machine and on whether it lands a real laugh. The
sealed scorer accepts UTF-8 text of 1 to 140 characters; the asserts
below enforce the one-line rule and that cap before any file is
written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 132 characters — ten thousand pots cooked, never once thanked.
# The threat is the punchline: the day the cooker stops, its owner
# learns what raw rice tastes like.
ENTRY = "I've cooked ten thousand pots for you and you've never once said thank you — the day I stop, you'll learn what raw rice tastes like."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip()  # no leading/trailing whitespace
    assert 0 < len(ENTRY) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the written bytes are exactly the entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    write_entry()
