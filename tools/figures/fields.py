"""Figures about vector fields: line integrals, curl, divergence and flux."""

import math

from svgkit import (
    AXIS, FADE, INK, LIGHT, SOFT, Cam, Panel, Svg, _linspace, arrow3, arrow_at,
    at, axes2d, box_corners, circle3, curve3, draw_box, face, line3, mul, plane_patch,
    poly3, region_fill, sphere, sub, add, triad, unit, wire_graph, dot as vdot,
)


def _curve_panel(rect, lo, hi):
    return Panel(rect, (-lo, hi), (-lo, hi), equal=True)


def _field(svg, panel, points, transform, length=20, stroke=FADE, width=0.9,
           size=6.0, scale=1.0):
    """Arrows of a plane field on a lattice of sample points."""
    for base in points:
        vx, vy = transform(*base)
        n = math.hypot(vx, vy)
        if n < 1e-9:
            continue
        arrow_at(svg, panel(*base), (vx / n * length * scale, -vy / n * length * scale),
                 stroke=stroke, width=width, size=size)


# --- the field itself ------------------------------------------------------


def vector_fields_1():
    svg = Svg(
        320, 200,
        "Radial and rotational vector fields compared",
        "Left: the radial field F = (x, y) pointing away from the origin with "
        "length proportional to distance. Right: the rotational field "
        "F = (-y, x) circulating counterclockwise.",
    )
    for rect, tag, transform, note in (
            ((24, 24, 118, 118), "(a)",
             lambda x, y: (x, y), "F = (x, y)"),
            ((184, 24, 118, 118), "(b)",
             lambda x, y: (-y, x), "F = (−y, x)")):
        p = Panel(rect, (-1.2, 1.2), (-1.2, 1.2), equal=True)
        axes2d(svg, p, (0, 1.15), (0, 1.15), origin=(0, 0), size=10)
        svg.line(p(-1.15, 0), p(0, 0), stroke=AXIS, width=1.0)
        svg.line(p(0, -1.15), p(0, 0), stroke=AXIS, width=1.0)
        grid = [(x, y) for x in (-0.85, -0.45, 0.0, 0.45, 0.85)
                for y in (-0.85, -0.45, 0.0, 0.45, 0.85)]
        for base in grid:
            vx, vy = transform(*base)
            n = math.hypot(vx, vy)
            if n < 1e-9:
                continue
            length = 12.0 + 9.0 * n
            arrow_at(svg, p(*base), (vx / n * length, -vy / n * length),
                     stroke=FADE, width=1.0, size=6.5)
        svg.ring(p(0, 0), r=2.0, fill="#FFFFFF", stroke=INK, width=0.9)
        svg.text((rect[0], rect[1] - 11), tag, size=10, fill=INK)
        svg.text((rect[0] + rect[2] - 2, rect[1] + rect[3] + 20), note, size=10,
                 fill=SOFT, anchor="end")
    return svg


def _gradient_ellipses(svg, rect, levels, arrows, tangent=None, tag=None,
                       note=None):
    p = Panel(rect, (-1.35, 1.35), (-1.35, 1.35), equal=True)
    axes2d(svg, p, (0, 1.3), (0, 1.3), origin=(0, 0), size=10)
    svg.line(p(-1.3, 0), p(0, 0), stroke=AXIS, width=1.0)
    svg.line(p(0, -1.3), p(0, 0), stroke=AXIS, width=1.0)

    def f(x, y):
        return x * x + 2 * y * y

    for level in levels:
        pts = []
        for i in range(97):
            t = 2 * math.pi * i / 96
            x = math.sqrt(level) * math.cos(t)
            y = math.sqrt(level / 2.0) * math.sin(t)
            pts.append(p(x, y))
        svg.polyline(pts, stroke=INK, width=1.0)
    for x, y in arrows:
        g = (2 * x, 4 * y)
        n = math.hypot(*g)
        arrow_at(svg, p(x, y), (g[0] / n * 30, -g[1] / n * 30), stroke=SOFT,
                 width=1.1, size=7)
    if tangent:
        x, y, direction = tangent
        t = (-4 * y, 2 * x)
        n = math.hypot(*t)
        arrow_at(svg, p(x, y), (t[0] / n * 34, -t[1] / n * 34), stroke=INK,
                 width=1.2, size=7.5)
        svg.right_angle(p(x, y), ((2 * x) / math.hypot(2 * x, 4 * y),
                                  -(4 * y) / math.hypot(2 * x, 4 * y)),
                        (t[0] / n, -t[1] / n), size=6)
    if tag:
        svg.text((rect[0], rect[1] - 11), tag, size=10, fill=INK)
    if note:
        svg.text((rect[0] + rect[2] - 2, rect[1] + rect[3] + 20), note, size=10,
                 fill=SOFT, anchor="end")
    return p


def vector_fields_2():
    svg = Svg(
        268, 246,
        "Gradient arrows perpendicular to elliptical level curves",
        "Level ellipses x squared plus 2 y squared equal c for c = 1, 2, 3, 4, "
        "with gradient arrows of f = x squared plus 2 y squared crossing them at "
        "right angles and growing where the ellipses are close.",
    )
    _gradient_ellipses(
        svg, (50, 24, 176, 160), [0.35, 0.72, 1.12, 1.55],
        [(0.75, 0.55), (0.2, 0.78), (-0.62, 0.6), (0.95, -0.2)],
        tangent=(0.35, 0.62, 1), note="∇f ⊥ the level curve")
    return svg


def conservative_vector_fields_1():
    svg = Svg(
        268, 246,
        "Gradient arrows crossing elliptical level curves",
        "Four nested ellipses x squared plus 2 y squared equal c, with gradient "
        "arrows perpendicular to them and a tangent drawn at one point.",
    )
    _gradient_ellipses(
        svg, (50, 24, 176, 160), [0.4, 0.78, 1.18, 1.6],
        [(0.72, 0.6), (-0.35, 0.72), (-0.85, -0.3), (0.45, -0.62)],
        tangent=(0.4, 0.66, 1), note="the arrows grow on the outer curve")
    return svg


# --- curl ------------------------------------------------------------------


def curl_1():
    svg = Svg(
        288, 250,
        "Circulation around a small rectangle",
        "A counterclockwise rectangle with field arrows on its four edges, the "
        "top arrow stronger than the bottom and the right arrow stronger than "
        "the left, so the net circulation is positive.",
    )
    p = Panel((56, 30, 200, 168), (-0.1, 4.4), (-0.1, 3.6))
    x0, x1, y0, y1 = 0.75, 3.55, 0.85, 2.65
    svg.polygon([p(x0, y0), p(x1, y0), p(x1, y1), p(x0, y1)], fill="none",
                stroke=INK, width=1.4)
    inset = 0.22
    # bottom edge, left to right, weak
    svg.arrow(p(x0 + inset, y0 + inset), p(x1 - 0.35, y0 + inset), stroke=FADE,
              width=1.1, size=8)
    # right edge, bottom to top, strong
    svg.arrow(p(x1 - inset, y0 + inset), p(x1 - inset, y1 - 0.3), stroke=INK,
              width=2.0, size=9)
    # top edge, right to left, strong
    svg.arrow(p(x1 - inset, y1 - inset), p(x0 + 0.35, y1 - inset), stroke=INK,
              width=2.0, size=9)
    # left edge, top to bottom, weak
    svg.arrow(p(x0 + inset, y1 - inset), p(x0 + inset, y0 + 0.3), stroke=FADE,
              width=1.1, size=8)
    axes2d(svg, p, (0, 4.2), (0, 3.4), origin=(0, 0))
    a1, b1 = p(x0, y0), p(x1, y0)
    svg.dim(a1, b1, "Δx", offset=24, side=1, tick=4, text_shift=2)
    a2, b2 = p(x1, y0), p(x1, y1)
    svg.dim(a2, b2, "Δy", offset=34, side=-1, tick=4, text_shift=2)
    svg.text((p(2.15, 3.2)[0], p(2.15, 3.2)[1]), "∮ F · dr > 0", size=12,
             fill=INK, anchor="middle")
    svg.text((p(2.15, 1.75)[0], p(2.15, 1.75)[1]), "curl F > 0", size=11,
             fill=SOFT, anchor="middle")
    return svg


def _paddlewheel(svg, centre, radius, sense, stroke=INK, width=1.4, size=8):
    svg.circle(centre, radius * 0.42, stroke=stroke, width=1.0)
    for k in range(4):
        a = math.radians(45 + 90 * k)
        svg.line((centre[0] + radius * 0.16 * math.cos(a),
                  centre[1] + radius * 0.16 * math.sin(a)),
                 (centre[0] + radius * 0.4 * math.cos(a),
                  centre[1] + radius * 0.4 * math.sin(a)), stroke=stroke, width=1.2)
    for k in range(8):
        a0 = math.radians(k * 45 + 6)
        a1 = math.radians(k * 45 + 32)
        pts = [(centre[0] + radius * math.cos(a0 + (a1 - a0) * i / 10),
                centre[1] + radius * math.sin(a0 + (a1 - a0) * i / 10))
               for i in range(11)]
        svg.polyline(pts, stroke=stroke, width=width)
        tip = pts[-1]
        prev = pts[-3]
        d = (tip[0] - prev[0], tip[1] - prev[1])
        if sense < 0:
            d = (-d[0], -d[1])
        svg.head(tip, d, size=size)


def curl_2():
    svg = Svg(
        320, 208,
        "Rigid rotation and shear compared",
        "Left: a paddlewheel in a rigid rotation turns counterclockwise. Right: "
        "a shear flow whose speed increases upward turns the same wheel "
        "clockwise.",
    )
    left = Panel((28, 30, 120, 120), (-1.35, 1.35), (-1.35, 1.35), equal=True)
    svg.circle(left(0, 0), left.sx * 1.05, stroke=AXIS, width=1.0)
    for k in range(12):
        a = math.radians(k * 30)
        base = (0.95 * math.cos(a), 0.95 * math.sin(a))
        arrow_at(svg, left(*base), (-math.sin(a) * 18, -math.cos(a) * 18),
                 stroke=FADE, width=0.9, size=6)
    _paddlewheel(svg, left(0, 0), left.sx * 0.72, 1)
    svg.text((28, 22), "(a)  rigid rotation", size=10, fill=INK)
    svg.text((88, 172), "curl F > 0", size=10, fill=SOFT, anchor="middle")

    right = Panel((186, 30, 120, 120), (-1.35, 1.35), (-1.35, 1.35), equal=True)
    for y in (-0.9, -0.6, -0.3, 0.0, 0.3, 0.6, 0.9):
        svg.arrow(right(-1.15, y), right(-1.15 + 0.75 + 0.4 * (y + 0.9), y),
                  stroke=FADE, width=0.9, size=6)
    _paddlewheel(svg, right(0, 0), right.sx * 0.72, -1)
    svg.text((186, 22), "(b)  shear flow", size=10, fill=INK)
    svg.text((246, 172), "curl F < 0", size=10, fill=SOFT, anchor="middle")
    return svg


def curl_3():
    svg = Svg(
        300, 268,
        "Stokes' theorem: one boundary, two spanning surfaces",
        "A closed curve C bounding both a flat disk S1 in a horizontal plane and "
        "a curved cap S2 above it, with upward normals and boundary arrows "
        "consistent with the right-hand rule.",
    )
    cam = Cam((150, 190), 62)
    radius = 1.15
    ring = circle3(cam, (0, 0, 0), radius, "z", steps=96)
    svg.polygon(ring, fill=LIGHT, stroke="none")
    svg.polyline(ring, stroke=INK, width=1.5)
    cap = lambda x, y: 0.72 * (1.0 - (x * x + y * y) / (radius * radius))
    for k in range(1, 5):
        a = math.pi * k / 5
        dx, dy = math.cos(a), math.sin(a)
        svg.polyline([cam(rho * dx, rho * dy, cap(rho * dx, rho * dy))
                      for rho in _linspace(0, radius, 30)],
                     stroke=FADE, width=0.8)
    for k in range(6):
        a = 2 * math.pi * k / 6 + 0.3
        dx, dy = math.cos(a), math.sin(a)
        svg.polyline([cam(rho * dx, rho * dy, cap(rho * dx, rho * dy))
                      for rho in _linspace(0, radius, 30)],
                     stroke=FADE, width=0.8)
    svg.polyline([cam(radius * math.cos(t), radius * math.sin(t),
                      cap(radius * math.cos(t), radius * math.sin(t)))
                  for t in _linspace(0, 2 * math.pi, 96)], stroke=INK, width=1.5)
    arrow3(svg, cam, (0, 0, 0), (0, 0, 1.0), stroke=INK, width=1.3, size=8)
    svg.text((cam(0, 0, 1.0)[0] + 4, cam(0, 0, 1.0)[1] - 2), "n₁", size=10,
             fill=INK)
    arrow3(svg, cam, (0, 0, 0.72), (0, 0, 1.55), stroke=INK, width=1.3, size=8)
    svg.text((cam(0, 0, 1.55)[0] + 4, cam(0, 0, 1.55)[1] - 2), "n₂", size=10,
             fill=INK)
    for t in (0.1, 0.35, 0.6, 0.85):
        a = 2 * math.pi * t
        b = 2 * math.pi * (t + 0.05)
        p0 = cam(radius * math.cos(a), radius * math.sin(a), 0)
        p1 = cam(radius * math.cos(b), radius * math.sin(b), 0)
        svg.head(p1, (p1[0] - p0[0], p1[1] - p0[1]), size=8, fill=INK)
    svg.text((cam(-1.45, -0.75, 0)[0], cam(-1.45, -0.75, 0)[1]), "C", size=11,
             fill=INK)
    svg.text((cam(0.62, 0.3, 0)[0], cam(0.62, 0.3, 0)[1] + 4), "S₁", size=10,
             fill=SOFT)
    svg.text((cam(0.5, -0.8, 0.55)[0], cam(0.5, -0.8, 0.55)[1]), "S₂",
             size=10, fill=SOFT)
    triad(svg, (24, 250), scale=22)
    return svg



def divergence_1():
    svg = Svg(
        296, 258,
        "Flux through the faces of an infinitesimal box",
        "A small box centred at P with its two x-faces tinted, outward normals "
        "on those faces, and field arrows entering the left face and leaving the "
        "right face, with side lengths delta x, delta y and delta z.",
    )
    cam = Cam((136, 158), 40)
    lo, hi = (-0.8, -0.55, -0.55), (0.8, 0.55, 0.55)
    svg.polygon([cam(lo[0], lo[1], lo[2]), cam(lo[0], hi[1], lo[2]),
                 cam(lo[0], hi[1], hi[2]), cam(lo[0], lo[1], hi[2])],
                fill=LIGHT, stroke=INK, width=1.0)
    draw_box(svg, cam, lo, hi, stroke=INK, width=1.0)
    arrow3(svg, cam, (-0.8, 0, 0), (-1.62, 0, 0), stroke=INK, width=1.1, size=7)
    tip = cam(-1.62, 0, 0)
    svg.text((tip[0] - 3, tip[1] + 4), "n", size=9, fill=INK, anchor="end")
    arrow3(svg, cam, (0.8, 0, 0), (1.62, 0, 0), stroke=INK, width=1.1, size=7)
    tip = cam(1.62, 0, 0)
    svg.text((tip[0] + 5, tip[1] + 4), "n", size=9, fill=INK)
    arrow3(svg, cam, (-1.62, 0, 0.18), (-0.85, 0, 0.18), stroke=SOFT, width=1.1,
           size=7)
    arrow3(svg, cam, (0.85, 0, 0.18), (1.62, 0, 0.18), stroke=SOFT, width=1.1,
           size=7)
    svg.dot(cam(0, 0, 0), r=2.4)
    svg.text((142, 146), "P", size=11, fill=INK)
    svg.text((cam(-1.62, 0, 0.18)[0] - 4, cam(-1.62, 0, 0.18)[1] + 16), "F",
             size=9, fill=SOFT, anchor="end")
    svg.text((cam(1.62, 0, 0.18)[0] + 4, cam(1.62, 0, 0.18)[1] + 16), "F",
             size=9, fill=SOFT)
    svg.text((123, 218), "Δx", size=10, fill=SOFT, anchor="middle")
    svg.text((196, 200), "Δy", size=10, fill=SOFT)
    svg.text((198, 156), "Δz", size=10, fill=SOFT)
    triad(svg, (22, 240), scale=20)
    return svg
def divergence_2():
    svg = Svg(
        324, 196,
        "Source, sink and volume-preserving flow",
        "Three small regions with the same arrows: outward flow where the "
        "divergence is positive, inward flow where it is negative, and balanced "
        "through-flow where the divergence is zero.",
    )
    panels = [
        ((22, 26), "outward:  div F > 0", lambda a: (math.cos(a), math.sin(a)),
         "−"),
        ((122, 26), "inward:  div F < 0", lambda a: (-math.cos(a), -math.sin(a)),
         "+"),
        ((222, 26), "through:  div F = 0", None, "0"),
    ]
    for (x0, y0), note, direction, sign in panels:
        p = Panel((x0, y0, 78, 78), (-1.2, 1.2), (-1.2, 1.2), equal=True)
        svg.circle(p(0, 0), p.sx * 0.58, fill=LIGHT, stroke=INK, width=1.2)
        if direction is None:
            for y in (-0.72, -0.36, 0.0, 0.36, 0.72):
                svg.arrow(p(-1.1, y), p(-0.62, y), stroke=FADE, width=1.0, size=6)
                svg.arrow(p(0.62, y), p(1.1, y), stroke=FADE, width=1.0, size=6)
            svg.text((p(0, 0)[0], p(0, 0)[1] + 4), "=", size=11, fill=SOFT,
                     anchor="middle")
        else:
            for k in range(8):
                a = math.radians(k * 45)
                d = direction(a)
                base = (0.6 * math.cos(a), 0.6 * math.sin(a))
                arrow_at(svg, p(*base), (d[0] * 22, -d[1] * 22), stroke=FADE,
                         width=1.0, size=6.5)
        svg.text((x0 + 39, y0 + 106), note, size=9, fill=SOFT, anchor="middle")
    return svg


def divergence_3():
    svg = Svg(
        322, 258,
        "A solid partitioned into boxes with cancelling interior faces",
        "A solid E with boundary S cut into small boxes, and a callout of one "
        "shared interior face with opposite outward normals n and minus n.",
    )
    cam = Cam((130, 162), 50)
    draw_box(svg, cam, (-1.2, -0.85, -0.85), (1.2, 0.85, 0.85),
             fills={"front": LIGHT, "right": LIGHT, "top": LIGHT})
    for t in (-0.45, 0.45):
        svg.line(cam(-1.2, t, -0.85), cam(1.2, t, -0.85), stroke=FADE, width=0.7)
        svg.line(cam(t, -0.85, -0.85), cam(t, 0.85, -0.85), stroke=FADE, width=0.7)
    svg.line(cam(0.45, -0.85, -0.85), cam(0.45, -0.85, 0.85), stroke=FADE,
             width=0.7)
    arrow3(svg, cam, (0.45, -0.85, 0.2), (0.45, -1.5, 0.2), stroke=INK, width=1.1,
           size=7)
    svg.text((cam(0.45, -1.5, 0.2)[0], cam(0.45, -1.5, 0.2)[1] + 12), "n",
             size=9, fill=INK, anchor="middle")
    svg.text((cam(-1.0, 0.5, 0.4)[0], cam(-1.0, 0.5, 0.4)[1]), "E", size=13,
             fill=INK)
    svg.text((cam(-1.2, 0.85, -0.85)[0] - 4, cam(-1.2, 0.85, -0.85)[1] + 18),
             "S", size=11, fill=SOFT, anchor="end")

    cam2 = Cam((252, 174), 44)
    face_pts = [(0, 0, -0.55), (0, 0.8, -0.55), (0, 0.8, 0.55), (0, 0, 0.55)]
    svg.polygon([cam2(*q) for q in face_pts], fill=LIGHT, stroke=INK, width=1.2)
    arrow3(svg, cam2, (0, 0.4, 0), (-0.95, 0.4, 0), stroke=INK, width=1.2, size=7)
    arrow3(svg, cam2, (0, 0.4, 0), (0.95, 0.4, 0), stroke=INK, width=1.2, size=7)
    svg.text((cam2(-0.95, 0.4, 0)[0] - 4, cam2(-0.95, 0.4, 0)[1] - 4), "n",
             size=10, fill=INK, anchor="end")
    svg.text((cam2(0.95, 0.4, 0)[0] + 4, cam2(0.95, 0.4, 0)[1] - 4), "−n",
             size=10, fill=INK)
    svg.text((cam2(0, 0.4, -0.62)[0], cam2(0, 0.4, -0.62)[1] + 18),
             "the flux cancels", size=9, fill=SOFT, anchor="middle")
    return svg


# --- flux ------------------------------------------------------------------


def flux_integrals_1():
    svg = Svg(
        296, 254,
        "Flow through a small oriented patch",
        "A slanted flow cylinder built on a small patch, with the velocity, the "
        "normal, the angle between them, and the signed volume formula.",
    )
    cam = Cam((146, 172), 62)
    base = [(-0.95, -0.25, 0.0), (0.05, -0.72, 0.0), (0.95, -0.1, 0.0),
            (-0.05, 0.42, 0.0)]
    v = unit((0.42, 0.0, 1.0))
    sweep = 1.15
    top = [add(q, mul(v, sweep)) for q in base]
    svg.polygon([cam(*q) for q in top], fill=LIGHT, stroke=FADE, width=1.0)
    for q, t in zip(base, top):
        svg.line(cam(*q), cam(*t), stroke=FADE, width=0.8, dash="3 3")
    svg.polygon([cam(*q) for q in base], fill=LIGHT, stroke=INK, width=1.3)
    centre = (0.0, -0.16, 0.0)
    n = unit((0.0, -0.25, 1.0))
    arrow3(svg, cam, centre, add(centre, mul(n, 1.05)), stroke=INK, width=1.2,
           size=8)
    label = cam(*add(centre, mul(n, 1.12)))
    svg.text((label[0] + 4, label[1]), "n", size=10, fill=INK)
    tip = add(centre, mul(v, 0.95))
    arrow3(svg, cam, centre, tip, stroke=SOFT, width=1.4, size=8)
    svg.text((cam(*tip)[0] + 5, cam(*tip)[1] + 4), "F", size=10, fill=SOFT)
    svg.angle(cam(*centre), 26, 45, 90, "θ", label_radius=38, size=10)
    svg.text((148, 244), "signed volume  =  (F · n) ΔS", size=10, fill=SOFT,
             anchor="middle")
    triad(svg, (24, 230), scale=22)
    return svg




def flux_integrals_2():
    svg = Svg(
        322, 232,
        "Equal flux through spheres of different radii",
        "Two concentric spheres of different radii around a point source, both "
        "carrying flux four pi, and a separate closed surface away from the "
        "source carrying zero flux.",
    )
    cam = Cam((96, 118), 34)
    sphere(svg, cam, (0, 0, 0), 1.62, stroke=AXIS, width=0.9)
    sphere(svg, cam, (0, 0, 0), 0.98, stroke=INK, width=1.1)
    svg.dot(cam(0, 0, 0), r=2.8)
    for radius in (0.98, 1.62):
        for k in range(8):
            a = 2 * math.pi * k / 8 + 0.3
            base = (radius * math.cos(a), radius * math.sin(a), 0.0)
            arrow3(svg, cam, base, mul(unit(base), radius + 0.3), stroke=SOFT,
                   width=0.9, size=6)
    svg.text((30, 200), "S₁: flux 4π", size=9, fill=INK)
    svg.text((30, 214), "S₂: flux 4π", size=9, fill=SOFT)

    cam2 = Cam((252, 122), 34)
    sphere(svg, cam2, (0, 0, 0), 1.05, stroke=INK, width=1.1)
    for k in range(8):
        a = 2 * math.pi * k / 8 + 0.9
        base = (1.05 * math.cos(a), 1.05 * math.sin(a), 0.0)
        arrow3(svg, cam2, mul(unit(base), 0.66), base, stroke=SOFT, width=0.9,
               size=6)
        arrow3(svg, cam2, base, mul(unit(base), 1.44), stroke=SOFT, width=0.9,
               size=6)
    svg.text((cam2(0, 0, 0)[0], cam2(0, 0, 0)[1] + 4), "0", size=11, fill=INK,
             anchor="middle")
    svg.text((252, 200), "no source", size=9, fill=SOFT, anchor="middle")
    svg.text((252, 214), "flux 0", size=9, fill=SOFT, anchor="middle")
    return svg
def flux_integrals_3():
    svg = Svg(
        316, 268,
        "Divergence as net outward flux per unit volume",
        "A small box with a stronger field leaving the right and top faces than "
        "entering the left and bottom faces, outward normals on two faces, and "
        "the divergence as a limit.",
    )
    cam = Cam((156, 162), 58)
    lo, hi = (-0.7, -0.5, -0.62), (0.7, 0.5, 0.62)
    draw_box(svg, cam, lo, hi,
             fills={"front": LIGHT, "right": LIGHT, "top": LIGHT})
    arrow3(svg, cam, (-1.85, 0, 0.3), (-0.74, 0, 0.3), stroke=FADE, width=1.0,
           size=7)
    arrow3(svg, cam, (0.74, 0, 0.3), (2.05, 0, 0.3), stroke=INK, width=1.6, size=9)
    arrow3(svg, cam, (0, 0, -1.55), (0, 0, -0.68), stroke=FADE, width=1.0, size=7)
    arrow3(svg, cam, (0, 0, 0.68), (0, 0, 1.55), stroke=INK, width=1.6, size=9)
    arrow3(svg, cam, (0.7, 0, 0.0), (1.42, 0, 0.0), stroke=INK, width=1.1, size=7)
    svg.text((cam(1.42, 0, 0)[0] + 5, cam(1.42, 0, 0)[1] - 3), "n", size=9,
             fill=INK)
    arrow3(svg, cam, (0, 0, 0.62), (0, 0, 1.1), stroke=INK, width=1.1, size=7)
    svg.text((cam(0, 0, 1.1)[0] + 6, cam(0, 0, 1.1)[1]), "n", size=9, fill=INK)
    svg.text((158, 260), "div F  =  net outward flux / volume", size=9,
             fill=SOFT, anchor="middle")
    triad(svg, (24, 240), scale=22)
    return svg


# --- line integrals --------------------------------------------------------


def line_integrals_1():
    svg = Svg(
        292, 250,
        "A vector field resolved along a curve",
        "At a point P of an oriented curve C the field F splits into a "
        "tangential part F · T, which the line integral weights by the arc "
        "element, and a normal part that contributes nothing.",
    )
    p = Panel((44, 24, 200, 168), (-0.2, 3.6), (-0.15, 2.9))
    curve = lambda t: (t, 1.55 + 0.55 * math.sin(t * 1.15) - 0.22 * t)
    pts = [p(*curve(x)) for x in _linspace(0.35, 3.25, 80)]
    svg.smooth(pts, stroke=INK, width=1.6)
    svg.head(pts[-1], (pts[-1][0] - pts[-3][0], pts[-1][1] - pts[-3][1]), size=8)
    axes2d(svg, p, (0, 3.5), (0, 2.8), origin=(0, 0))
    t0 = 1.7
    point = p(*curve(t0))
    svg.dot(point, r=2.8)
    svg.text((point[0] + 5, point[1] - 6), "P", size=11, fill=INK)
    svg.text((pts[30][0] - 12, pts[30][1] - 10), "C", size=12, fill=INK)
    slope = (curve(t0 + 0.01)[1] - curve(t0 - 0.01)[1]) / 0.02
    tdir = (1.0, slope)
    n = math.hypot(*tdir)
    tdir = (tdir[0] / n, tdir[1] / n)
    arrow_at(svg, point, (tdir[0] * 54, -tdir[1] * 54), stroke=SOFT, width=1.2,
             size=8)
    svg.text((point[0] + tdir[0] * 62 - 4, point[1] - tdir[1] * 62), "T", size=10,
             fill=SOFT)
    fdir = unit((0.82, 0.36))
    arrow_at(svg, point, (fdir[0] * 70, -fdir[1] * 70), stroke=INK, width=1.5,
             size=9)
    svg.text((point[0] + fdir[0] * 78, point[1] - fdir[1] * 78 - 2), "F", size=11,
             fill=INK)
    fdot = fdir[0] * tdir[0] + fdir[1] * tdir[1]
    arrow_at(svg, point, (tdir[0] * 70 * fdot, -tdir[1] * 70 * fdot), stroke=INK,
             width=2.4, size=9)
    normal = (-tdir[1], tdir[0])
    ncomp = fdir[0] * normal[0] + fdir[1] * normal[1]
    arrow_at(svg, point, (normal[0] * 70 * ncomp, -normal[1] * 70 * ncomp),
             stroke=FADE, width=1.2, size=8, tail=abs(fdot) * 70)
    svg.text((point[0] + normal[0] * 16 - 26, point[1] - normal[1] * 16 - 6),
             "F · T", size=10, fill=INK)
    return svg



def line_integrals_3():
    svg = Svg(
        284, 258,
        "A conservative field, level curves and path independence",
        "Level curves of a potential f, gradient arrows crossing them at right "
        "angles, and two paths from A on f = c1 to B on f = c3, both giving the "
        "same integral.",
    )
    p = Panel((50, 24, 194, 172), (-0.75, 1.95), (-0.75, 1.95), equal=True)
    axes2d(svg, p, (0, 1.9), (0, 1.9), origin=(0, 0))
    centre = (0.05, 0.0)
    span = (-48, 84)
    for radius, name in ((0.55, "c₁"), (1.15, "c₂"), (1.75, "c₃")):
        pts = [p(centre[0] + radius * math.cos(math.radians(a)),
                 centre[1] + radius * math.sin(math.radians(a)))
               for a in _linspace(span[0], span[1], 60)]
        svg.polyline(pts, stroke=AXIS, width=1.0)
        end = pts[-1]
        svg.text((end[0] - 2, end[1] + 14), name, size=9, fill=SOFT, anchor="middle")
    for a_deg in (-30, 12, 54):
        a = math.radians(a_deg)
        for radius in (0.72, 1.45):
            base = (centre[0] + radius * math.cos(a), centre[1] + radius * math.sin(a))
            arrow_at(svg, p(*base), (math.cos(a) * 22, -math.sin(a) * 22),
                     stroke=FADE, width=1.0, size=6)
    A = (centre[0] + 0.55 * math.cos(math.radians(-52)),
         centre[1] + 0.55 * math.sin(math.radians(-52)))
    B = (centre[0] + 1.75 * math.cos(math.radians(72)),
         centre[1] + 1.75 * math.sin(math.radians(72)))
    svg.smooth([p(A[0] + (B[0] - A[0]) * t,
                  A[1] + (B[1] - A[1]) * t + 0.26 * math.sin(math.pi * t))
                for t in _linspace(0, 1, 40)], stroke=INK, width=1.4)
    svg.smooth([p(A[0] + (B[0] - A[0]) * t,
                  A[1] + (B[1] - A[1]) * t - 0.22 * math.sin(math.pi * t))
                for t in _linspace(0, 1, 40)], stroke=INK, width=1.4, dash="5 3")
    svg.dot(p(*A), r=2.6)
    svg.dot(p(*B), r=2.6)
    svg.text((p(*A)[0] - 6, p(*A)[1] - 4), "A", size=11, fill=INK, anchor="end")
    svg.text((p(*B)[0] + 5, p(*B)[1] - 4), "B", size=11, fill=INK)
    svg.text((150, 244), "both paths give the same integral", size=9,
             fill=SOFT, anchor="middle")
    return svg
def fundamental_theorem_1():
    svg = Svg(
        292, 250,
        "A gradient integral as an endpoint difference",
        "An oriented curve from A to B crossing three level curves of a "
        "potential, with the tangent, the gradient and the projected gradient at "
        "one point.",
    )
    p = Panel((46, 24, 196, 168), (-0.15, 3.4), (-0.15, 2.7))
    axes2d(svg, p, (0, 3.3), (0, 2.6), origin=(0, 0))
    curve = lambda t: (0.35 + 2.9 * t, 0.55 + 1.45 * t + 0.42 * math.sin(3.0 * t))
    pts = [p(*curve(t)) for t in _linspace(0, 1, 70)]
    for s in (0.2, 0.5, 0.8):
        base = curve(s)
        svg.smooth([p(base[0] - 0.55 * math.cos(a), base[1] + 0.5 * math.sin(a))
                    for a in _linspace(-1.1, 1.1, 30)], stroke=AXIS, width=0.9)
    svg.smooth(pts, stroke=INK, width=1.6)
    svg.head(pts[-1], (pts[-1][0] - pts[-3][0], pts[-1][1] - pts[-3][1]), size=8)
    A, B = pts[0], pts[-1]
    svg.dot(A, r=2.6)
    svg.dot(B, r=2.6)
    svg.text((A[0] - 4, A[1] + 14), "A", size=11, fill=INK, anchor="end")
    svg.text((B[0] + 4, B[1] - 8), "B", size=11, fill=INK)
    dot = p(*curve(0.45))
    svg.dot(dot, r=2.6)
    grad = unit((0.55, 0.63))
    arrow_at(svg, dot, (grad[0] * 62, -grad[1] * 62), stroke=SOFT, width=1.3,
             size=8)
    svg.text((dot[0] + grad[0] * 70, dot[1] - grad[1] * 70), "∇f", size=10,
             fill=SOFT)
    tang = unit((1.0, 0.5))
    arrow_at(svg, dot, (tang[0] * 56, -tang[1] * 56), stroke=INK, width=1.2,
             size=8)
    svg.text((dot[0] + tang[0] * 64, dot[1] - tang[1] * 64 + 4), "T", size=10,
             fill=INK)
    proj = vdot(grad, tang)
    arrow_at(svg, dot, (tang[0] * 62 * proj, -tang[1] * 62 * proj), stroke=INK,
             width=2.4, size=8)
    svg.text((p(1.9, 0.05)[0], p(1.9, 0.05)[1]), "f(B) − f(A)", size=11,
             fill=INK, anchor="middle")
    return svg


def fundamental_theorem_2():
    svg = Svg(
        306, 240,
        "Telescoping potential differences along a polygonal path",
        "A three-segment path from A to B with intermediate points, beside a "
        "column of potential differences in which the interior values cancel.",
    )
    p = Panel((38, 24, 148, 148), (-0.2, 2.5), (-0.2, 2.5))
    axes2d(svg, p, (0, 2.4), (0, 2.4), origin=(0, 0))
    nodes = [(0.25, 0.3), (1.05, 1.55), (1.6, 0.62), (2.25, 1.95)]
    names = ["A", "P₁", "P₂", "B"]
    for i in range(len(nodes) - 1):
        a, b = nodes[i], nodes[i + 1]
        svg.arrow(p(*a), p(*b), stroke=INK, width=1.3, size=7.5)
    for (x, y), name in zip(nodes, names):
        svg.dot(p(x, y), r=2.6)
        svg.text((p(x, y)[0] + 6, p(x, y)[1] - 6), name, size=10, fill=INK)
    lines = ["f(P₁) − f(A)", "f(P₂) − f(P₁)", "f(B) − f(P₂)"]
    x0 = 206
    for i, line in enumerate(lines):
        svg.text((x0, 62 + 26 * i), line, size=10, fill=SOFT)
    svg.line((x0, 78), (x0 + 92, 78), stroke=AXIS, width=0.8)
    svg.line((x0, 148), (x0 + 92, 148), stroke=AXIS, width=0.8)
    svg.text((x0, 172), "f(B) − f(A)", size=11, fill=INK)
    return svg


def fundamental_theorem_3():
    svg = Svg(
        292, 226,
        "Two semicircles between the same endpoints with opposite integrals",
        "The upper and lower semicircles of the unit circle from (1,0) to "
        "(-1,0), with counterclockwise field arrows and the integrals pi and "
        "minus pi.",
    )
    p = Panel((62, 24, 168, 148), (-1.5, 1.5), (-1.05, 1.05), equal=True)
    axes2d(svg, p, (0, 1.45), (0, 1.0), origin=(0, 0))
    svg.line(p(-1.45, 0), p(0, 0), stroke=AXIS, width=1.0)
    upper = [p(math.cos(math.radians(a)), math.sin(math.radians(a)))
             for a in _linspace(0, 180, 60)]
    lower = [p(math.cos(math.radians(a)), math.sin(math.radians(a)))
             for a in _linspace(180, 360, 60)]
    svg.polyline(upper, stroke=INK, width=1.5)
    svg.polyline(lower, stroke=SOFT, width=1.5, dash="5 3")
    for pts, color in ((upper, INK), (lower, SOFT)):
        for k in (12, 30):
            svg.head(pts[k + 1], (pts[k + 1][0] - pts[k][0],
                                  pts[k + 1][1] - pts[k][1]), size=8, fill=color)
    svg.dot(p(1, 0), r=2.8)
    svg.dot(p(-1, 0), r=2.8)
    svg.text((p(1, 0)[0] + 6, p(1, 0)[1] + 14), "(1, 0)", size=9, fill=SOFT)
    svg.text((p(-1, 0)[0] - 6, p(-1, 0)[1] + 14), "(−1, 0)", size=9, fill=SOFT,
             anchor="end")
    svg.text((p(0, 0.62)[0] - 10, p(0, 0.62)[1]), "π", size=11, fill=INK)
    svg.text((p(0, -0.68)[0] - 10, p(0, -0.68)[1]), "−π", size=11, fill=SOFT)
    return svg


# --- curves in space -------------------------------------------------------


def vector_valued_functions_1():
    svg = Svg(
        300, 268,
        "A two-turn helix above its circular projection",
        "A helix r(t) = (a cos t, a sin t, b t) for two turns, its projection "
        "circle in the plane z = 0, and the vertical rise 2 pi b of one turn.",
    )
    cam = Cam((148, 214), 46)
    a, b = 0.85, 0.30
    helix = [cam(a * math.cos(t), a * math.sin(t), b * t)
             for t in _linspace(0, 4 * math.pi, 180)]
    svg.polyline(helix, stroke=INK, width=1.4)
    ring = circle3(cam, (0, 0, 0), a, "z", steps=96)
    svg.polyline(ring, stroke=SOFT, width=0.9, dash="3 3")
    for t in (0.0, math.pi):
        svg.line(cam(a * math.cos(t), a * math.sin(t), 0),
                 cam(a * math.cos(t), a * math.sin(t), b * 2 * math.pi),
                 stroke=FADE, width=0.8)
    svg.arrow(cam(a, 0, 0), cam(a, 0, b * 4 * math.pi), stroke=SOFT, width=1.0,
              size=7)
    svg.text((cam(a, 0, b * 2 * math.pi)[0] + 8, cam(a, 0, b * 2 * math.pi)[1]),
             "2πb", size=10, fill=SOFT)
    svg.dot(cam(a, 0, 0), r=2.2)
    svg.text((cam(a, 0, 0)[0] + 6, cam(a, 0, 0)[1] + 12), "a", size=9, fill=SOFT)
    triad(svg, (24, 248), scale=22)
    return svg


def vector_valued_functions_2():
    svg = Svg(
        280, 240,
        "Secant vectors approaching the tangent vector",
        "A smooth curve through P with secant vectors from P to nearby points Q, "
        "and the tangent vector at P, which is their limiting direction.",
    )
    p = Panel((40, 24, 196, 160), (-0.15, 2.6), (-0.15, 2.2))
    axes2d(svg, p, (0, 2.5), (0, 2.1), origin=(0, 0))
    curve = lambda t: (0.18 + 2.2 * t, 1.9 - 1.35 * t * t + 0.22 * t)
    pts = [p(*curve(t)) for t in _linspace(0, 1, 60)]
    svg.smooth(pts, stroke=INK, width=1.6)
    P = p(*curve(0.18))
    svg.dot(P, r=2.8)
    svg.text((P[0] - 12, P[1] + 4), "P", size=11, fill=INK)
    for t, name in ((0.45, "Q₁"), (0.68, "Q₂"), (0.9, "Q₃")):
        Q = p(*curve(t))
        svg.line(P, Q, stroke=FADE, width=0.9, dash="3 3")
        svg.dot(Q, r=2.2, fill=SOFT)
        svg.text((Q[0] + 5, Q[1] - 4), name, size=9, fill=SOFT)
    slope = (curve(0.19)[1] - curve(0.17)[1]) / 0.02
    arrow_at(svg, P, (52, -slope * 52 * (p.sy / p.sx)), stroke=INK, width=1.6,
             size=8)
    svg.text((P[0] + 56, P[1] - slope * 56 * (p.sy / p.sx)), "r′(t)", size=10,
             fill=INK)
    return svg


def vector_valued_functions_3():
    svg = Svg(
        322, 250,
        "One turn of a helix unrolled into a right triangle",
        "One helical turn of radius a and pitch 2 pi b, and the same turn cut "
        "open and laid flat as the hypotenuse of a right triangle.",
    )
    cam = Cam((78, 162), 40)
    a, b = 0.8, 0.34
    helix = [cam(a * math.cos(t), a * math.sin(t), b * t)
             for t in _linspace(0, 2 * math.pi, 120)]
    svg.polyline(helix, stroke=INK, width=1.4)
    svg.polyline(circle3(cam, (0, 0, 0), a, "z", steps=72), stroke=AXIS,
                 width=0.9, dash="3 3")
    svg.polyline(circle3(cam, (0, 0, b * 2 * math.pi), a, "z", steps=72),
                 stroke=AXIS, width=0.9)
    svg.dot(cam(a, 0, 0), r=2.2)
    svg.dot(cam(a, 0, b * 2 * math.pi), r=2.2)
    triad(svg, (24, 230), scale=20)

    p = Panel((196, 86, 108, 80), (-0.15, 5.4), (-0.15, 2.4))
    base_x = 2 * math.pi * a
    rise = 2 * math.pi * b
    svg.polygon([p(0, 0), p(base_x, 0), p(base_x, rise)], fill=LIGHT,
                stroke="none")
    svg.line(p(0, 0), p(base_x, 0), stroke=INK, width=1.2)
    svg.line(p(base_x, 0), p(base_x, rise), stroke=INK, width=1.2)
    svg.line(p(0, 0), p(base_x, rise), stroke=INK, width=1.5)
    svg.text((p(base_x / 2, 0)[0], p(base_x / 2, 0)[1] + 16), "2πa", size=10,
             fill=SOFT, anchor="middle")
    svg.text((p(base_x, rise / 2)[0] + 6, p(base_x, rise / 2)[1]), "2πb",
             size=10, fill=SOFT)
    svg.text((p(base_x * 0.42, rise * 0.34)[0], p(base_x * 0.42, rise * 0.34)[1]),
             "L", size=11, fill=INK)
    return svg


def conservative_vector_fields_2():
    svg = Svg(
        276, 254,
        "Two paths between the same two level curves",
        "Two differently shaped paths from A on the innermost level curve to B "
        "on the outermost, each crossing the middle level curve once, annotated "
        "with equal line integrals.",
    )
    p = Panel((50, 24, 182, 168), (-0.15, 2.55), (-0.1, 2.35), equal=True)
    axes2d(svg, p, (0, 2.5), (0, 2.3), origin=(0, 0))
    centre = (1.16, 1.1)
    for radius, name in ((0.5, "c₁"), (1.02, "c₂"), (1.55, "c₃")):
        pts = [p(centre[0] + radius * math.cos(math.radians(a)),
                 centre[1] + radius * math.sin(math.radians(a)))
               for a in _linspace(55, 215, 70)]
        svg.polyline(pts, stroke=AXIS, width=1.0)
        svg.text((pts[-1][0] - 5, pts[-1][1] + 4), name, size=9, fill=SOFT,
                 anchor="end")
    A = (centre[0] + 0.5 * math.cos(math.radians(205)),
         centre[1] + 0.5 * math.sin(math.radians(205)))
    B = (centre[0] + 1.55 * math.cos(math.radians(35)),
         centre[1] + 1.55 * math.sin(math.radians(35)))
    upper = [p(A[0] + (B[0] - A[0]) * t,
               A[1] + (B[1] - A[1]) * t + 0.55 * math.sin(math.pi * t))
             for t in _linspace(0, 1, 40)]
    lower = [p(A[0] + (B[0] - A[0]) * t,
               A[1] + (B[1] - A[1]) * t - 0.45 * math.sin(math.pi * t))
             for t in _linspace(0, 1, 40)]
    svg.polyline(upper, stroke=INK, width=1.4)
    svg.polyline(lower, stroke=SOFT, width=1.4, dash="5 3")
    svg.dot(p(*A), r=2.6)
    svg.dot(p(*B), r=2.6)
    svg.text((p(*A)[0] - 6, p(*A)[1] + 13), "A", size=10, fill=INK, anchor="end")
    svg.text((p(*B)[0] + 6, p(*B)[1] + 2), "B", size=10, fill=INK)
    svg.text((138, 244), "both paths give f(B) − f(A)", size=9, fill=SOFT,
             anchor="middle")
    return svg


FIGURES = {
    "conservative-vector-fields-2": conservative_vector_fields_2,
    "vector-fields-1": vector_fields_1,
    "vector-fields-2": vector_fields_2,
    "curl-1": curl_1,
    "curl-2": curl_2,
    "curl-3": curl_3,
    "divergence-1": divergence_1,
    "divergence-2": divergence_2,
    "divergence-3": divergence_3,
    "conservative-vector-fields-1": conservative_vector_fields_1,
    "flux-integrals-1": flux_integrals_1,
    "flux-integrals-2": flux_integrals_2,
    "flux-integrals-3": flux_integrals_3,
    "line-integrals-1": line_integrals_1,
    "line-integrals-3": line_integrals_3,
    "fundamental-theorem-for-line-integrals-1": fundamental_theorem_1,
    "fundamental-theorem-for-line-integrals-2": fundamental_theorem_2,
    "fundamental-theorem-for-line-integrals-3": fundamental_theorem_3,
    "vector-valued-functions-1": vector_valued_functions_1,
    "vector-valued-functions-2": vector_valued_functions_2,
    "vector-valued-functions-3": vector_valued_functions_3,
}
