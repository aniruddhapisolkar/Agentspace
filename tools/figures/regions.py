"""Figures about plane regions: iterated integrals, changes of variable,
limits and level sets."""

import math

from svgkit import (
    AXIS, FADE, INK, LIGHT, SOFT, Panel, Svg, _linspace, arrow_at, axes2d,
    contour_lines, draw_contours, region_fill, smooth_d,
)

SQ = math.sqrt


def _shape(svg, panel, f, x0, x1, steps=120, **kw):
    svg.smooth([panel(x, f(x)) for x in _linspace(x0, x1, steps)], **kw)


def _band(svg, panel, low, high, x0, x1, steps=90, fill=LIGHT, stroke=INK,
          width=1.2):
    """Fill and outline the region between two curves of x."""
    xs = _linspace(x0, x1, steps)
    top = [panel(x, high(x)) for x in xs]
    bottom = [panel(x, low(x)) for x in reversed(xs)]
    svg.polygon(top + bottom, fill=fill, stroke="none")
    _shape(svg, panel, high, x0, x1, stroke=stroke, width=width)
    _shape(svg, panel, low, x0, x1, stroke=stroke, width=width)


def _tick(svg, panel, x, y, text, dx=0, dy=12, anchor="middle", size=10,
          color=SOFT):
    px, py = panel(x, y)
    svg.text((px + dx, py + dy), text, size=size, fill=color, anchor=anchor)


# --- multiple integrals ----------------------------------------------------


def double_integrals_1():
    svg = Svg(
        300, 252,
        "A rectangle partitioned into subrectangles",
        "The rectangle R from a to b along x and c to d along y is divided by "
        "dashed grid lines into subrectangles. One cell is shaded, with a "
        "sample point and side lengths delta x i and delta y j.",
    )
    p = Panel((46, 16, 226, 178), (-0.25, 4.25), (-0.25, 3.25))
    xa, xb, yc, yd = 0.4, 3.75, 0.45, 2.9
    for x in (1.15, 1.9, 2.65):
        svg.line(p(x, yc), p(x, yd), stroke=AXIS, width=0.8, dash="3 3")
    for y in (1.05, 1.65, 2.25):
        svg.line(p(xa, y), p(xb, y), stroke=AXIS, width=0.8, dash="3 3")
    cx0, cx1, cy0, cy1 = 1.15, 1.9, 1.65, 2.25
    region_fill(svg, p, [(cx0, cy0), (cx1, cy0), (cx1, cy1), (cx0, cy1)])
    svg.polygon([p(xa, yc), p(xb, yc), p(xb, yd), p(xa, yd)], fill="none",
                stroke=INK, width=1.3)
    axes2d(svg, p, (0, 4.2), (0, 3.2), origin=(0, 0))
    for val, name in ((xa, "a"), (xb, "b")):
        svg.line(p(val, 0), p(val, -0.1), stroke=INK, width=0.9)
        _tick(svg, p, val, 0, name, dy=14)
    for val, name in ((yc, "c"), (yd, "d")):
        svg.line(p(0, val), p(-0.1, val), stroke=INK, width=0.9)
        _tick(svg, p, 0, val, name, dx=-10, dy=4, anchor="end")
    svg.dot(p(1.52, 1.78), r=2.2)
    svg.text((p(1.52, 1.78)[0] + 5, p(1.52, 1.78)[1] - 5), "(x*, y*)",
             size=10, fill=INK)
    svg.text((p(2.72, 2.42)[0], p(2.72, 2.42)[1]), "R ij", size=10, fill=SOFT)
    svg.text((p(2.95, 0.16)[0], p(2.95, 0.16)[1]), "R", size=12, fill=SOFT)
    # the two side lengths, both dimensioned outside the cell
    dy = 20
    a1, b1 = p(cx0, cy0), p(cx1, cy0)
    svg.line((a1[0], a1[1] + 4), (a1[0], a1[1] + dy + 4), stroke=FADE, width=0.7)
    svg.line((b1[0], b1[1] + 4), (b1[0], b1[1] + dy + 4), stroke=FADE, width=0.7)
    svg.dim(a1, b1, "Δx i", offset=dy, side=1, tick=4, text_shift=3)
    a2, b2 = p(cx0, cy0), p(cx0, cy1)
    svg.line((a2[0] - 4, a2[1]), (a2[0] - 18, a2[1]), stroke=FADE, width=0.7)
    svg.line((b2[0] - 4, b2[1]), (b2[0] - 18, b2[1]), stroke=FADE, width=0.7)
    svg.dim(a2, b2, "Δy j", offset=14, side=-1, tick=4, text_shift=3)
    return svg


def double_integrals_2():
    svg = Svg(
        318, 200,
        "Type I and type II plane regions",
        "The same lens-shaped region described in two ways. In panel (a) it is "
        "swept by vertical segments between y = g1(x) and y = g2(x); in panel "
        "(b) by horizontal segments between x = h1(y) and x = h2(y).",
    )
    lims = (-0.12, 1.22)
    for rect, mode, tag in (((28, 24, 124, 124), "v", "(a)"),
                            ((190, 24, 124, 124), "h", "(b)")):
        p = Panel(rect, lims, lims, equal=True)
        region_fill(svg, p, [(x, x * x) for x in _linspace(0, 1, 60)]
                    + [(x, SQ(x)) for x in _linspace(1, 0, 60)])
        _shape(svg, p, lambda t: t * t, 0, 1, stroke=INK, width=1.3)
        _shape(svg, p, SQ, 0, 1, stroke=INK, width=1.3)
        svg.line(p(0.02, 0.02), p(1.12, 1.12), stroke=FADE, width=0.8, dash="2 3")
        axes2d(svg, p, (0, 1.18), (0, 1.18), origin=(0, 0), size=10)
        if mode == "v":
            x = 0.62
            lo, hi = x * x, SQ(x)
            svg.line(p(x, lo), p(x, hi), stroke=SOFT, width=1.1)
            svg.arrow(p(x, lo), p(x, lo - 0.13), stroke=SOFT, width=1.1, size=7)
            svg.arrow(p(x, hi), p(x, hi + 0.1), stroke=SOFT, width=1.1, size=7)
            svg.text((p(x, 0)[0] - 16, p(x, 0)[1] + 13), "x", size=10, fill=SOFT)
            svg.text((p(-0.02, 0.28)[0] - 4, p(-0.02, 0.28)[1] + 30),
                     "y = g₂(x)", size=9, fill=SOFT, anchor="end")
            svg.text((p(0.34, 0.12)[0] - 6, p(0.34, 0.12)[1] - 4),
                     "y = g₁(x)", size=9, fill=SOFT, anchor="end")
        else:
            y = 0.62
            lo, hi = y * y, SQ(y)
            svg.line(p(lo, y), p(hi, y), stroke=SOFT, width=1.1)
            svg.arrow(p(lo, y), p(lo - 0.13, y), stroke=SOFT, width=1.1, size=7)
            svg.arrow(p(hi, y), p(hi + 0.12, y), stroke=SOFT, width=1.1, size=7)
            svg.text((p(0.03, y)[0] + 2, p(0.03, y)[1] - 6), "y", size=10, fill=SOFT)
            svg.text((p(0.16, 0.86)[0] + 2, p(0.16, 0.86)[1] - 6),
                     "x = h₂(y)", size=9, fill=SOFT)
            svg.text((p(0.60, 0.16)[0] - 4, p(0.60, 0.16)[1] + 14),
                     "x = h₁(y)", size=9, fill=SOFT, anchor="end")
        svg.text((rect[0], rect[1] - 11), tag, size=10, fill=INK)
    return svg


def double_integrals_3():
    svg = Svg(
        276, 236,
        "Reversing the order of integration over a triangle",
        "The unit square with the line y = x. The triangle above the diagonal "
        "is the region D, and a horizontal strip at height y runs from x = 0 "
        "to the diagonal.",
    )
    p = Panel((48, 30, 186, 160), (-0.12, 1.16), (-0.12, 1.16), equal=True)
    region_fill(svg, p, [(0, 0), (0, 1), (1, 1)])
    svg.line(p(0, 0), p(1.1, 1.1), stroke=INK, width=1.2)
    svg.line(p(0, 1), p(1.1, 1), stroke=INK, width=1.2)
    svg.line(p(0, 0), p(0, 1.1), stroke=INK, width=1.2)
    axes2d(svg, p, (0, 1.14), (0, 1.14), origin=(0, 0), size=10)
    y = 0.63
    svg.line(p(0, y), p(y, y), stroke=FADE, width=1.6)
    svg.arrow(p(y, y), p(y - 0.1, y), stroke=FADE, width=1.6, size=6.5)
    svg.text((p(0.3, y)[0], p(0.3, y)[1] - 6), "y", size=10, fill=SOFT,
             anchor="middle")
    svg.text((p(0.52, 0.5)[0] - 4, p(0.52, 0.5)[1] + 14), "y = x", size=10,
             fill=SOFT)
    svg.text((p(0.28, 0.86)[0], p(0.28, 0.86)[1]), "D", size=13, fill=INK)
    _tick(svg, p, 1, 0, "1", dy=14)
    _tick(svg, p, 0, 1, "1", dx=-10, dy=4, anchor="end")
    return svg


def fubinis_theorem_2():
    svg = Svg(
        292, 244,
        "Inner and outer limits for a type I region",
        "A region between the lower curve phi1 of x and the upper curve phi2 of "
        "x. A representative vertical segment runs from phi1 to phi2: these are "
        "the inner limits, while the outer integral runs from a to b.",
    )
    p = Panel((50, 20, 196, 172), (-0.2, 2.3), (-0.2, 2.15))
    low = lambda x: 0.3 + 0.52 * x
    high = lambda x: 1.86 - 0.62 * (x - 0.55) ** 2
    _band(svg, p, low, high, 0.1, 1.95)
    axes2d(svg, p, (0, 2.22), (0, 2.06), origin=(0, 0))
    x = 1.42
    svg.line(p(x, low(x)), p(x, high(x)), stroke=SOFT, width=1.1)
    svg.arrow(p(x, low(x)), p(x, low(x) - 0.16), stroke=SOFT, width=1.1, size=7)
    svg.arrow(p(x, high(x)), p(x, high(x) + 0.12), stroke=SOFT, width=1.1, size=7)
    svg.text((p(x, low(x) / 2 + 0.15)[0] + 6, p(x, low(x) / 2)[1]), "φ₁(x)",
             size=10, fill=SOFT)
    svg.text((p(1.05, high(1.05))[0] + 4, p(1.05, high(1.05))[1] - 6),
             "φ₂(x)", size=10, fill=SOFT)
    for x0, name in ((0.1, "a"), (1.95, "b")):
        svg.line(p(x0, 0), p(x0, -0.1), stroke=INK, width=0.9)
        _tick(svg, p, x0, 0, name, dy=14)
    svg.text((p(x, 0)[0], p(x, 0)[1] + 15), "x", size=10, fill=SOFT,
             anchor="middle")
    return svg


def fubinis_theorem_3():
    svg = Svg(
        276, 240,
        "Reversing the order over a parabolic region",
        "The unit square with the parabola y = x squared. The region above the "
        "parabola and below y = 1 is swept by horizontal strips running from "
        "x = 0 to the parabola.",
    )
    p = Panel((48, 26, 188, 166), (-0.12, 1.16), (-0.12, 1.16), equal=True)
    region_fill(svg, p, [(x, x * x) for x in _linspace(0, 1, 60)]
                + [(1, 1), (0, 1)])
    _shape(svg, p, lambda t: t * t, 0, 1, stroke=INK, width=1.3)
    svg.line(p(0, 1), p(1.06, 1), stroke=INK, width=1.2)
    svg.line(p(0, 0), p(0, 1.06), stroke=INK, width=1.2)
    axes2d(svg, p, (0, 1.14), (0, 1.14), origin=(0, 0), size=10)
    y = 0.62
    svg.line(p(0, y), p(SQ(y), y), stroke=FADE, width=1.6)
    svg.arrow(p(SQ(y), y), p(SQ(y) - 0.09, y), stroke=FADE, width=1.6, size=6.5)
    svg.text((p(0.26, y)[0], p(0.26, y)[1] - 6), "y", size=10, fill=SOFT,
             anchor="middle")
    svg.text((p(0.86, 0.62)[0], p(0.86, 0.62)[1]), "x = √y", size=10, fill=SOFT)
    svg.text((p(0.30, 0.86)[0], p(0.30, 0.86)[1]), "D", size=13, fill=INK)
    _tick(svg, p, 1, 0, "1", dy=14)
    _tick(svg, p, 0, 1, "1", dx=-10, dy=4, anchor="end")
    return svg


# --- change of variables ---------------------------------------------------


def change_of_variables_1():
    svg = Svg(
        290, 250,
        "The polar area element",
        "Two rays at angles theta and theta plus d theta and two circular arcs "
        "of radii r and r plus d r bound a curvilinear cell whose area is "
        "approximately r dr d theta.",
    )
    p = Panel((44, 18, 216, 196), (-0.35, 2.5), (-0.35, 2.3), equal=True)
    r0, dr = 1.15, 0.42
    t0, t1 = 16.0, 40.0
    cell = ([(r0 * math.cos(math.radians(t0 + (t1 - t0) * i / 30)),
              r0 * math.sin(math.radians(t0 + (t1 - t0) * i / 30))) for i in range(31)]
            + [((r0 + dr) * math.cos(math.radians(t1 - (t1 - t0) * i / 30)),
                (r0 + dr) * math.sin(math.radians(t1 - (t1 - t0) * i / 30)))
               for i in range(31)])
    region_fill(svg, p, cell)
    for radius in (r0, r0 + dr):
        pts = [(radius * math.cos(math.radians(t0 + (t1 - t0) * i / 24)),
                radius * math.sin(math.radians(t0 + (t1 - t0) * i / 24)))
               for i in range(25)]
        svg.smooth([p(*q) for q in pts], stroke=INK, width=1.1)
    for ang in (t0, t1):
        a = math.radians(ang)
        svg.line(p(0, 0), p((r0 + dr + 0.25) * math.cos(a),
                            (r0 + dr + 0.25) * math.sin(a)),
                 stroke=INK, width=1.1)
    axes2d(svg, p, (0, 2.4), (0, 2.2), origin=(0, 0))
    mid = math.radians((t0 + t1) / 2)
    low = math.radians(t0)
    hi = math.radians(t1)
    svg.angle(p(0, 0), 34, 0, t1, "θ", label_radius=48, size=11)
    # r, along the lower ray
    rp = p(0.58 * r0 * math.cos(low), 0.58 * r0 * math.sin(low))
    svg.text((rp[0] + 1, rp[1] - 7), "r", size=11, fill=SOFT, anchor="middle")
    # dr, along the same ray between the two arcs
    dp = p((r0 + dr / 2) * math.cos(low), (r0 + dr / 2) * math.sin(low))
    svg.text((dp[0] + 3, dp[1] + 12), "dr", size=10, fill=SOFT)
    # r dθ, outside the outer arc
    ap = p((r0 + dr + 0.16) * math.cos(mid), (r0 + dr + 0.16) * math.sin(mid))
    svg.text((ap[0] + 4, ap[1] - 4), "r dθ", size=10, fill=SOFT)
    return svg


def change_of_variables_2():
    svg = Svg(
        322, 208,
        "A linear map of the unit square",
        "The unit square T in the uv-plane on the left is carried by Phi of u, "
        "v equal to u plus v, u minus v to the square S with vertices (0,0), "
        "(1,1), (2,0) and (1,-1) on the right.",
    )
    left = Panel((30, 22, 116, 146), (-0.35, 1.55), (-0.35, 1.55), equal=True)
    region_fill(svg, left, [(0, 0), (1, 0), (1, 1), (0, 1)], fill=LIGHT)
    for t in (0.25, 0.5, 0.75):
        svg.line(left(t, 0), left(t, 1), stroke=AXIS, width=0.7, dash="2 3")
        svg.line(left(0, t), left(1, t), stroke=AXIS, width=0.7, dash="2 3")
    svg.polygon([left(0, 0), left(1, 0), left(1, 1), left(0, 1)], fill="none",
                stroke=INK, width=1.3)
    axes2d(svg, left, (0, 1.5), (0, 1.5), origin=(0, 0), size=10,
           labels=("u", "v"))
    svg.arrow(left(0, 0), left(0.94, 0), stroke=SOFT, width=1.1, size=7)
    svg.arrow(left(0, 0), left(0, 0.94), stroke=SOFT, width=1.1, size=7)
    svg.text((left(0.5, -0.02)[0], left(0.5, 0)[1] + 15), "e₁", size=10,
             fill=SOFT, anchor="middle")
    svg.text((left(0.03, 0.52)[0] - 9, left(0, 0.52)[1]), "e₂", size=10,
             fill=SOFT, anchor="end")
    svg.text((left(0.24, 0.24)[0] - 3, left(0.24, 0.24)[1] - 5), "T", size=11,
             fill=INK)

    right = Panel((186, 22, 126, 146), (-0.45, 2.5), (-1.45, 1.45), equal=True)
    region_fill(svg, right, [(0, 0), (1, 1), (2, 0), (1, -1)])
    for t in (0.25, 0.5, 0.75):
        svg.line(right(t, t), right(t + 1, t - 1), stroke=AXIS, width=0.7,
                 dash="2 3")
        svg.line(right(t, -t), right(t + 1, 1 - t), stroke=AXIS, width=0.7,
                 dash="2 3")
    svg.polygon([right(0, 0), right(1, 1), right(2, 0), right(1, -1)],
                fill="none", stroke=INK, width=1.3)
    axes2d(svg, right, (0, 2.45), (0, 1.4), origin=(0, 0), size=10)
    svg.line(right(0, -1.4), right(0, 0), stroke=AXIS, width=1.0)
    svg.arrow(right(0, 0), right(1, 1), stroke=SOFT, width=1.2, size=7.5)
    svg.arrow(right(0, 0), right(1, -1), stroke=SOFT, width=1.2, size=7.5)
    svg.text((right(1.06, 1.1)[0], right(1.06, 1.1)[1]), "Φ(e₁)", size=10,
             fill=SOFT)
    svg.text((right(1.06, -1.14)[0], right(1.06, -1.14)[1] + 4), "Φ(e₂)",
             size=10, fill=SOFT)
    svg.text((right(1.62, 0.1)[0], right(1.62, 0.1)[1]), "S", size=11, fill=INK)
    return svg


def change_of_variables_3():
    svg = Svg(
        322, 200,
        "The unit disc mapped to an ellipse",
        "The unit disc in the uv-plane on the left is stretched by factors a and "
        "b to the ellipse on the right. Radial lines and circles map to radial "
        "lines and similar ellipses.",
    )
    left = Panel((26, 26, 118, 118), (-1.25, 1.25), (-1.25, 1.25), equal=True)
    axes2d(svg, left, (0, 1.2), (0, 1.2), origin=(0, 0), size=10,
           labels=("u", "v"))
    svg.circle(left(0, 0), left.sx * 1.0, stroke=INK, width=1.3)
    for radius in (0.4, 0.72):
        svg.circle(left(0, 0), left.sx * radius, stroke=AXIS, width=0.8)
    for ang in (28, 96, 152, 208, 304):
        a = math.radians(ang)
        svg.line(left(0, 0), left(math.cos(a), math.sin(a)), stroke=FADE,
                 width=0.9, dash="3 3")

    right = Panel((186, 26, 118, 118), (-2.0, 2.0), (-1.25, 1.25), equal=True)
    svg.arrow(right(0, 0), right(1.9, 0), stroke=AXIS, width=1.0, size=8)
    svg.arrow(right(0, 0), right(0, 1.16), stroke=AXIS, width=1.0, size=8)
    svg.text((right(1.9, 0)[0] + 4, right(0, 0)[1] + 12), "x", size=10,
             fill=AXIS, anchor="middle")
    a, b = 1.7, 0.82
    svg.raw(f'<ellipse cx="{right(0,0)[0]:.2f}" cy="{right(0,0)[1]:.2f}" '
            f'rx="{right.sx * a:.2f}" ry="{right.sy * b:.2f}" fill="none" '
            f'stroke="{INK}" stroke-width="1.3"/>')
    for k in (0.4, 0.72):
        svg.raw(f'<ellipse cx="{right(0,0)[0]:.2f}" cy="{right(0,0)[1]:.2f}" '
                f'rx="{right.sx * a * k:.2f}" ry="{right.sy * b * k:.2f}" '
                f'fill="none" stroke="{AXIS}" stroke-width="0.8"/>')
    for ang in (28, 96, 152, 208, 304):
        t = math.radians(ang)
        svg.line(right(0, 0), right(a * math.cos(t), b * math.sin(t)),
                 stroke=FADE, width=0.9, dash="3 3")
    svg.text((right(0, 0)[0] + right.sx * a - 6, right(0, 0)[1] + 15), "a",
             size=10, fill=SOFT, anchor="middle")
    svg.text((right(0, 0)[0] - 7, right(0, 0)[1] - right.sy * b + 2), "b",
             size=10, fill=SOFT, anchor="end")
    return svg


# --- limits ----------------------------------------------------------------


def limits_1():
    svg = Svg(
        322, 196,
        "Two paths to the origin with different limits",
        "Left: paths to the origin along the x-axis and along y = x. Right: the "
        "restricted values, 0 along the x-axis and 1/2 along y = x.",
    )
    left = Panel((26, 20, 118, 132), (-1.05, 1.35), (-1.05, 1.35), equal=True)
    axes2d(svg, left, (0, 1.3), (0, 1.3), origin=(0, 0), size=10)
    svg.line(left(-1.0, 0), left(1.3, 0), stroke=AXIS, width=0.9)
    svg.line(left(0, -1.0), left(0, 1.3), stroke=AXIS, width=0.9)
    svg.arrow(left(1.05, 0), left(0.12, 0), stroke=INK, width=1.3, size=8)
    svg.arrow(left(1.0, 1.0), left(0.09, 0.09), stroke=SOFT, width=1.3, size=8)
    svg.ring(left(0, 0), r=2.6, fill="#FFFFFF", stroke=INK, width=1.1)
    svg.text((left(0.62, 0)[0], left(0.62, 0)[1] - 7), "y = 0", size=10, fill=INK)
    svg.text((left(0.78, 0.78)[0], left(0.78, 0.78)[1] - 6), "y = x", size=10,
             fill=SOFT)

    right = Panel((196, 24, 108, 126), (-0.45, 1.35), (-0.16, 0.72))
    svg.arrow((right(0, -0.14)[0], right(0, -0.14)[1]),
              (right(0, 0.70)[0], right(0, 0.70)[1]),
              stroke=AXIS, width=1.0, size=8)
    svg.line((right(0, 0)[0], right(0, 0)[1]), (right(1.3, 0)[0], right(1.3, 0)[1]),
             stroke=AXIS, width=0.9)
    for value, name, color, tag in ((0.0, "0", INK, "y = 0"),
                                    (0.5, "½", SOFT, "y = x")):
        svg.line((right(0.02, value)[0], right(0, value)[1]),
                 (right(1.2, value)[0], right(1.2, value)[1]),
                 stroke=color, width=1.2, dash=None if value == 0 else "4 3")
        svg.text((right(0, value)[0] - 6, right(0, value)[1] + 4), name,
                 size=10, fill=color, anchor="end")
        svg.text((right(1.2, value)[0] + 6, right(0, value)[1] + 4), tag,
                 size=9, fill=color)
    svg.text((right(0, 0.70)[0] - 8, right(0, 0.70)[1]), "value", size=9,
             fill=SOFT, anchor="end")
    return svg


def limits_2():
    svg = Svg(
        320, 200,
        "The epsilon-delta condition for a limit",
        "Left: a punctured delta-disc around x0 in the domain. Right: every "
        "value taken in that disc lies in the epsilon-band around L.",
    )
    left = Panel((26, 18, 122, 140), (-1.35, 1.35), (-1.35, 1.35), equal=True)
    axes2d(svg, left, (0, 1.3), (0, 1.3), origin=(0, 0), size=10)
    svg.circle(left(0.18, 0.1), left.sx * 0.92, fill=LIGHT, stroke=INK, width=1.2)
    svg.ring(left(0.18, 0.1), r=2.8, fill="#FFFFFF", stroke=INK, width=1.1)
    svg.line(left(0.18, 0.1), left(0.18 + 0.92, 0.1), stroke=SOFT, width=0.9)
    svg.text((left(0.18 + 0.46, 0.1)[0], left(0.18 + 0.46, 0.1)[1] - 6), "δ",
             size=11, fill=SOFT, anchor="middle")
    svg.text((left(0.18, 0.1)[0] + 6, left(0.18, 0.1)[1] + 14), "x₀", size=10,
             fill=INK)

    right = Panel((192, 22, 108, 130), (-0.5, 1.5), (-1.1, 1.1))
    axis_x = right(0, 0)[0]
    top, bottom = right(0, 1.0)[1], right(0, -1.0)[1]
    svg.arrow((axis_x, bottom), (axis_x, top), stroke=AXIS, width=1.0, size=8)
    band_top = right(0, 0.52)[1]
    band_bottom = right(0, -0.52)[1]
    svg.raw(f'<rect x="{axis_x - 20:.2f}" y="{band_top:.2f}" width="40" '
            f'height="{band_bottom - band_top:.2f}" fill="{LIGHT}"/>')
    svg.polygon([(axis_x - 20, band_top), (axis_x + 20, band_top),
                 (axis_x + 20, band_bottom), (axis_x - 20, band_bottom)],
                fill="none", stroke=AXIS, width=0.8)
    svg.line((axis_x - 26, band_top), (axis_x + 30, band_top), stroke=INK,
             width=0.9, dash="4 3")
    svg.line((axis_x - 26, band_bottom), (axis_x + 30, band_bottom), stroke=INK,
             width=0.9, dash="4 3")
    svg.dot((axis_x, right(0, 0)[1]), r=2.8)
    svg.text((axis_x + 34, right(0, 0)[1] + 4), "L", size=11, fill=INK)
    svg.text((axis_x + 34, band_top + 4), "L + ε", size=9, fill=SOFT)
    svg.text((axis_x + 34, band_bottom + 4), "L − ε", size=9, fill=SOFT)
    for t in (-0.34, -0.1, 0.16, 0.4):
        svg.dot((axis_x + 5, right(0, t)[1]), r=2.0, fill=SOFT)
    svg.text((axis_x - 6, top - 6), "values of f", size=9, fill=SOFT,
             anchor="middle")
    return svg


def limits_3():
    svg = Svg(
        320, 268,
        "A ridge above the parabola defeats every line",
        "Contour map of z = x y squared over x squared plus y to the fourth. "
        "The level curves are parabolas x = k y squared; the tallest, x = y "
        "squared, carries the value 1/2. Every straight line through the origin "
        "stays near the level 0.",
    )
    p = Panel((44, 18, 232, 196), (-1.35, 1.35), (-1.55, 1.55), equal=True)
    svg.line(p(-1.3, 0), p(1.3, 0), stroke=AXIS, width=1.0)
    svg.line(p(0, -1.5), p(0, 1.5), stroke=AXIS, width=1.0)
    for k in (0.22, 0.5, 1.0, 2.2, 4.5):
        for sign in (1, -1):
            pts = []
            for y in _linspace(-1.5, 1.5, 80):
                x = sign * k * y * y
                if abs(x) <= 1.3:
                    pts.append(p(x, y))
            if len(pts) > 2:
                svg.polyline(pts, stroke=INK if k == 1.0 else AXIS,
                             width=1.5 if k == 1.0 else 0.85)
    svg.line(p(0, 0), p(1.3, 0), stroke=INK, width=1.5)
    svg.text((p(0.62, 0)[0], p(0.62, 0)[1] + 15), "0", size=10, fill=SOFT,
             anchor="middle")
    svg.text((p(0.86, 1.02)[0], p(0.86, 1.02)[1]), "1/2", size=10, fill=INK)
    svg.text((p(-1.02, 0.94)[0], p(-1.02, 0.94)[1]), "1/2", size=10, fill=INK)
    svg.text((p(0.42, -1.24)[0], p(0.42, -1.24)[1]), "x = y²", size=10, fill=INK)
    y0 = 0.62
    svg.line(p(-1.28, y0), p(1.28, y0), stroke=FADE, width=0.9, dash="4 3")
    svg.dot(p(y0 * y0, y0), r=2.4)
    svg.text((p(1.0, y0)[0], p(1.0, y0)[1] - 6), "y = 0.6", size=10, fill=SOFT)
    svg.ring(p(0, 0), r=2.4, fill="#FFFFFF", stroke=INK, width=1.0)
    return svg


# --- level sets of quadratics and cubics -----------------------------------


def _quad_panel(svg, rect, f, levels, arrows, tag, note):
    p = Panel(rect, (-1.15, 1.15), (-1.15, 1.15), equal=True)
    svg.line(p(-1.1, 0), p(1.1, 0), stroke=AXIS, width=0.9)
    svg.line(p(0, -1.1), p(0, 1.1), stroke=AXIS, width=0.9)
    draw_contours(svg, p, f, (-1.12, 1.12), (-1.12, 1.12), levels,
                  stroke=INK, width=1.0, nx=70, ny=70)
    for base, vec in arrows:
        arrow_at(svg, p(*base), (vec[0], -vec[1]), stroke=SOFT, width=1.0, size=7)
    svg.dot(p(0, 0), r=2.4)
    svg.text((rect[0], rect[1] - 9), tag, size=10, fill=INK)
    svg.text((rect[0] + rect[2] / 2, rect[1] + rect[3] + 22), note, size=10,
             fill=SOFT, anchor="middle")
    return p


def multivariable_taylor_expansions_3():
    svg = Svg(
        320, 152,
        "Three quadratic forms at a critical point",
        "Level curves of x squared plus y squared, minus x squared minus y "
        "squared and x squared minus y squared, each with the origin marked and "
        "arrows in the direction of increase.",
    )
    r = [0.28, 0.54, 0.80]
    _quad_panel(svg, (22, 16, 88, 88), lambda x, y: x * x + y * y, r,
                [((0.35, 0), (0.2, 0)), ((0, 0.35), (0, 0.2)),
                 ((-0.35, 0), (-0.2, 0)), ((0, -0.35), (0, -0.2))],
                "(a)", "minimum")
    _quad_panel(svg, (118, 16, 88, 88), lambda x, y: -(x * x + y * y),
                [-v for v in r],
                [((0.35, 0), (-0.2, 0)), ((0, 0.35), (0, -0.2)),
                 ((-0.35, 0), (0.2, 0)), ((0, -0.35), (0, 0.2))],
                "(b)", "maximum")
    _quad_panel(svg, (214, 16, 88, 88), lambda x, y: x * x - y * y,
                [-0.62, -0.3, -0.1, 0.1, 0.3, 0.62],
                [((0.45, 0), (0.2, 0)), ((0, 0.45), (0, 0.2)),
                 ((-0.45, 0), (-0.2, 0)), ((0, -0.45), (0, -0.2))],
                "(c)", "saddle")
    for ang in (45, -45):
        a = math.radians(ang)
        p = Panel((214, 16, 88, 88), (-1.15, 1.15), (-1.15, 1.15), equal=True)
        svg.line(p(-0.95 * math.cos(a), -0.95 * math.sin(a)),
                 p(0.95 * math.cos(a), 0.95 * math.sin(a)),
                 stroke=FADE, width=0.8, dash="3 3")
    return svg


def multivariable_extrema_and_saddle_points_2():
    svg = Svg(
        296, 268,
        "Contours of x cubed plus y cubed minus 3 x y",
        "Level curves of f(x,y) = x cubed plus y cubed minus 3 x y. The curve "
        "f = 0 crosses itself at the saddle point (0,0), while the closed curves "
        "surround the local minimum at (1,1).",
    )
    p = Panel((40, 16, 216, 196), (-2.1, 2.4), (-2.1, 2.4), equal=True)
    f = lambda x, y: x ** 3 + y ** 3 - 3 * x * y
    svg.line(p(-2.0, 0), p(2.3, 0), stroke=AXIS, width=1.0)
    svg.line(p(0, -2.0), p(0, 2.3), stroke=AXIS, width=1.0)
    for level in (-3.2, -2.2, -1.4, -0.7, 0.0, 0.7, 1.6, 3.0, 5.0):
        for line in contour_lines(f, (-2.05, 2.35), (-2.05, 2.35), level,
                                  nx=180, ny=180, tolerance=0.004 * 4.4):
            svg.polyline([p(x, y) for x, y in line],
                         stroke=INK if level == 0.0 else AXIS,
                         width=1.3 if level == 0.0 else 0.85)
    svg.ring(p(0, 0), r=2.6, fill="#FFFFFF", stroke=INK, width=1.1)
    svg.text((p(0, 0)[0] + 6, p(0, 0)[1] + 14), "saddle", size=10, fill=SOFT)
    svg.dot(p(1, 1), r=2.6)
    svg.text((p(1, 1)[0] + 6, p(1, 1)[1] + 14), "minimum", size=10, fill=SOFT)
    svg.text((p(1.6, 1.0)[0], p(1.6, 1.0)[1]), "f = 0", size=10, fill=INK)
    return svg


def implicit_function_theorem_3():
    svg = Svg(
        320, 150,
        "Three ways the implicit equation can fail to define a function",
        "At the origin the derivative Fy vanishes in all three cases: an "
        "isolated point for x squared plus y squared, two crossing lines for "
        "x squared minus y squared, and a cusp for x squared minus y cubed.",
    )
    for rect, tag, note in (((22, 18, 86, 86), "(a)", "isolated point"),
                            ((118, 18, 86, 86), "(b)", "two crossing lines"),
                            ((214, 18, 86, 86), "(c)", "a cusp")):
        p = Panel(rect, (-1.15, 1.15), (-1.15, 1.15), equal=True)
        svg.line(p(-1.1, 0), p(1.1, 0), stroke=AXIS, width=0.9)
        svg.line(p(0, -1.1), p(0, 1.1), stroke=AXIS, width=0.9)
        svg.text((rect[0] + rect[2] / 2, rect[1] + rect[3] + 22), note, size=10,
                 fill=SOFT, anchor="middle")
        svg.text((rect[0], rect[1] - 9), tag, size=10, fill=INK)
    pa = Panel((22, 18, 86, 86), (-1.15, 1.15), (-1.15, 1.15), equal=True)
    svg.dot(pa(0, 0), r=3.0)
    pb = Panel((118, 18, 86, 86), (-1.15, 1.15), (-1.15, 1.15), equal=True)
    for s in (1, -1):
        svg.line(pb(-0.98, -0.98 * s), pb(0.98, 0.98 * s), stroke=INK, width=1.3)
    svg.dot(pb(0, 0), r=2.4)
    pc = Panel((214, 18, 86, 86), (-1.15, 1.15), (-1.15, 1.15), equal=True)
    pts = [pc(x, abs(x) ** (2.0 / 3.0)) for x in _linspace(-0.98, 0.98, 120)]
    svg.smooth(pts, stroke=INK, width=1.3)
    svg.dot(pc(0, 0), r=2.4)
    return svg


def laplacian_2():
    svg = Svg(
        318, 190,
        "A harmonic saddle surface and a nonharmonic bowl",
        "Left: the saddle f = x squared minus y squared, whose principal "
        "curvatures cancel, with level hyperbolas and Laplacian zero. Right: the "
        "bowl g = x squared plus y squared, with circular level curves and "
        "Laplacian four.",
    )
    left = Panel((26, 18, 120, 120), (-1.15, 1.15), (-1.15, 1.15), equal=True)
    svg.line(left(-1.1, 0), left(1.1, 0), stroke=AXIS, width=0.9)
    svg.line(left(0, -1.1), left(0, 1.1), stroke=AXIS, width=0.9)
    draw_contours(svg, left, lambda x, y: x * x - y * y, (-1.12, 1.12),
                  (-1.12, 1.12), [-0.8, -0.45, -0.15, 0.15, 0.45, 0.8],
                  stroke=INK, width=1.0, nx=70, ny=70)
    svg.text((26, 10), "(a)  Δf = 0", size=10, fill=INK)
    svg.text((86, 158), "hyperbolic level curves", size=10, fill=SOFT,
             anchor="middle")

    right = Panel((186, 18, 120, 120), (-1.15, 1.15), (-1.15, 1.15), equal=True)
    svg.line(right(-1.1, 0), right(1.1, 0), stroke=AXIS, width=0.9)
    svg.line(right(0, -1.1), right(0, 1.1), stroke=AXIS, width=0.9)
    for radius in (0.3, 0.55, 0.8, 1.02):
        svg.circle(right(0, 0), right.sx * radius, stroke=INK, width=1.0)
    svg.dot(right(0, 0), r=2.4)
    svg.text((186, 10), "(b)  Δg = 4", size=10, fill=INK)
    svg.text((246, 158), "circular level curves", size=10, fill=SOFT,
             anchor="middle")
    return svg


# --- curves, tangents and error -------------------------------------------


def inverse_function_theorem_2():
    svg = Svg(
        318, 196,
        "A graph and its inverse reflected in the line y = x",
        "Left: y = x squared and its inverse y = the square root of x at (1,1), "
        "with tangent slopes 2 and 1/2. Right: y = x cubed and its inverse, "
        "with a horizontal tangent at the origin turning into a vertical one.",
    )
    left = Panel((24, 22, 124, 124), (-0.2, 1.75), (-0.2, 1.75), equal=True)
    svg.line(left(-0.15, -0.15), left(1.7, 1.7), stroke=FADE, width=0.8, dash="3 3")
    axes2d(svg, left, (0, 1.7), (0, 1.7), origin=(0, 0), size=10)
    _shape(svg, left, lambda t: t * t, 0, 1.42, stroke=INK, width=1.3)
    _shape(svg, left, SQ, 0, 1.72, stroke=INK, width=1.3)
    svg.line(left(0.55, 1.0 - 0.9), left(1.45, 1.0 + 1.8 * 0.45), stroke=SOFT,
             width=0.9, dash="4 3")
    svg.line(left(0.55, 0.55 * 0.5), left(1.45, 0.5 + 0.5 * 0.45), stroke=SOFT,
             width=0.9, dash="4 3")
    svg.dot(left(1, 1), r=2.4)
    svg.text((left(1, 1)[0] + 5, left(1, 1)[1] - 5), "(1,1)", size=9, fill=SOFT)
    svg.text((left(1.32, 1.6)[0], left(1.32, 1.6)[1]), "slope 2", size=9,
             fill=SOFT)
    svg.text((left(0.1, 0.52)[0], left(0.1, 0.52)[1]), "slope ½", size=9,
             fill=SOFT)

    right = Panel((184, 22, 124, 124), (-1.5, 1.5), (-1.5, 1.5), equal=True)
    svg.line(right(-1.4, -1.4), right(1.4, 1.4), stroke=FADE, width=0.8,
             dash="3 3")
    axes2d(svg, right, (0, 1.45), (0, 1.45), origin=(0, 0), size=10)
    svg.line(right(-1.45, 0), right(0, 0), stroke=AXIS, width=1.0)
    svg.line(right(0, -1.45), right(0, 0), stroke=AXIS, width=1.0)
    _shape(svg, right, lambda t: t ** 3, -1.1, 1.1, stroke=INK, width=1.3)
    _shape(svg, right, lambda t: math.copysign(abs(t) ** (1 / 3), t), -1.28, 1.28,
           stroke=INK, width=1.3)
    svg.dot(right(0, 0), r=2.4)
    svg.text((right(0.62, 1.2)[0], right(0.62, 1.2)[1]), "y = x³", size=9,
             fill=SOFT)
    svg.text((right(1.02, 0.55)[0], right(1.02, 0.55)[1]), "y = ∛x", size=9,
             fill=SOFT)
    svg.text((right(0, 0)[0] + 7, right(0, 0)[1] + 13), "horizontal → vertical",
             size=9, fill=SOFT)
    return svg


def inverse_function_theorem_3():
    svg = Svg(
        318, 196,
        "Polar coordinates: a local inverse that repeats globally",
        "Left: the rectangle 0.5 to 1.5 in r and minus pi over 2 to pi over 2 in "
        "theta. Right: its image, the right half-annulus. The Jacobian "
        "determinant is r, so the map is locally invertible for r > 0.",
    )
    left = Panel((30, 20, 100, 140), (-0.35, 2.6), (-2.1, 2.1))
    axes2d(svg, left, (0, 2.5), (0, 2.0), origin=(0, 0), size=10,
           labels=("r", "θ"))
    svg.line(left(0, -2.0), left(0, 0), stroke=AXIS, width=1.0)
    region_fill(svg, left, [(0.5, -1.5708), (1.5, -1.5708), (1.5, 1.5708),
                            (0.5, 1.5708)])
    svg.polygon([left(0.5, -1.5708), left(1.5, -1.5708), left(1.5, 1.5708),
                 left(0.5, 1.5708)], fill="none", stroke=INK, width=1.3)
    svg.text((left(1.0, 0)[0], left(1.0, 0)[1] + 4), "·", size=10, fill=SOFT)
    for value, name in ((0.5, "½"), (1.5, "1.5")):
        svg.text((left(value, 0)[0], left(value, 0)[1] + 14), name, size=9,
                 fill=SOFT, anchor="middle")
    svg.text((left(0, 1.5708)[0] - 6, left(0, 1.5708)[1] + 3), "π/2", size=9,
             fill=SOFT, anchor="end")
    svg.text((left(0, -1.5708)[0] - 6, left(0, -1.5708)[1] + 3), "−π/2", size=9,
             fill=SOFT, anchor="end")

    right = Panel((188, 20, 122, 140), (-1.9, 1.9), (-1.9, 1.9), equal=True)
    axes2d(svg, right, (0, 1.8), (0, 1.8), origin=(0, 0), size=10)
    svg.line(right(-1.8, 0), right(0, 0), stroke=AXIS, width=1.0)
    for radius in (0.5, 1.5):
        pts = [(radius * math.cos(math.radians(-90 + 180 * i / 40)),
                radius * math.sin(math.radians(-90 + 180 * i / 40)))
               for i in range(41)]
        svg.smooth([right(*q) for q in pts], stroke=INK, width=1.3)
    for ang in (-90, 0, 90):
        a = math.radians(ang)
        svg.line(right(0, 0), right(1.5 * math.cos(a), 1.5 * math.sin(a)),
                 stroke=INK, width=1.3)
    for radius in _linspace(0.7, 1.4, 5):
        pts = [(radius * math.cos(math.radians(-90 + 180 * i / 30)),
                radius * math.sin(math.radians(-90 + 180 * i / 30)))
               for i in range(31)]
        svg.polyline([right(*q) for q in pts], stroke=AXIS, width=0.7, dash="2 3")
    svg.text((right(0.9, 0.35)[0], right(0.9, 0.35)[1]), "J = r", size=10,
             fill=SOFT)
    return svg


def tangent_planes_and_linear_approximations_1():
    svg = Svg(
        318, 194,
        "A continuous graph with no tangent plane",
        "Left: the sign sectors of z = xy over the square root of x squared plus "
        "y squared. Right: along the axes z = 0, while along the diagonals "
        "z = r/2 and z = -r/2, so the slope at the origin depends on the "
        "direction.",
    )
    left = Panel((26, 18, 118, 132), (-1.15, 1.15), (-1.15, 1.15), equal=True)
    corners = [left(1.15, 1.15), left(1.15, -1.15), left(-1.15, -1.15),
               left(-1.15, 1.15)]
    svg.polygon([left(0, 0), corners[0], corners[1]], fill=LIGHT, stroke="none")
    svg.polygon([left(0, 0), corners[2], corners[3]], fill=LIGHT, stroke="none")
    axes2d(svg, left, (0, 1.1), (0, 1.1), origin=(0, 0), size=10)
    svg.line(left(-1.1, 0), left(0, 0), stroke=AXIS, width=1.0)
    svg.line(left(0, -1.1), left(0, 0), stroke=AXIS, width=1.0)
    for ang in (30, 135, 210, 315):
        a = math.radians(ang)
        svg.line(left(0, 0), left(0.95 * math.cos(a), 0.95 * math.sin(a)),
                 stroke=FADE, width=0.9)
    svg.text((left(0.62, 0.56)[0], left(0.62, 0.56)[1]), "+", size=12, fill=INK)
    svg.text((left(-0.68, -0.6)[0], left(-0.68, -0.6)[1]), "+", size=12, fill=INK)
    svg.text((left(-0.68, 0.6)[0], left(-0.68, 0.6)[1]), "−", size=12, fill=INK)
    svg.text((left(0.62, -0.58)[0], left(0.62, -0.58)[1]), "−", size=12, fill=INK)
    svg.ring(left(0, 0), r=2.4, fill="#FFFFFF", stroke=INK, width=1.0)

    right = Panel((186, 22, 120, 124), (-0.05, 1.25), (-0.8, 0.8))
    svg.line(right(0, 0), right(1.2, 0), stroke=AXIS, width=1.0)
    svg.line(right(0, -0.72), right(0, 0.72), stroke=AXIS, width=1.0)
    svg.line(right(0, 0), right(1.15, 0.575), stroke=INK, width=1.3)
    svg.line(right(0, 0), right(1.15, -0.575), stroke=INK, width=1.3)
    svg.line(right(0, 0), right(1.15, 0), stroke=FADE, width=1.2, dash="4 3")
    svg.text((right(1.16, 0.575)[0], right(1.16, 0.575)[1]), "z = r/2", size=9,
             fill=INK)
    svg.text((right(1.16, -0.575)[0], right(1.16, -0.575)[1] + 4), "z = −r/2",
             size=9, fill=INK)
    svg.text((right(0.95, 0)[0], right(0.95, 0)[1] - 6), "z = 0", size=9,
             fill=SOFT)
    svg.text((right(1.18, 0)[0], right(1.18, 0)[1] + 13), "r", size=10,
             fill=SOFT)
    svg.text((right(0, 0.7)[0] - 8, right(0, 0.7)[1]), "z", size=10, fill=SOFT)
    return svg


def tangent_planes_and_linear_approximations_3():
    svg = Svg(
        288, 190,
        "The error of a linear approximation grows quadratically",
        "The vertical error f minus L for the surface z = the square root of x "
        "squared plus y squared, along the displacement from (4,4) to "
        "(3.98,4.03). It is zero at the point of tangency and grows quadratically.",
    )
    cx, cy = 4.0, 4.0
    vx, vy = -0.02, 0.03
    r = math.hypot(cx, cy)
    ux, uy = cx / r, cy / r

    def err(t):
        x, y = cx + vx * t, cy + vy * t
        return math.hypot(x, y) - r - (ux * vx + uy * vy) * t

    p = Panel((52, 22, 180, 132), (-0.05, 1.05), (-0.05, 1.35))
    pts = [p(t, err(t) * 1000) for t in _linspace(0, 1, 90)]
    svg.polyline([p(0, 0), p(1.02, 1.3)], stroke=AXIS, width=0.8)
    svg.smooth(pts, stroke=INK, width=1.6)
    svg.line(p(0, 0), p(1.02, 0), stroke=AXIS, width=1.0)
    svg.line(p(0, 0), p(0, 1.34), stroke=AXIS, width=1.0)
    svg.dot(p(0, 0), r=2.4)
    for t, name in ((0.0, "0"), (1.0, "displacement")):
        svg.text((p(t, 0)[0], p(t, 0)[1] + 26), name, size=9, fill=SOFT,
                 anchor="middle" if t else "start")
    svg.text((p(0.86, err(0.86) * 1000)[0], p(0.86, err(0.86) * 1000)[1] - 8),
             "about 1.1 × 10⁻⁴", size=10, fill=INK)
    svg.text((p(1.05, 1.3)[0], p(1.05, 1.3)[1]), "error × 10⁴", size=9,
             fill=SOFT, anchor="end")
    svg.text((p(0.34, 0)[0], p(0.34, 0)[1] + 26), "the tangent line is exact "
             "only at the point of tangency", size=9, fill=SOFT, anchor="start")
    return svg


def line_integrals_2():
    svg = Svg(
        292, 244,
        "Two paths with the same endpoints and different integrals",
        "The parabola y = x squared and the straight segment y = x from (0,0) to "
        "(1,1), with sample field arrows and the two line integrals 11/15 and "
        "2/3.",
    )
    p = Panel((50, 22, 190, 160), (-0.12, 1.3), (-0.12, 1.3), equal=True)
    axes2d(svg, p, (0, 1.26), (0, 1.26), origin=(0, 0))
    _shape(svg, p, lambda t: t * t, 0, 1.06, stroke=INK, width=1.6)
    _shape(svg, p, lambda t: t, 0, 1.12, stroke=SOFT, width=1.6, dash="5 3")
    for t in (0.25, 0.5, 0.75):
        x, y = t, t * t
        vec = (x * x, x * y)
        n = math.hypot(*vec) or 1.0
        arrow_at(svg, p(x, y), (vec[0] / n * 26, -vec[1] / n * 26),
                 stroke=FADE, width=1.0, size=6.5)
    svg.dot(p(0, 0), r=2.2)
    svg.dot(p(1, 1), r=2.2)
    svg.text((p(1, 1)[0] + 5, p(1, 1)[1]), "(1,1)", size=9, fill=SOFT)
    svg.text((p(0.86, 0.72)[0] + 2, p(0.86, 0.72)[1]), "y = x", size=10,
             fill=SOFT)
    svg.text((p(0.62, 0.38)[0] - 44, p(0.62, 0.38)[1]), "y = x²", size=10,
             fill=INK)
    svg.text((p(0.28, 1.16)[0], p(0.28, 1.16)[1]), "11/15", size=11, fill=INK)
    svg.text((p(0.28, 1.02)[0], p(0.28, 1.02)[1]), "along the parabola", size=9,
             fill=SOFT)
    svg.text((p(0.28, 0.88)[0], p(0.28, 0.88)[1]), "2/3", size=11, fill=SOFT)
    svg.text((p(0.28, 0.74)[0], p(0.28, 0.74)[1]), "along the segment", size=9,
             fill=SOFT)
    return svg


def vector_fields_3():
    svg = Svg(
        272, 240,
        "Zero curl on a punctured plane with nonzero circulation",
        "The field minus y over r squared, x over r squared on the plane with "
        "the origin removed: arrows circulate counterclockwise, the curl "
        "vanishes away from the hole, and the integral around the unit circle "
        "is 2 pi.",
    )
    p = Panel((46, 18, 178, 172), (-1.55, 1.55), (-1.55, 1.55), equal=True)
    axes2d(svg, p, (0, 1.5), (0, 1.5), origin=(0, 0))
    svg.line(p(-1.5, 0), p(0, 0), stroke=AXIS, width=1.0)
    svg.line(p(0, -1.5), p(0, 0), stroke=AXIS, width=1.0)
    ring_pt = 0.30
    for radius in (0.62, 1.0, 1.35):
        for ang in range(0, 360, 45):
            a = math.radians(ang)
            base = (radius * math.cos(a), radius * math.sin(a))
            tang = (-math.sin(a), math.cos(a))
            arrow_at(svg, p(*base), (tang[0] * 22, -tang[1] * 22),
                     stroke=INK if abs(radius - 1.0) < 1e-6 else FADE,
                     width=1.1 if abs(radius - 1.0) < 1e-6 else 0.9, size=6.5)
    svg.circle(p(0, 0), p.sx * 1.0, stroke=INK, width=1.2)
    svg.ring(p(0, 0), r=ring_pt * 2.2, fill="#FFFFFF", stroke=INK, width=1.1)
    svg.text((p(0, 0)[0] - 4, p(0, 0)[1] + 30), "origin removed", size=9,
             fill=SOFT, anchor="middle")
    svg.text((p(-0.66, 0.78)[0], p(-0.66, 0.78)[1]), "C", size=11, fill=INK)
    svg.text((p(1.06, -0.34)[0] + 4, p(1.06, -0.34)[1] + 4), "∮ = 2π", size=10,
             fill=INK)
    return svg


def conservative_vector_fields_3():
    svg = Svg(
        272, 236,
        "Zero curl with nonzero circulation around a missing point",
        "A counterclockwise circulating field on the punctured plane, with "
        "tangent arrows on two circles, the excluded origin as an open circle, "
        "and the unit circle carrying circulation 2 pi.",
    )
    p = Panel((46, 16, 180, 172), (-1.6, 1.6), (-1.6, 1.6), equal=True)
    axes2d(svg, p, (0, 1.55), (0, 1.55), origin=(0, 0))
    svg.line(p(-1.55, 0), p(0, 0), stroke=AXIS, width=1.0)
    svg.line(p(0, -1.55), p(0, 0), stroke=AXIS, width=1.0)
    for radius in (0.6, 1.2):
        svg.circle(p(0, 0), p.sx * radius, stroke=AXIS, width=1.0)
        for ang in (30, 105, 180, 255, 330):
            a = math.radians(ang)
            base = (radius * math.cos(a), radius * math.sin(a))
            tang = (-math.sin(a), math.cos(a))
            arrow_at(svg, p(*base), (tang[0] * 20, -tang[1] * 20),
                     stroke=INK, width=1.2, size=7)
    svg.circle(p(0, 0), p.sx * 1.0, stroke=INK, width=1.3)
    svg.ring(p(0, 0), r=4.2, fill="#FFFFFF", stroke=INK, width=1.2)
    svg.text((p(0, 0)[0] + 9, p(0, 0)[1] + 16), "excluded point", size=9,
             fill=SOFT)
    for radius, name in ((0.6, "Γ₁"), (1.2, "Γ₂")):
        svg.text((p(radius * 0.72, radius * 0.72)[0],
                  p(radius * 0.72, radius * 0.72)[1]), name, size=9, fill=SOFT)
    return svg


FIGURES = {
    "double-integrals-1": double_integrals_1,
    "double-integrals-2": double_integrals_2,
    "double-integrals-3": double_integrals_3,
    "fubinis-theorem-2": fubinis_theorem_2,
    "fubinis-theorem-3": fubinis_theorem_3,
    "change-of-variables-in-multiple-integrals-1": change_of_variables_1,
    "change-of-variables-in-multiple-integrals-2": change_of_variables_2,
    "change-of-variables-in-multiple-integrals-3": change_of_variables_3,
    "limits-of-multivariable-functions-1": limits_1,
    "limits-of-multivariable-functions-2": limits_2,
    "limits-of-multivariable-functions-3": limits_3,
    "multivariable-taylor-expansions-3": multivariable_taylor_expansions_3,
    "multivariable-extrema-and-saddle-points-2":
        multivariable_extrema_and_saddle_points_2,
    "implicit-function-theorem-3": implicit_function_theorem_3,
    "laplacian-2": laplacian_2,
    "inverse-function-theorem-2": inverse_function_theorem_2,
    "inverse-function-theorem-3": inverse_function_theorem_3,
    "tangent-planes-and-linear-approximations-1":
        tangent_planes_and_linear_approximations_1,
    "tangent-planes-and-linear-approximations-3":
        tangent_planes_and_linear_approximations_3,
    "line-integrals-2": line_integrals_2,
    "vector-fields-3": vector_fields_3,
    "conservative-vector-fields-3": conservative_vector_fields_3,
}
