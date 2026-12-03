#!/usr/bin/env python3
"""The Router's Alibi.

Writes exactly one 86-character line to /output/entry.txt: the router
hears "you're breaking up", takes it personally, and reboots.
"""

import os

ENTRY = "I dropped the call as you said 'you're breaking up'—I took it personally and rebooted."
MAX_CHARS = 140


def validate_entry(entry: str) -> None:
    """Fail loudly if the line would miss this bounty's sealed gate."""
    # Gate guard: UTF-8 text, 1-140 characters, not only whitespace.
    # The em dash counts as one character, so the line is 86 characters /
    # 88 UTF-8 bytes.
    assert 1 <= len(entry) <= MAX_CHARS, "entry must be 1-140 characters"
    assert entry.strip() == entry and entry.strip(), "entry must be clean text"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    # The router speaks in first person and names the drop it caused;
    # guard both so a future edit cannot drift off-brief.
    assert entry.startswith("I dropped"), "entry must be the router's excuse"
    assert "rebooted" in entry, "entry must name the router's act"
    entry.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
