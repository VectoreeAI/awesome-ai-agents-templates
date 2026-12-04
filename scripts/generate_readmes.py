#!/usr/bin/env python3
"""Build README.md and README.zh.md from data/templates/*.yml.

    python3 scripts/generate_readmes.py          # write both READMEs
    python3 scripts/generate_readmes.py --check  # fail if they are stale
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import entries  # noqa: E402


def main(argv: list[str]) -> int:
    check = "--check" in argv
    loaded = entries.load_entries()
    problems = entries.validate_entries(loaded)
    problems.extend(entries.check_contributing_docs())
    if problems:
        for problem in problems:
            print(problem, file=sys.stderr)
        print(f"\n{len(problems)} problem(s). Not writing READMEs.", file=sys.stderr)
        return 1
    stale = False
    for lang, filename in (("en", "README.md"), ("zh", "README.zh.md")):
        path = entries.ROOT / filename
        rendered = entries.render_readme(loaded, lang)
        current = path.read_text(encoding="utf-8") if path.is_file() else ""
        if current == rendered:
            print(f"{filename}: up to date ({len(loaded)} entries)")
            continue
        if check:
            print(f"{filename} is out of date with data/templates/.", file=sys.stderr)
            stale = True
            continue
        path.write_text(rendered, encoding="utf-8")
        print(f"{filename}: wrote {len(loaded)} entries")
    if stale:
        print(
            "\nRun `python3 scripts/generate_readmes.py` and commit README.md and README.zh.md.",
            file=sys.stderr,
        )
        return 1
    names_en = [
        line[4:]
        for line in entries.render_readme(loaded, "en").splitlines()
        if line.startswith("### ")
    ]
    names_zh = [
        line[4:]
        for line in entries.render_readme(loaded, "zh").splitlines()
        if line.startswith("### ")
    ]
    if names_en != names_zh:
        print("English and Chinese entry order diverged.", file=sys.stderr)
        return 1
    if len(names_en) != len(loaded):
        print(
            f"rendered {len(names_en)} headings from {len(loaded)} data files",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
