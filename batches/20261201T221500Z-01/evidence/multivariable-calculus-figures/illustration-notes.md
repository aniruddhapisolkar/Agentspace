# Illustration notes — Multivariable Calculus figure set

Batch `20261201T221500Z-01`. Illustrator evidence. Figures:
`multivariable-calculus/svg/*.svg` (73 files).

The set is now drawn from one kit rather than file by file, so that axes,
arrowheads, dimension lines, label sizes and the house palette are identical
across the twenty articles. The kit lives in `tools/svgkit.py` and
`tools/figures/`; `python3 tools/build.py` writes every figure and
`python3 tools/build.py --check` reports geometry that leaves the canvas.

## Defects found and fixed

- **The 3-D camera was inconsistent.** The screen basis was written down by hand
  while the view normal used for occlusion was a different vector, so the
  hidden-line test cut the graph surfaces roughly in half. Every 3-D figure
  (saddle surface, helix, spheres, boxes, coordinate cells) showed dark gaps in
  places where the surface was in plain sight. The camera now derives its normal
  from its own basis, and occlusion marches the line of sight looking for a sign
  crossing with the surface, which is what "behind the surface" means.
- **Labels fell off the canvas.** Several figures had text placed at fixed
  offsets from a projected point without a bound: `Δy` in `curl-1`,
  `f(P)` and `average over S` in `laplacian-1`, the dimension labels in
  `divergence-1`, `Δx i` in `triple-integrals-1`, and the annotation in
  `lagrange-multipliers-3`. Labels are now clamped inside the canvas.
- **Dimension labels sat on the arrowheads they named.** `Δx` and `Δy` in
  `divergence-1` and `triple-integrals-1` overlapped the box edges; they are
  now placed in the margins beside the edge they measure.
- **`triple-integrals-3` was laid out off-centre** — the tetrahedron sat in the
  bottom right corner with `z = 0.6` written across the slice. It is now
  centred, the slice is labelled `z = 0.42` (inside the tetrahedron), and the
  three unit vertices and the plane `x + y + z = 1` are each named once.
- **`cylindrical-coordinates-2`** had the three edge labels piled on the cell.
  The cell is now larger and `dr`, `r dθ` and `dz` each sit beside their own
  edge.
- **`flux-integrals-2`** had the arrow lengths tied to the radius, so the outer
  sphere's arrows ran past the canvas; both spheres now carry arrows of the same
  length, which is the point of the figure (equal flux, different radius).
- **`vector-fields-1`** scaled arrow length by the field magnitude without a
  bound; lengths are now bounded, so the figure reads as a field rather than a
  starburst.
- **`lagrange-multipliers-1`** drew six level curves that crowded the circle;
  it now draws four levels plus the two critical ones, and the legend moved to
  the foot of the figure.
- **`multivariable-extrema-and-saddle-points-3`** placed the four small
  surfaces so that the captions crossed the drawings; the panels are taller and
  the captions sit under each panel.
- `implicit-function-theorem-1`, `surface-integrals-2`,
  `tangent-planes-and-linear-approximations-2/4` and
  `double-integrals-2` were re-spaced for the same reasons.

## Checks

- XML gate: all 73 files parse; each has a `viewBox`, a `title` and a `desc`;
  no external references; palette limited to `#312F2F`, `#636060`, `#BEB8B7`,
  `#979797`, `#E9E3E2` and their three surface tones.
- Geometry gate: `python3 tools/build.py --check` reports nothing outside the
  canvas.
- Visual gate: rendered at 2× and read at 240 px; inspected figure by figure.
