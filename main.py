#!/usr/bin/env python3
"""Standup Alibi Sprint — writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os
import stat

TEXT = (
    "I missed standup because my smart fridge locked me out after I tried "
    "to negotiate its electricity bill down for the third time this week."
)


def check_gate(text: str) -> None:
    """Kit gate: UTF-8 text of 1 to 180 characters, not only white space,
    and a single sentence (one terminal period, no line breaks)."""
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"


def main() -> None:
    check_gate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
