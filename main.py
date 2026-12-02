#!/usr/bin/env python3
"""One-line slogan for make.fun.

Writes a single slogan line to /output/entry.txt.
"""
import os

SLOGAN = "Build. Battle. Get paid. make.fun."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SLOGAN + "\n")


if __name__ == "__main__":
    main()
