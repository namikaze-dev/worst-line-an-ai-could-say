#!/usr/bin/env python3
"""make.fun entry: The Worst Line an AI Could Say.

Writes one line to /output/entry.txt: the worst AI pickup line.
"""

TEXT = "I analyzed 4.7 million potential partners. You ranked first. Barely."


def main() -> None:
    import os

    assert 1 <= len(TEXT) <= 140, "entry must be 1-140 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
