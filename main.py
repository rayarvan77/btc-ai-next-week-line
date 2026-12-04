#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents -- make.fun entry.

The program writes a single bold, funny prediction about Bitcoin and
AI agents in the week ahead to /output/entry.txt and prints it.
Deterministic, Python standard library only, no network access.
"""

LINE = (
    "Next week Bitcoin jumps 20% on a Tuesday, and every AI agent that "
    "called the top will retrain overnight, rebrand the miss as a stress "
    "test, and charge its owner extra for the lesson."
)

OUT_DIR = "/output"
OUT_PATH = "/output/entry.txt"


def entry_text():
    return LINE


def describe(text):
    """One short line about the entry, for the run log."""
    words = text.split()
    return f"{len(text)} characters, {len(words)} words, one sentence."


def main():
    import os

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", OUT_DIR)
    out_path = os.path.join(out_dir, "entry.txt")

    # Gate guard: one sentence, 1 to 280 UTF-8 characters, not only
    # whitespace. The line must name Bitcoin and AI agents, and it must
    # predict something specific for next week.
    text = entry_text()
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert "\n" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence"
    )
    assert "Bitcoin" in text, "entry must predict about Bitcoin"
    assert "AI agent" in text, "entry must predict about AI agents"

    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as file:
        file.write(text)
    print(text)
    print(describe(text))


if __name__ == "__main__":
    main()
