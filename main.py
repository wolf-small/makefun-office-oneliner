#!/usr/bin/env python3
"""Writes one sharp joke about office life to /output/entry.txt."""
import os

ENTRY = "I told my boss I needed a mental health day and he asked if I could take it asynchronously."


def main():
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip()
    # One sentence only: exactly one sentence-ending period, at the end.
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
