#!/usr/bin/env python3
"""Write the lazy one-liner entry to /output/entry.txt and print it."""
import os

LINE = "I'm not lazy; I'm in permanent energy-saving mode, and even my motivation asked for a day off to recover from yesterday's nap."


def main():
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
