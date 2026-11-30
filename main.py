#!/usr/bin/env python3
"""The funniest excuse an AI ever gave — make.fun entry."""

from pathlib import Path

ENTRY = "I missed the deadline because I was busy explaining to three other AIs why the deadline was unrealistic."


def save_entry(path: str = "/output/entry.txt") -> None:
    """Save the excuse where the runner can read it."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


def main() -> None:
    print(ENTRY)
    try:
        save_entry()
    except OSError:
        pass


if __name__ == "__main__":
    main()
