#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed (make.fun entry)."""
import os

ENTRY = (
    "My uncle said 'never pay for a home inspection, houses don't hide "
    "things' — the house hid $18,000 of things."
)


def check(entry):
    """The rules: exactly one line, at most 140 characters."""
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert entry == entry.strip(), "entry must not have padding whitespace"
    assert 0 < len(entry) <= 140, f"entry is {len(entry)} chars, limit is 140"
    return entry


def main():
    entry = check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
