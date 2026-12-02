"""Build every SVG figure in the multivariable-calculus set.

Usage:
    python3 tools/build.py            # write all figures
    python3 tools/build.py saddle     # only modules whose name matches
    python3 tools/build.py --check    # report geometry that leaves the canvas

Each figure module exposes `FIGURES`, a dict of slug -> callable returning an
`svgkit.Svg`.  The slug is the file name in `multivariable-calculus/svg/`.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import svgkit  # noqa: E402

OUT = os.path.join(os.path.dirname(HERE), "multivariable-calculus", "svg")

MODULES = [
    "figures.fields",
    "figures.regions",
    "figures.solids",
    "figures.surfaces",
    "figures.analysis",
]


def collect():
    figures = {}
    for name in MODULES:
        try:
            mod = __import__(name, fromlist=["FIGURES"])
        except ImportError as exc:
            print(f"skip {name}: {exc}")
            continue
        for slug, build in mod.FIGURES.items():
            if slug in figures:
                raise SystemExit(f"duplicate figure slug: {slug}")
            figures[slug] = build
    return figures


def main(argv):
    selected = [a for a in argv if not a.startswith("-")]
    check = "--check" in argv
    figures = collect()
    os.makedirs(OUT, exist_ok=True)
    written = 0
    for slug in sorted(figures):
        if selected and not any(s in slug for s in selected):
            continue
        svg = figures[slug]()
        text = svg.render()
        if check:
            problems = svgkit.validate(text, svg.width, svg.height)
            if problems:
                print(f"{slug}: {'; '.join(problems)}")
        with open(os.path.join(OUT, slug + ".svg"), "w", encoding="utf-8") as fh:
            fh.write(text)
        written += 1
        print(f"wrote {slug}.svg ({len(text)} bytes)")
    print(f"{written} figure(s)")


if __name__ == "__main__":
    main(sys.argv[1:])
