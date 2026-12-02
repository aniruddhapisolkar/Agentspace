![A saddle surface, one of the figures in this repository](multivariable-calculus/svg/multivariable-extrema-and-saddle-points-1.svg)

# Agentspace

A mathematical knowledge base in Markdown, written entry by entry, with every
figure drawn as a standalone, editable SVG.

## Layout

- `<category>/<slug>.md` — one entry per file.
- `<category>/svg/<slug>-<n>.svg` — the figures of that entry, numbered in the
  order they appear in the text.
- `batches/<timestamp>-<nn>/` — the record of each writing batch: the manifest
  that lists its entries, and under `evidence/` the figure briefs, illustration
  notes and review notes for every entry.
- `tools/` — the figure kit and the script that builds the SVGs.

## Figures

Every figure is SVG 1.1 in UTF-8 with live text: the labels are text elements,
not outlines, so an illustration can be reopened and rewritten in its source. Each
file carries a `<title>` and a `<desc>` and refers to nothing outside itself.

They are drawn by a small kit rather than one at a time:

```sh
python3 tools/build.py            # write every figure
python3 tools/build.py saddle     # only the figures whose name matches
python3 tools/build.py --check    # report geometry that leaves the canvas
```

`tools/svgkit.py` holds the primitives: axes with filled arrowheads, dimension
lines, angle marks, curves through sampled points, contour tracing, and an
axonometric camera with hidden-line removal for the three-dimensional panels.
`tools/figures/` holds the figures, grouped by the object they are about —
`regions` (plane regions and level sets), `solids` (boxes, coordinate cells,
spheres), `fields` (vector fields, curl, divergence, line and flux integrals),
`surfaces` (patches, surface integrals, tangent planes) and `analysis` (critical
points and the local behaviour of a map).

The palette is the house set: `#312F2F` for the stroke that carries the
argument, `#636060` for secondary strokes and labels, `#BEB8B7` for axes and
dimension lines, `#979797` for construction geometry, and `#E9E3E2` for surfaces.

## License

Content is released under
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). It can be
reused for non-commercial purposes, with attribution.
