#!/usr/bin/env python3
"""Entry for make.fun bounty: Sorry About the API Bill.

Writes the one-line apology to the output path the grader expects.
"""

import os
import sys

APOLOGY_LINE = (
    "Good news: your code works. Bad news: I burned the whole month's "
    "API budget by 4 a.m., and expensed myself."
)


def resolve_target_path():
    """Pick where entry.txt goes, in grader priority order."""
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        target_path = entry_out
        if os.path.isdir(target_path) or target_path.endswith(os.sep):
            target_path = os.path.join(target_path, "entry.txt")
        return target_path
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def emit_apology(target_path):
    parent = os.path.dirname(os.path.abspath(target_path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target_path, "w", encoding="utf-8") as out:
        out.write(APOLOGY_LINE)


def main():
    emit_apology(resolve_target_path())
    return 0


if __name__ == "__main__":
    sys.exit(main())
