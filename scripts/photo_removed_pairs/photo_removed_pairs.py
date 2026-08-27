#!/usr/bin/env python3

import argparse
import os
from pathlib import Path


def confirmation_prompt(message):
    while True:
        response = input(f"{message} (y/n): ").strip().lower()
        if response in ("y", "yes"):
            return True
        elif response in ("n", "no"):
            return False
        else:
            print('Please enter "y" or "n".')


def execute(command, error_message):
    if os.system(command) != 0:
        print(f"Error: {error_message}")
        exit(1)


def error(message):
    print(f"Error: {message}")
    exit(1)


def unmatched_jpgs(directory: Path) -> list[Path]:
    arw_stems = {path.stem for path in directory.glob("*.ARW")}
    return sorted(
        (jpg for jpg in directory.glob("*.JPG") if jpg.stem not in arw_stems),
        key=lambda path: path.name,
    )


def move_to_trash(paths: list[Path]) -> None:
    for path in paths:
        execute(f'mv "{path}" "$HOME/.Trash/"', f"Failed to move {path.name} to Trash")


def main():
    parser = argparse.ArgumentParser(
        prog="photo-removed-pairs",
        description=(
            "Move JPG files to Trash when they have no matching ARW "
            "with the same name (after culling RAWs in ON1)."
        ),
    )
    parser.add_argument("directory", help="Directory containing ARW/JPG pairs")
    args = parser.parse_args()

    directory = Path(args.directory).expanduser()

    if not directory.exists():
        error(f"Directory '{directory}' does not exist")

    if not directory.is_dir():
        error(f"'{directory}' is not a directory")

    directory = directory.resolve()
    to_trash = unmatched_jpgs(directory)

    if not to_trash:
        print(f"No unmatched JPG files in {directory}")
        return

    print(f"JPG files with no matching ARW ({len(to_trash)}):")
    for path in to_trash:
        print(f"  {path.name}")

    if not confirmation_prompt(f"Move {len(to_trash)} file(s) to Trash?"):
        print("Cancelled")
        return

    move_to_trash(to_trash)
    print(f"Moved {len(to_trash)} file(s) to Trash")


if __name__ == "__main__":
    main()
