#!/usr/bin/env python3
"""Fail when a pull request adds more than three template names.

Compares `name` in data/templates/*.yml to the `###` headings in the base
README. The introducing commit of the data files has the same names as the
base README, so it is not treated as 115 new entries.

Set BASE_SHA to the pull request base. With no BASE_SHA (a local run), exit 0.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import entries  # noqa: E402

MAX_NEW_ENTRIES = 3


def base_names(sha: str) -> set[str]:
    show = subprocess.run(
        ["git", "-C", str(entries.ROOT), "show", f"{sha}:README.md"],
        check=False,
        capture_output=True,
        text=True,
    )
    if show.returncode != 0:
        sys.stderr.write(show.stderr)
        raise SystemExit(f"could not read README.md at {sha}")
    names = set()
    for line in show.stdout.splitlines():
        if line.startswith("### "):
            names.add(line[4:].strip())
    if not names:
        raise SystemExit(f"README.md at {sha} has no template headings")
    return names


def main() -> int:
    sha = os.environ.get("BASE_SHA", "").strip()
    if not sha:
        print("BASE_SHA is not set; skipping the new-entry cap")
        return 0
    loaded = entries.load_entries()
    problems = entries.validate_entries(loaded)
    if problems:
        for problem in problems:
            print(problem, file=sys.stderr)
        return 1
    current = {entry["name"] for entry in loaded}
    added = sorted(current - base_names(sha))
    print(f"{len(added)} new entr{'y' if len(added) == 1 else 'ies'} compared with {sha[:12]}")
    if len(added) > MAX_NEW_ENTRIES:
        for name in added:
            print(f"  {name}", file=sys.stderr)
        print(
            f"\nA pull request may add at most {MAX_NEW_ENTRIES} new entries. Split this one.",
            file=sys.stderr,
        )
        return 1
    for name in added:
        print(f"  {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
