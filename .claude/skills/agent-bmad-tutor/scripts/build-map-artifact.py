#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""
Prepare the study map for publishing as the learner's own artifact.

The Artifact tool wraps a page in its own <!doctype html><html><head>...<body>
skeleton, so the repo copy's outer wrapper is removed here. The result goes to
the learner's sanctum (or to --out), never to the repo.

Usage:
    python build-map-artifact.py <project-root> [--out <file>] [--source <file>]

--source defaults to <project-root>/study-map/bmad-study-map.html, then to the
copy next to this skill's repo (for a skill installed into another project).

Prints the output path and the map version (MAP_VERSION in the page).
"""

import re
import sys
from pathlib import Path

WRAPPER_LINES = [
    "<!doctype html>",
    '<html lang="en">',
    "<head>",
    '<meta charset="utf-8">',
    '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">',
    "</head>",
    "<body>",
    "</body>",
    "</html>",
]


def main() -> None:
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(1)
    root = Path(args[0]).resolve()
    out = Path(args[args.index("--out") + 1]).resolve() if "--out" in args else None
    if "--source" in args:
        source = Path(args[args.index("--source") + 1]).resolve()
    else:
        source = root / "study-map" / "bmad-study-map.html"
        if not source.exists():
            source = Path(__file__).resolve().parents[4] / "study-map" / "bmad-study-map.html"
    if not source.exists():
        print(f"Map not found at {source}. Copy study-map/bmad-study-map.html from the bmad-tutor repository, or pass --source.")
        sys.exit(1)
    lines = source.read_text(encoding="utf-8").splitlines()
    text = "\n".join(line for line in lines if line.strip() not in WRAPPER_LINES) + "\n"
    match = re.search(r'const MAP_VERSION = "([^"]+)"', text)
    version = match.group(1) if match else "unknown"
    if out is None:
        sanctum = root / "_bmad" / "memory" / "bmad-tutor"
        if not sanctum.exists():
            print("No sanctum yet. Run init-sanctum.py first, or pass --out <file>.")
            sys.exit(1)
        out = sanctum / "map" / "bmad-study-map.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"path: {out}")
    print(f"map_version: {version}")


if __name__ == "__main__":
    main()
