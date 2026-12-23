#!/usr/bin/env python3
"""Run-length encoding grader for make.fun competition.

Reads one input file <id>.in from MAKEFUN_INPUT_DIR, encodes it as RLE,
writes output to MAKEFUN_OUTPUT_DIR/<id>.out.

Usage: python3 -P -s main.py
"""
import os
import sys


def rle_encode(text):
    """Encode text using run-length encoding.

    Each maximal run of one repeated character becomes that character
    followed by its length in decimal (no leading zeros), count of 1
    for runs of length 1. Output parts are joined with single join.

    Examples:
        aaabbc    -> a3b2c1
        abcd      -> a1b1c1d1
        zzzzzzzzzz -> z10
        abba      -> a1b2a1
    """
    parts = []
    for ch, g in __import__("itertools").groupby(text):
        parts.append(ch + str(len(list(g))))
    return "".join(parts)


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    # Discover input files
    if not os.path.isdir(input_dir):
        print(f"ERROR: input dir not found: {input_dir}", file=sys.stderr)
        sys.exit(1)

    files = sorted(f for f in os.listdir(input_dir) if f.endswith(".in"))
    if not files:
        print("ERROR: no .in files found in input dir", file=sys.stderr)
        sys.exit(1)

    # Create output directory once (avoid os.makedirs per file)
    os.makedirs(output_dir, exist_ok=True)

    for fname in files:
        filepath = os.path.join(input_dir, fname)
        # Extract id: remove .in suffix
        rid = fname[:-3]

        with open(filepath, "rb") as f:
            raw = f.read()

        # Strip trailing line ends (LF, CR LF, or none)
        # Remove trailing \r\n or \n robustly
        while raw.endswith(b"\r\n") or raw.endswith(b"\n"):
            if raw.endswith(b"\r\n"):
                raw = raw[:-2]
            else:
                raw = raw[:-1]

        # Decode to string; input is lowercase ASCII a-z
        text = raw.decode("ascii")

        # Run-length encode
        encoded = rle_encode(text)

        out_path = os.path.join(output_dir, rid + ".out")
        with open(out_path, "w") as f:
            f.write(encoded + "\n")  # trailing newline optional


if __name__ == "__main__":
    main()