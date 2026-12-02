"""Figures about surfaces, critical points and local behaviour of a map."""

import math

from svgkit import (
    AXIS, FADE, INK, LIGHT, SOFT, Cam, Panel, Svg, _linspace, arrow_at, axes2d,
    curve3, draw_graph, graph_edge, line3, normal_3d, arrow3, triad, unit,
    wire_graph,
)


def _saddle_sections():
    svg = Svg(
        320, 292,
        "The saddle surface z = x squared minus y squared",
        "The graph of z = x squared minus y squared. The section y = 0 is the "
        "upward parabola z = x squared and the section x = 0 is the downward "
        "parabola z = -y squared; they meet at the saddle point at the origin.",
    )
    cam = Cam((162, 148), 42)
    f = lambda x, y: x * x - y * y
    xlim, ylim = (-1.25, 1.25), (-1.25, 1.25)

    wire_graph(svg, cam, f, xlim, ylim, nu=7, nv=7,
               emphasize=(("u", 0.0), ("v", 0.0)))
    graph_edge(svg, cam, f, xlim, ylim, stroke=FADE, width=0.8)

    svg.dot(cam(0, 0, 0), r=2.6)
    tip = cam(-1.25, 0, f(-1.25, 0))
    svg.text((tip[0] - 6, tip[1] - 6), "z = x²", size=11, fill=INK, anchor="end")
    tip = cam(1.25, 0, f(1.25, 0))
    svg.text((tip[0] + 5, tip[1] + 12), "z = x²", size=11, fill=INK)
    low = cam(0, -1.25, f(0, -1.25))
    svg.text((low[0] + 6, low[1] + 12), "z = −y²", size=11, fill=INK)
    triad(svg, (26, 276), scale=24)
    return svg


def _small_surface(svg, rect, fn, title, note):
    cam = Cam((rect[0] + rect[2] / 2, rect[1] + rect[3] * 0.60), rect[2] * 0.34)
    xlim, ylim = (-1.0, 1.0), (-1.0, 1.0)
    wire_graph(svg, cam, fn, xlim, ylim, nu=5, nv=5, steps=34,
               stroke=AXIS, width=0.7)
    svg.dot(cam(0, 0, fn(0, 0)), r=2.0)
    svg.text((rect[0] + rect[2] / 2, rect[1] + rect[3] + 10), note, size=9,
             fill=SOFT, anchor="middle")
    svg.text((rect[0] + rect[2] / 2, rect[1] - 6), title, size=10, fill=INK,
             anchor="middle")


def multivariable_extrema_and_saddle_points_3():
    svg = Svg(
        336, 224,
        "Four degenerate critical points at the origin",
        "Four surfaces with a critical point at the origin and a Hessian of "
        "determinant zero there: x to the fourth plus y to the fourth has a "
        "minimum, its negative a maximum, x to the fourth minus y to the "
        "fourth a saddle, and x squared plus y cubed also a saddle.",
    )
    power = lambda a, b: (lambda x, y: a * x ** 4 + b * y ** 4)
    _small_surface(svg, (8, 26, 80, 160), power(1, 1), "(a)  x⁴ + y⁴",
                   "minimum")
    _small_surface(svg, (86, 26, 80, 160), power(-1, -1), "(b)  −x⁴ − y⁴",
                   "maximum")
    _small_surface(svg, (168, 26, 80, 160), power(1, -1), "(c)  x⁴ − y⁴",
                   "saddle")
    _small_surface(svg, (250, 26, 80, 160),
                   lambda x, y: x * x + y ** 3, "(d)  x² + y³", "saddle")
    return svg


def multivariable_taylor_expansions_1():
    svg = Svg(
        300, 244,
        "A section through the tangent plane and the quadratic approximation",
        "Along the line h = (1,1) through the origin, the function e to the x+y "
        "is compared with its first-order polynomial, a straight line, and its "
        "second-order polynomial, a parabola.",
    )
    t0, t1 = -0.62, 0.88
    z0, z1 = -0.05, 3.6
    p = Panel((56, 26, 186, 148), (t0, t1), (z0, z1))
    root = math.sqrt(2.0)
    g = lambda t: math.exp(root * t)
    p1 = lambda t: 1 + root * t
    p2 = lambda t: 1 + root * t + t * t
    svg.line(p(t0, 0), p(t1, 0), stroke=AXIS, width=1.0)
    svg.line(p(0, z0), p(0, z1), stroke=AXIS, width=1.0)
    svg.curve_of(p1, t0, t1, 60, p, stroke=FADE, width=1.2)
    svg.curve_of(p2, t0, t1, 60, p, stroke=SOFT, width=1.2, dash="5 3")
    svg.curve_of(g, t0, 0.62, 60, p, stroke=INK, width=2.0)
    svg.dot(p(0, 1), r=2.6)
    svg.text((p(0, 1)[0] - 8, p(0, 1)[1] - 4), "P", size=10, fill=INK,
             anchor="end")
    svg.text((p(0.62, g(0.62))[0] + 4, p(0.62, g(0.62))[1] - 2), "f", size=11,
             fill=INK)
    svg.text((p(0.58, p2(0.58))[0] + 4, p(0.58, p2(0.58))[1] + 13), "P₂",
             size=10, fill=SOFT)
    svg.text((p(-0.5, p2(-0.5))[0] - 4, p(-0.5, p2(-0.5))[1] + 13), "P₂",
             size=10, fill=SOFT, anchor="end")
    svg.text((p(0.74, p1(0.74))[0] + 4, p(0.74, p1(0.74))[1] + 5), "P₁",
             size=10, fill=FADE)
    svg.text((p(t1, 0)[0] + 4, p(t1, 0)[1] + 12), "t", size=10, fill=SOFT)
    svg.text((p(0, z1)[0] - 8, p(0, z1)[1] + 4), "z", size=10, fill=SOFT,
             anchor="end")
    return svg


FIGURES = {
    "multivariable-extrema-and-saddle-points-1": _saddle_sections,
    "multivariable-extrema-and-saddle-points-3":
        multivariable_extrema_and_saddle_points_3,
    "multivariable-taylor-expansions-1": multivariable_taylor_expansions_1,
}
