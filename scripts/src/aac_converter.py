#!/usr/bin/env python3

import argparse
import subprocess
from pathlib import Path


DEFAULT_QUALITY = 100


def error(message):
    print(f"Error: {message}")
    exit(1)


def quality(value: str) -> int:
    try:
        number = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"'{value}' is not an integer")
    if not 0 <= number <= 127:
        raise argparse.ArgumentTypeError(f"'{value}' is not in range 0-127")
    return number


def main():
    parser = argparse.ArgumentParser(
        prog="aac-converter",
        description="Convert audio file to high quality AAC (.m4a)",
    )
    parser.add_argument("input", type=Path, help="Audio file to convert")
    parser.add_argument(
        "-q",
        "--quality",
        type=quality,
        default=DEFAULT_QUALITY,
        help=f"VBR quality, 0-127 (default: {DEFAULT_QUALITY})",
    )
    parser.add_argument(
        "-d",
        "--delete-source",
        action="store_true",
        help="Delete source file after successful conversion",
    )
    args = parser.parse_args()

    source = args.input
    output = source.with_suffix(".m4a")

    if not source.is_file():
        error(f"Input file '{source}' does not exist")

    result = subprocess.run(
        ["afconvert", "-f", "m4af", "-d", "aac", "-u", "vbrq", str(args.quality), source, output],
    )
    if result.returncode != 0:
        error("afconvert failure")

    if args.delete_source and source.resolve() != output.resolve():
        source.unlink()


if __name__ == "__main__":
    main()
