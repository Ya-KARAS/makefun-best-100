#!/usr/bin/env python3
"""Writes the entry line to /output/entry.txt."""

SENTENCE = "$100 on a secondhand mechanical keyboard: every keystroke since has felt like a promotion I gave myself, and my typing speed paid it back in a week."

def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
