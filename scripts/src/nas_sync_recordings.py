#!/usr/bin/env python3

import argparse
import subprocess
from pathlib import Path


SOURCE = Path.home() / "Music" / "band-recording"
TARGET = Path("/Volumes/home/band/recordings")


def error(message):
    print(f"Error: {message}")
    exit(1)


def rsync_command(dry_run: bool, delete_source: bool) -> list[str]:
    command = [
        "rsync",
        "-av",
        "--exclude=.*",
    ]
    if dry_run:
        command.append("-n")
    else:
        command.append("--info=progress2")
    if delete_source:
        command.append("--remove-source-files")
    command.extend([f"{SOURCE}/", f"{TARGET}/"])
    return command


def main():
    parser = argparse.ArgumentParser(
        prog="nas-sync-recordings",
        description="Sync band recordings to NAS",
    )
    parser.add_argument(
        "-n",
        "--dry-run",
        action="store_true",
        help="Dry run",
    )
    parser.add_argument(
        "-d",
        "--delete",
        action="store_true",
        help="Delete source files",
    )
    args = parser.parse_args()

    if not SOURCE.is_dir():
        error(f"Source directory '{SOURCE}' does not exist")

    if not TARGET.is_dir():
        error(f"Target directory '{TARGET}' does not exist")

    result = subprocess.run(rsync_command(dry_run=args.dry_run, delete_source=args.delete))
    if result.returncode != 0:
        error("rsync failure")

    if args.dry_run:
        return

    result = subprocess.run(
        ["find", SOURCE, "-type", "d", "-empty", "-delete"],
    )
    if result.returncode != 0:
        error("failed to remove empty source directories")


if __name__ == "__main__":
    main()
