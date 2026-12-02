"""Figures about surfaces: parametric patches, surface integrals and
tangent planes."""

import math

from svgkit import (
    AXIS, FADE, INK, LIGHT, SOFT, Cam, Panel, Svg, _linspace, arrow3, arrow_at,
    at, axes2d, circle3, contour_lines, curve3, draw_contours, face, line3, mul,
    region_fill, sphere, triad, unit, add, sub, cross, dot as vdot,
)


def parametric_surfaces_1():
    svg = Svg(
        316, 214,
        "A parameter rectangle mapped to a surface patch",
        "A small rectangle in the uv-plane mapped to a curved patch, where the "
        "tangent vectors span a shaded parallelogram and the cross product is "
        "normal to the surface.",
    )
    left = Panel((24, 30, 92, 120), (-0.15, 1.15), (-0.15, 1.55))
    axes2d(svg, left, (0, 1.1), (0, 1.5), origin=(0, 0), size=10,
           labels=("u", "v"))
    region_fill(svg, left, [(0.28, 0.42), (0.78, 0.42), (0.78, 1.1), (0.28, 1.1)])
    svg.polygon([left(0.28, 0.42), left(0.78, 0.42), left(0.78, 1.1),
                 left(0.28, 1.1)], fill="none", stroke=INK, width=1.2)
    svg.text((left(0.42, 1.28)[0], left(0.42, 1.28)[1]), "D", size=11, fill=SOFT)

    cam = Cam((214, 158), 84)
    sigma = lambda u, v: (u - 0.5, v - 0.5,
                          0.55 - 0.90 * ((u - 0.5) ** 2 + (v - 0.5) ** 2))
    u0, u1, v0, v1 = 0.1, 1.0, 0.05, 0.95
    for i in range(5):
        u = u0 + (u1 - u0) * i / 4
        svg.polyline([cam(*sigma(u, v)) for v in _linspace(v0, v1, 26)],
                     stroke=FADE, width=0.8)
    for j in range(5):
        v = v0 + (v1 - v0) * j / 4
        svg.polyline([cam(*sigma(u, v)) for u in _linspace(u0, u1, 26)],
                     stroke=FADE, width=0.8)
    su, sv_ = 0.46, 0.52
    corner = sigma(su, sv_)
    du = sigma(su + 0.30, sv_)
    dv = sigma(su, sv_ + 0.30)
    duu = sigma(su + 0.30, sv_ + 0.30)
    svg.polygon([cam(*corner), cam(*du), cam(*duu), cam(*dv)], fill=LIGHT,
                stroke=INK, width=1.0)
    arrow3(svg, cam, corner, du, stroke=INK, width=1.1, size=7)
    arrow3(svg, cam, corner, dv, stroke=INK, width=1.1, size=7)
    tv = sub(du, corner)
    tw = sub(dv, corner)
    n = unit(cross(tv, tw))
    arrow3(svg, cam, corner, add(corner, mul(n, 0.8)), stroke=SOFT, width=1.2,
           size=7.5)
    svg.text((cam(*add(corner, mul(n, 0.86)))[0] + 3,
              cam(*add(corner, mul(n, 0.86)))[1]), "σᵤ × σᵥ", size=9, fill=SOFT)
    svg.text((cam(*du)[0] + 6, cam(*du)[1] + 13), "σᵤ", size=9, fill=INK)
    svg.text((cam(*dv)[0] - 18, cam(*dv)[1] - 4), "σᵥ", size=9, fill=INK)
    svg.text((cam(*sigma(0.08, 0.08))[0] - 6, cam(*sigma(0.08, 0.08))[1] + 14),
             "σ(u, v)", size=10, fill=SOFT, anchor="end")
    triad(svg, (24, 196), scale=20)
    return svg


def parametric_surfaces_2():
    svg = Svg(
        286, 272,
        "A sphere coordinate grid and its polar degeneracy",
        "A sphere with selected meridians and parallels, the polar angle "
        "measured from the positive z-axis, the poles marked, and a note that "
        "the cross product vanishes at both poles.",
    )
    cam = Cam((140, 176), 74)
    radius = 1.0
    sphere(svg, cam, (0, 0, 0), radius, stroke=AXIS, width=0.9)
    for k in range(6):
        a = math.pi * k / 6
        svg.polyline(circle3(cam, (0, 0, 0), radius, "x", steps=80, a0=0,
                             a1=360), stroke="none", width=0)
    for k in range(4):
        th = math.pi * k / 4
        pts = []
        for i in range(73):
            t = 2 * math.pi * i / 72
            pts.append(cam(radius * math.sin(t) * math.cos(th),
                           radius * math.sin(t) * math.sin(th),
                           radius * math.cos(t)))
        svg.polyline(pts, stroke=INK if k == 0 else FADE,
                     width=1.2 if k == 0 else 0.8)
    for s in (-0.75, -0.35, 0.0, 0.35, 0.75):
        z = radius * s
        rr = math.sqrt(max(0.0, radius * radius - z * z))
        svg.polyline(circle3(cam, (0, 0, z), rr, "z", steps=72),
                     stroke=FADE, width=0.8)
    svg.polyline(circle3(cam, (0, 0, 0), radius, "z", steps=90), stroke=INK,
                 width=1.2)
    svg.line(cam(0, 0, 0), cam(0, 0, 1.32), stroke=AXIS, width=1.0)
    svg.arrow(cam(0, 0, 0), cam(0, 0, 1.36), stroke=AXIS, width=1.0, size=8)
    svg.line(cam(0, 0, 0), cam(radius * math.sin(math.radians(46)), 0,
                               radius * math.cos(math.radians(46))),
             stroke=INK, width=1.1)
    svg.polyline([cam(0.42 * math.sin(math.radians(a)), 0,
                      0.42 * math.cos(math.radians(a)))
                  for a in _linspace(0, 46, 30)], stroke=SOFT, width=0.9)
    svg.text((cam(0.5 * math.sin(math.radians(20)), 0,
                  0.5 * math.cos(math.radians(20)))[0] - 12,
              cam(0.5 * math.sin(math.radians(20)), 0,
                  0.5 * math.cos(math.radians(20)))[1] + 3), "φ", size=11,
             fill=SOFT)
    svg.text((cam(0, 0, 1.36)[0] + 4, cam(0, 0, 1.36)[1]), "z", size=10,
             fill=AXIS)
    for z, name, dx, dy in ((1.0, "north pole", -10, -8),
                            (-1.0, "south pole", -10, 16)):
        svg.dot(cam(0, 0, z), r=2.6)
        svg.text((cam(0, 0, z)[0] + dx, cam(0, 0, z)[1] + dy), name, size=9,
                 fill=INK, anchor="end")
    svg.text((140, 258), "σᵤ × σᵥ = 0 at both poles", size=9, fill=SOFT,
             anchor="middle")
    triad(svg, (24, 250), scale=20)
    return svg


def parametric_surfaces_3():
    svg = Svg(
        300, 250,
        "A Möbius band has no continuous normal",
        "A Möbius band with a dashed centre path carrying a normal once around "
        "the strip, returning as its negative on the other side.",
    )
    cam = Cam((150, 160), 74)
    R, w = 1.0, 0.34
    mobius = lambda t, s: ((R + s * math.cos(t / 2)) * math.cos(t),
                           (R + s * math.cos(t / 2)) * math.sin(t),
                           s * math.sin(t / 2))
    for i in range(13):
        t = 2 * math.pi * i / 12
        svg.polyline([cam(*mobius(t, s)) for s in _linspace(-w, w, 12)],
                     stroke=FADE, width=0.8)
    for j in range(5):
        s = -w + 2 * w * j / 4
        svg.polyline([cam(*mobius(t, s)) for t in _linspace(0, 2 * math.pi, 120)],
                     stroke=INK, width=1.0)
    svg.polyline([cam(*mobius(t, 0.0)) for t in _linspace(0, 2 * math.pi, 120)],
                 stroke=SOFT, width=0.9, dash="4 3")
    normal = lambda t: (-math.sin(t / 2) * math.cos(t),
                        -math.sin(t / 2) * math.sin(t),
                        math.cos(t / 2))
    for t in (0.9, 3.6):
        base = mobius(t, 0.0)
        n = normal(t)
        arrow3(svg, cam, base, add(base, mul(n, 0.42)), stroke=INK, width=1.1,
               size=6.5)
    ends = (cam(*mobius(0.0, 0.0)), cam(*mobius(2 * math.pi - 1e-6, 0.0)))
    svg.text((ends[0][0] - 6, ends[0][1] + 14), "n", size=9, fill=INK,
             anchor="end")
    svg.text((140, 228), "the same normal comes back negated", size=9, fill=SOFT,
             anchor="middle")
    triad(svg, (24, 226), scale=20)
    return svg


def surface_integrals_1():
    svg = Svg(
        288, 262,
        "A curved surface partitioned into area patches",
        "A curved surface divided into a three by three grid, one patch shaded "
        "and labelled with its area and a sample point, illustrating the "
        "Riemann sum for a scalar surface integral.",
    )
    cam = Cam((144, 190), 84)
    f = lambda x, y: 0.6 - 0.30 * (x * x + y * y)
    for i in range(4):
        x = -0.9 + 1.8 * i / 3
        svg.polyline([cam(x, y, f(x, y)) for y in _linspace(-0.9, 0.9, 30)],
                     stroke=FADE, width=0.8)
    for j in range(4):
        y = -0.9 + 1.8 * j / 3
        svg.polyline([cam(x, y, f(x, y)) for x in _linspace(-0.9, 0.9, 30)],
                     stroke=FADE, width=0.8)
    x0, x1, y0, y1 = -0.3, 0.3, 0.3, 0.9
    svg.polygon([cam(x0, y0, f(x0, y0)), cam(x1, y0, f(x1, y0)),
                 cam(x1, y1, f(x1, y1)), cam(x0, y1, f(x0, y1))], fill=LIGHT,
                stroke=INK, width=1.1)
    svg.dot(cam(0.0, 0.6, f(0.0, 0.6)), r=2.2)
    svg.text((cam(0.0, 0.6, f(0.0, 0.6))[0] + 6,
              cam(0.0, 0.6, f(0.0, 0.6))[1] - 4), "(u*, v*)", size=9, fill=INK)
    svg.text((cam(0.55, 0.62, f(0.55, 0.62))[0] + 4,
              cam(0.55, 0.62, f(0.55, 0.62))[1] + 4), "ΔS ij", size=9, fill=SOFT)
    triad(svg, (24, 244), scale=20)
    return svg



def surface_integrals_2():
    svg = Svg(
        292, 262,
        "A surface element and its projection on the xy-plane",
        "A tilted surface element on a graph above its rectangular projection, "
        "with the upward normal, the angle to the vertical, and the area factor.",
    )
    cam = Cam((146, 150), 62)
    plane = lambda x, y: 0.62 + 0.26 * x - 0.16 * y
    px0, px1, py0, py1 = -0.62, 0.62, -0.55, 0.55
    patch = [(px0, py0), (px1, py0), (px1, py1), (px0, py1)]
    svg.polygon([cam(x, y, 0.0) for x, y in patch], fill=LIGHT, stroke=INK,
                width=1.0)
    svg.polygon([cam(x, y, plane(x, y)) for x, y in patch], fill=LIGHT,
                stroke=INK, width=1.3)
    for x, y in patch:
        svg.line(cam(x, y, 0.0), cam(x, y, plane(x, y)), stroke=FADE, width=0.7,
                 dash="3 3")
    centre = (0.0, 0.0, plane(0.0, 0.0))
    arrow3(svg, cam, centre, add(centre, (0, 0, 0.62)), stroke=INK, width=1.3,
           size=8)
    tip = cam(*add(centre, (0, 0, 0.7)))
    svg.text((tip[0] + 4, tip[1]), "n", size=10, fill=INK)
    svg.polyline([cam(0.0, 0.0, plane(0, 0)),
                  cam(0.0, 0.0, plane(0, 0) + 0.45)], stroke=FADE, width=0.8)
    svg.angle(cam(*centre), 26, 90, 104, "γ", label_radius=38, size=9)
    svg.text((146, 248), "ΔS = ΔA / cos γ", size=10, fill=SOFT, anchor="middle")
    triad(svg, (22, 240), scale=20)
    return svg
def surface_integrals_3():
    svg = Svg(
        292, 252,
        "The normal component and the sign of the flux",
        "An oriented curved patch with the normal at its centre and three equal "
        "field arrows: one along the normal, counted positive; one against it, "
        "counted negative; one tangent, counted zero.",
    )
    cam = Cam((146, 178), 86)
    f = lambda x, y: 0.42 - 0.26 * (x * x + y * y)
    for i in range(5):
        x = -0.85 + 1.7 * i / 4
        svg.polyline([cam(x, y, f(x, y)) for y in _linspace(-0.85, 0.85, 26)],
                     stroke=FADE, width=0.8)
    for j in range(5):
        y = -0.85 + 1.7 * j / 4
        svg.polyline([cam(x, y, f(x, y)) for x in _linspace(-0.85, 0.85, 26)],
                     stroke=FADE, width=0.8)
    svg.circle(cam(0, 0, f(0, 0)), 12, stroke=INK, width=1.1)
    centre = (0.0, 0.0, f(0, 0))
    arrow3(svg, cam, centre, add(centre, (0, 0, 0.66)), stroke=INK, width=1.3,
           size=8)
    svg.text((cam(*add(centre, (0, 0, 0.72)))[0] + 4,
              cam(*add(centre, (0, 0, 0.72)))[1]), "n", size=10, fill=INK)
    arrow3(svg, cam, add(centre, (0, 0, 0.62)), add(centre, (0, 0, 1.42)),
           stroke=INK, width=1.5, size=8)
    arrow3(svg, cam, centre, add(centre, (0, 0, -0.72)), stroke=SOFT, width=1.5,
           size=8)
    arrow3(svg, cam, add(centre, (-0.95, 0.0, 0.0)),
           add(centre, (0.35, 0.0, 0.0)), stroke=FADE, width=1.5, size=8)
    svg.text((cam(*add(centre, (0, 0, 1.48)))[0] + 4,
              cam(*add(centre, (0, 0, 1.48)))[1]), "+", size=11, fill=INK)
    svg.text((cam(*add(centre, (0, 0, -0.8)))[0] + 4,
              cam(*add(centre, (0, 0, -0.8)))[1]), "−", size=11, fill=SOFT)
    svg.text((cam(*add(centre, (0.42, 0, 0)))[0],
              cam(*add(centre, (0.42, 0, 0)))[1] - 6), "0", size=11, fill=FADE)
    triad(svg, (24, 236), scale=20)
    return svg


def tangent_planes_and_linear_approximations_2():
    svg = Svg(
        296, 258,
        "Tangent plane and normal to a graph",
        "A surface z = f(x, y) near a point P, with its tangent plane, the two "
        "coordinate tangent lines in that plane, and the normal vector n.",
    )
    cam = Cam((148, 186), 88)
    f = lambda x, y: 0.55 - 0.22 * (x * x + y * y)
    for i in range(5):
        x = -0.85 + 1.7 * i / 4
        svg.polyline([cam(x, y, f(x, y)) for y in _linspace(-0.85, 0.85, 26)],
                     stroke=FADE, width=0.8)
    for j in range(5):
        y = -0.85 + 1.7 * j / 4
        svg.polyline([cam(x, y, f(x, y)) for x in _linspace(-0.85, 0.85, 26)],
                     stroke=FADE, width=0.8)
    ax, ay = 0.42, -0.28
    slope_x = -0.44 * ax
    slope_y = -0.44 * ay
    z0 = f(ax, ay)
    tangent = lambda x, y: z0 + slope_x * (x - ax) + slope_y * (y - ay)
    px0, px1, py0, py1 = ax - 0.55, ax + 0.55, ay - 0.55, ay + 0.55
    svg.polygon([cam(px0, py0, tangent(px0, py0)), cam(px1, py0, tangent(px1, py0)),
                 cam(px1, py1, tangent(px1, py1)), cam(px0, py1, tangent(px0, py1))],
                fill=LIGHT, stroke=INK, width=1.1)
    svg.line(cam(px0, ay, tangent(px0, ay)), cam(px1, ay, tangent(px1, ay)),
             stroke=SOFT, width=1.1)
    svg.line(cam(ax, py0, tangent(ax, py0)), cam(ax, py1, tangent(ax, py1)),
             stroke=SOFT, width=1.1)
    svg.dot(cam(ax, ay, z0), r=2.8)
    svg.text((cam(ax, ay, z0)[0] + 7, cam(ax, ay, z0)[1] - 5), "P", size=11,
             fill=INK)
    n = unit((-slope_x, -slope_y, 1.0))
    arrow3(svg, cam, (ax, ay, z0), add((ax, ay, z0), mul(n, 0.85)), stroke=INK,
           width=1.3, size=8)
    svg.text((cam(*add((ax, ay, z0), mul(n, 0.92)))[0] + 4,
              cam(*add((ax, ay, z0), mul(n, 0.92)))[1]), "n", size=10, fill=INK)
    svg.text((148, 248), "z − z₀ = fₓ(x − x₀) + f_y(y − y₀)", size=9,
             fill=SOFT, anchor="middle")
    triad(svg, (24, 244), scale=20)
    return svg


def tangent_planes_and_linear_approximations_4():
    svg = Svg(
        300, 268,
        "The gradient is normal to a level surface",
        "The sphere x squared plus y squared plus z squared equals 14 with its "
        "tangent plane at P = (1,2,3), the gradient (2,4,6) drawn as a normal, "
        "and a curve on the sphere whose tangent is perpendicular to it.",
    )
    cam = Cam((148, 156), 21)
    radius = math.sqrt(14.0)
    sphere(svg, cam, (0, 0, 0), radius, stroke=AXIS, width=1.0)
    svg.polyline(circle3(cam, (0, 0, 0), radius, "x", steps=80), stroke=FADE,
                 width=0.7)
    svg.polyline(circle3(cam, (0, 0, 0), radius, "z", steps=90), stroke=AXIS,
                 width=0.8)
    P = (1.0, 2.0, 3.0)
    n = unit(P)
    e1 = unit(cross(n, (0.0, 1.0, 0.0)))
    e2 = cross(n, e1)
    a = vdot(P, n)
    for k in range(1, 4):
        for sgn in (1, -1):
            pass
    half = 1.9
    svg.polygon([cam(*add(P, add(mul(e1, s), mul(e2, t))))
                 for s, t in ((-half, -half), (half, -half), (half, half),
                              (-half, half))], fill=LIGHT, stroke=INK, width=1.0)
    arrow3(svg, cam, P, mul(n, a + 2.0), stroke=INK, width=1.2, size=8)
    tip = cam(*mul(n, a + 2.2))
    svg.text((tip[0] + 4, tip[1]), "(2, 4, 6)", size=9, fill=INK)
    svg.dot(cam(*P), r=2.6)
    svg.text((cam(*P)[0] + 6, cam(*P)[1] - 4), "P", size=11, fill=INK)
    arc = []
    for i in range(40):
        phi = -0.55 + 1.1 * i / 39
        arc.append(cam(*mul(add(mul(n, math.cos(phi)), mul(e1, math.sin(phi))),
                           radius)))
    svg.polyline(arc, stroke=SOFT, width=1.2)
    svg.text((arc[-1][0] + 6, arc[-1][1] + 4), "a curve on the sphere", size=9,
             fill=SOFT)
    svg.text((150, 256), "∇(x² + y² + z²) = (2x, 2y, 2z) is normal to the sphere",
             size=9, fill=SOFT, anchor="middle")
    triad(svg, (24, 248), scale=20)
    return svg




def lagrange_multipliers_1():
    svg = Svg(
        292, 258,
        "A level curve tangent to the constraint circle",
        "Level curves of f(x,y) = x y and the constraint circle x squared plus "
        "y squared = 1. At the maximum the level curve x y = 1/2 touches the "
        "circle and the two gradients are parallel; at the minimum they are "
        "opposite.",
    )
    p = Panel((52, 22, 182, 182), (-1.32, 1.32), (-1.32, 1.32), equal=True)
    axes2d(svg, p, (0, 1.25), (0, 1.25), origin=(0, 0))
    svg.line(p(-1.25, 0), p(0, 0), stroke=AXIS, width=1.0)
    svg.line(p(0, -1.25), p(0, 0), stroke=AXIS, width=1.0)
    for level in (-0.95, -0.52, 0.52, 0.95):
        pts = []
        for y in _linspace(-1.3, 1.3, 90):
            x = level / y if abs(y) > 1e-6 else 0
            if abs(x) <= 1.28:
                pts.append(p(x, y))
        if len(pts) > 2:
            svg.polyline(pts, stroke=AXIS, width=0.85)
    for level in (-0.5, 0.5):
        pts = []
        for y in _linspace(-1.3, 1.3, 160):
            x = level / y if abs(y) > 1e-6 else 0
            if abs(x) <= 1.28:
                pts.append(p(x, y))
        if len(pts) > 2:
            svg.polyline(pts, stroke=INK, width=1.3)
    svg.circle(p(0, 0), p.sx * 1.0, stroke=INK, width=1.5)
    s = 1 / math.sqrt(2)
    for px, py in ((s, s), (-s, -s)):
        svg.dot(p(px, py), r=2.8)
        arrow_at(svg, p(px, py), (py * 30, -px * 30), stroke=INK, width=1.3, size=7)
        arrow_at(svg, p(px, py), (px * 30, -py * 30), stroke=SOFT, width=1.2,
                 size=6.5)
    svg.text((146, 236), "at the maximum ∇f ∥ ∇g,", size=9, fill=SOFT,
             anchor="middle")
    svg.text((146, 249), "at the minimum ∇f ∥ −∇g", size=9, fill=SOFT,
             anchor="middle")
    return svg
def lagrange_multipliers_2():
    svg = Svg(
        300, 270,
        "The constraint circle lifted onto the saddle z = x y",
        "The saddle surface z = x y with the unit circle lifted onto it. The "
        "lifted curve reaches z = 1/2 at two opposite points and z = -1/2 at the "
        "other two.",
    )
    cam = Cam((150, 150), 60)
    f = lambda x, y: x * y
    xlim, ylim = (-1.0, 1.0), (-1.0, 1.0)
    for i in range(7):
        x = -1.0 + 2.0 * i / 6
        svg_polyline(svg, [cam(x, y, f(x, y)) for y in _linspace(-1.0, 1.0, 40)],
                     FADE, 0.8)
    for j in range(7):
        y = -1.0 + 2.0 * j / 6
        svg_polyline(svg, [cam(x, y, f(x, y)) for x in _linspace(-1.0, 1.0, 40)],
                     FADE, 0.8)
    lifted = [(math.cos(t), math.sin(t), math.cos(t) * math.sin(t))
              for t in _linspace(0, 2 * math.pi, 120)]
    curve3(svg, cam, lifted, f, xlim, ylim, stroke=INK, width=1.8,
           hidden_dash="3 3")
    for t, name, dy in ((math.pi / 4, "z = ½", -8),
                        (5 * math.pi / 4, "z = ½", -8),
                        (3 * math.pi / 4, "z = −½", 14),
                        (7 * math.pi / 4, "z = −½", 14)):
        px, py, pz = math.cos(t), math.sin(t), math.cos(t) * math.sin(t)
        svg.dot(cam(px, py, pz), r=2.4)
    svg.text((cam(0.72, 0.72, 0.52)[0] + 6, cam(0.72, 0.72, 0.52)[1] - 6),
             "z = ½", size=9, fill=INK)
    svg.text((cam(-0.72, -0.72, 0.52)[0] - 6, cam(-0.72, -0.72, 0.52)[1] - 6),
             "z = ½", size=9, fill=INK, anchor="end")
    svg.text((cam(-0.72, 0.72, -0.52)[0] - 4, cam(-0.72, 0.72, -0.52)[1] + 14),
             "z = −½", size=9, fill=INK, anchor="end")
    svg.text((cam(0.72, -0.72, -0.52)[0] + 6, cam(0.72, -0.72, -0.52)[1] + 14),
             "z = −½", size=9, fill=INK)
    triad(svg, (24, 252), scale=22)
    return svg


def svg_polyline(svg, pts, stroke, width):
    svg.polyline(pts, stroke=stroke, width=width)


def lagrange_multipliers_3():
    svg = Svg(
        296, 268,
        "Two constraints and the span of their normals",
        "The planes x + y + z = 1 and x = y intersect in the feasible line "
        "x = y, z = 1 - 2x. At the minimiser the gradient of f lies along the "
        "normal of the first plane.",
    )
    cam = Cam((140, 172), 74)
    plane1 = lambda x, y: 1.0 - x - y
    tri = [(1.0, 0.0), (0.0, 1.0), (0.0, 0.0)]
    svg.polygon([cam(x, y, plane1(x, y)) for x, y in tri], fill=LIGHT,
                stroke=INK, width=1.0)
    plane2 = lambda x, z: x
    quad = [(0.0, 0.0), (0.7, 0.0), (0.7, 1.0), (0.0, 1.0)]
    svg.polygon([cam(x, x, z) for x, z in quad], fill=LIGHT, stroke=INK,
                width=1.0)
    line_pts = [(t, t, 1.0 - 2 * t) for t in _linspace(-0.15, 0.6, 40)]
    svg.polyline([cam(*q) for q in line_pts], stroke=INK, width=1.6)
    P = (1 / 3, 1 / 3, 1 / 3)
    svg.dot(cam(*P), r=2.8)
    svg.text((cam(*P)[0] + 7, cam(*P)[1] - 5), "minimiser", size=9, fill=INK)
    g = unit((1.0, 1.0, 1.0))
    arrow3(svg, cam, P, add(P, mul(g, 0.95)), stroke=SOFT, width=1.2, size=8)
    svg.text((cam(*add(P, mul(g, 1.02)))[0] + 4, cam(*add(P, mul(g, 1.02)))[1]),
             "n₁", size=9, fill=SOFT)
    g2 = unit((1.0, -1.0, 0.0))
    arrow3(svg, cam, P, add(P, mul(g2, 0.75)), stroke=FADE, width=1.1, size=7)
    svg.text((cam(*add(P, mul(g2, 0.82)))[0] + 3, cam(*add(P, mul(g2, 0.82)))[1]),
             "n₂", size=9, fill=FADE)
    arrow3(svg, cam, P, add(P, mul(g, 1.25)), stroke=INK, width=1.4, size=8)
    svg.text((cam(*add(P, mul(g, 1.31)))[0] + 4, cam(*add(P, mul(g, 1.31)))[1]),
             "∇f", size=10, fill=INK)
    svg.text((cam(0.05, 0.05, 0.9)[0], cam(0.05, 0.05, 0.9)[1]), "x + y + z = 1",
             size=9, fill=SOFT)
    svg.text((cam(0.55, 0.55, 0.15)[0] + 6, cam(0.55, 0.55, 0.15)[1]),
             "x = y", size=9, fill=SOFT)
    triad(svg, (24, 250), scale=22)
    return svg


def fubinis_theorem_1():
    svg = Svg(
        296, 268,
        "A slice of the solid under a surface at fixed x",
        "A surface z = f(x, y) over the rectangle R, cut open at the plane "
        "x = x₀. The shaded cross-section under the surface has area A(x), and "
        "integrating A(x) in x gives the volume.",
    )
    cam = Cam((146, 196), 74)
    f = lambda x, y: 0.95 - 0.34 * (x * x) - 0.18 * (y * y)
    xlim, ylim = (-0.95, 0.95), (-0.85, 0.85)
    for i in range(6):
        x = xlim[0] + (xlim[1] - xlim[0]) * i / 5
        svg.polyline([cam(x, y, f(x, y)) for y in _linspace(ylim[0], ylim[1], 30)],
                     stroke=FADE, width=0.8)
    for j in range(6):
        y = ylim[0] + (ylim[1] - ylim[0]) * j / 5
        svg.polyline([cam(x, y, f(x, y)) for x in _linspace(xlim[0], xlim[1], 30)],
                     stroke=FADE, width=0.8)
    x0 = 0.25
    section = ([cam(x0, y, f(x0, y)) for y in _linspace(ylim[0], ylim[1], 40)]
               + [cam(x0, ylim[1], 0.0), cam(x0, ylim[0], 0.0)])
    svg.polygon(section, fill=LIGHT, stroke="none")
    svg.polyline([cam(x0, y, f(x0, y)) for y in _linspace(ylim[0], ylim[1], 40)],
                 stroke=INK, width=1.3)
    svg.line(cam(x0, ylim[0], 0.0), cam(x0, ylim[1], 0.0), stroke=INK, width=1.1)
    svg.line(cam(x0, ylim[0], 0.0), cam(x0, ylim[0], f(x0, ylim[0])), stroke=INK,
             width=1.0)
    svg.line(cam(x0, ylim[1], 0.0), cam(x0, ylim[1], f(x0, ylim[1])), stroke=INK,
             width=1.0)
    svg.text((cam(x0, 0.6, f(x0, 0.6) * 0.55)[0] + 8,
              cam(x0, 0.6, f(x0, 0.6) * 0.55)[1] + 4), "A(x₀)", size=10, fill=INK)
    svg.text((cam(xlim[1], 0.0, 0)[0] + 8, cam(xlim[1], 0.0, 0)[1] - 6), "b",
             size=9, fill=SOFT)
    svg.text((cam(xlim[0], 0.0, 0)[0] - 22, cam(xlim[0], 0.0, 0)[1] + 8), "a",
             size=9, fill=SOFT, anchor="end")
    svg.text((cam(0.0, ylim[0], 0)[0] - 8, cam(0.0, ylim[0], 0)[1] + 14), "c",
             size=9, fill=SOFT, anchor="end")
    svg.text((cam(0.0, ylim[1], 0)[0] + 8, cam(0.0, ylim[1], 0)[1] - 2), "d",
             size=9, fill=SOFT)
    triad(svg, (24, 250), scale=22)
    return svg


def multivariable_taylor_expansions_2():
    svg = Svg(
        322, 246,
        "A flat point that no Taylor polynomial detects",
        "Left: the surface e to the minus 1 over x squared plus y squared rises "
        "away from the origin, where it equals 0 and is infinitely flat. Right: "
        "the section e to the minus 1 over t squared hugs the tangent line 0.",
    )
    cam = Cam((96, 160), 44)
    f = lambda x, y: math.exp(-1.0 / (x * x + y * y)) if (x * x + y * y) > 1e-6 else 0.0
    for i in range(7):
        x = -1.35 + 2.7 * i / 6
        svg.polyline([cam(x, y, f(x, y) * 1.5) for y in _linspace(-1.35, 1.35, 40)],
                     stroke=FADE, width=0.8)
    for j in range(7):
        y = -1.35 + 2.7 * j / 6
        svg.polyline([cam(x, y, f(x, y) * 1.5) for x in _linspace(-1.35, 1.35, 40)],
                     stroke=FADE, width=0.8)
    svg.polyline([cam(1.35 * math.cos(t), 1.35 * math.sin(t), 0.0)
                  for t in _linspace(0, 2 * math.pi, 90)], stroke=INK, width=1.2)
    svg.dot(cam(0, 0, 0), r=2.4)
    svg.text((cam(0, 0, 0)[0] + 7, cam(0, 0, 0)[1] + 4), "O", size=10, fill=INK)
    svg.text((cam(-1.45, 0.75, 0.28)[0] - 4, cam(-1.45, 0.75, 0.28)[1]),
             "z = 0", size=9, fill=SOFT, anchor="end")
    triad(svg, (18, 232), scale=16)

    p = Panel((196, 46, 108, 108), (-2.6, 2.6), (-0.12, 1.05))
    for t in _linspace(-2.5, 2.5, 160):
        pass
    left = [p(t, f(t, 0.0)) for t in _linspace(-2.5, -0.02, 80)]
    right = [p(t, f(t, 0.0)) for t in _linspace(0.02, 2.5, 80)]
    svg.polyline(left, stroke=INK, width=1.4)
    svg.polyline(right, stroke=INK, width=1.4)
    svg.line(p(-2.5, 0), p(2.55, 0), stroke=SOFT, width=0.9, dash="4 3")
    svg.line(p(0, -0.1), p(0, 1.0), stroke=AXIS, width=1.0)
    svg.dot(p(0, 0), r=2.4)
    svg.text((p(1.7, 0)[0], p(1.7, 0)[1] - 8), "z = 0", size=9, fill=SOFT)
    svg.text((p(1.35, 0.72)[0], p(1.35, 0.72)[1]), "e^(−1/t²)", size=9, fill=INK)
    svg.text((p(-2.5, -0.02)[0], p(-2.5, -0.02)[1] + 26), "t", size=10,
             fill=SOFT)
    return svg




def implicit_function_theorem_1():
    svg = Svg(
        322, 220,
        "The circle as a graph near two different points",
        "Near (0,1) the upper arc of the unit circle is the graph of y equal to "
        "the square root of 1 minus x squared and Fy is nonzero. Near (1,0) the "
        "tangent is vertical, Fy = 0, and the circle is not a graph over the "
        "x-axis.",
    )
    for rect, tag, note, point, vertical in (
            ((40, 30, 112, 112), "(a)", "near (0, 1): a graph over x",
             (0.0, 1.0), False),
            ((186, 30, 112, 112), "(b)", "near (1, 0): F_y = 0",
             (1.0, 0.0), True)):
        p = Panel(rect, (-1.25, 1.25), (-1.25, 1.25), equal=True)
        axes2d(svg, p, (0, 1.2), (0, 1.2), origin=(0, 0), size=10)
        svg.line(p(-1.2, 0), p(0, 0), stroke=AXIS, width=1.0)
        svg.line(p(0, -1.2), p(0, 0), stroke=AXIS, width=1.0)
        svg.circle(p(0, 0), p.sx * 1.0, stroke=INK, width=1.2)
        if vertical:
            svg.line(p(1, -0.9), p(1, 0.9), stroke=SOFT, width=1.2, dash="4 3")
        else:
            svg.polyline([p(x, math.sqrt(max(0.0, 1 - x * x)))
                          for x in _linspace(-0.9, 0.9, 60)], stroke=SOFT,
                         width=2.0)
        svg.dot(p(*point), r=2.8)
        svg.text((rect[0], rect[1] - 10), tag, size=10, fill=INK)
        svg.text((rect[0] + rect[2] / 2, rect[1] + rect[3] + 20), note, size=9,
                 fill=SOFT, anchor="middle")
    return svg
def implicit_function_theorem_2():
    svg = Svg(
        280, 250,
        "A contraction map of an interval with its cobweb",
        "The graph of a contraction on the interval from b minus delta to b plus "
        "delta crosses the diagonal once, at the fixed point. A cobweb iteration "
        "from y₀ converges to that fixed point.",
    )
    p = Panel((46, 26, 188, 168), (-0.05, 1.55), (-0.05, 1.55), equal=True)
    axes2d(svg, p, (0, 1.5), (0, 1.5), origin=(0, 0))
    G = lambda t: 0.32 + 0.48 * t + 0.1 * math.sin(2.4 * t)
    svg.line(p(0, 0), p(1.5, 1.5), stroke=FADE, width=0.9, dash="4 3")
    svg.curve_of(G, 0.0, 1.45, 60, p, stroke=INK, width=1.4)
    fixed = 0.62
    svg.dot(p(fixed, fixed), r=2.8)
    svg.text((p(fixed, fixed)[0] + 8, p(fixed, fixed)[1] - 4), "fixed point",
             size=9, fill=SOFT)
    t = 1.28
    pts = []
    for k in range(5):
        y = G(t)
        pts += [p(t, t), p(t, y)]
        t = y
        pts += [p(t, y)]
    svg.polyline(pts, stroke=SOFT, width=1.0)
    svg.text((p(1.3, 0.06)[0], p(1.3, 0.06)[1]), "y₀", size=9, fill=SOFT)
    svg.dot(p(1.28, 0.0), r=2.0, fill=SOFT)
    svg.text((p(1.1, 1.3)[0], p(1.1, 1.3)[1]), "y = G(x)", size=9, fill=INK)
    svg.text((p(1.16, 1.12)[0], p(1.16, 1.12)[1]), "y = x", size=9, fill=FADE)
    return svg


def inverse_function_theorem_1():
    svg = Svg(
        320, 208,
        "A nonlinear map and its local inverse on two neighbourhoods",
        "Left: a square neighbourhood V of a with a Cartesian grid. Right: its "
        "image W under the map, with the grid bent. The map is a bijection near "
        "a and g is its local inverse.",
    )
    left = Panel((30, 24, 118, 132), (-1.3, 1.3), (-1.3, 1.45), equal=True)
    axes2d(svg, left, (0, 1.25), (0, 1.4), origin=(0, 0), size=10)
    region_fill(svg, left, [(-0.85, -0.85), (0.85, -0.85), (0.85, 0.85),
                            (-0.85, 0.85)])
    for t in (-0.55, -0.2, 0.2, 0.55):
        svg.line(left(t, -0.85), left(t, 0.85), stroke=AXIS, width=0.7)
        svg.line(left(-0.85, t), left(0.85, t), stroke=AXIS, width=0.7)
    svg.polygon([left(-0.85, -0.85), left(0.85, -0.85), left(0.85, 0.85),
                 left(-0.85, 0.85)], fill="none", stroke=INK, width=1.2)
    svg.dot(left(0, 0), r=2.6)
    svg.text((left(0, 0)[0] - 12, left(0, 0)[1] + 4), "a", size=10, fill=INK)
    svg.text((left(0.55, 0.7)[0], left(0.55, 0.7)[1]), "V", size=11, fill=SOFT)

    right = Panel((190, 24, 118, 132), (-1.9, 1.9), (-1.3, 1.45), equal=True)
    axes2d(svg, right, (0, 1.85), (0, 1.4), origin=(0, 0), size=10)
    svg.line(right(-1.85, 0), right(0, 0), stroke=AXIS, width=1.0)
    f = lambda x, y: (x + y * y / 4.0, y + x * x / 4.0)
    outline = [f(t, -0.85) for t in _linspace(-0.85, 0.85, 30)]
    outline += [f(0.85, t) for t in _linspace(-0.85, 0.85, 30)]
    outline += [f(t, 0.85) for t in _linspace(0.85, -0.85, 30)]
    outline += [f(-0.85, t) for t in _linspace(0.85, -0.85, 30)]
    svg.polygon([right(*q) for q in outline], fill=LIGHT, stroke="none")
    for t in (-0.55, -0.2, 0.2, 0.55):
        svg.polyline([right(*f(t, s)) for s in _linspace(-0.85, 0.85, 24)],
                     stroke=AXIS, width=0.7)
        svg.polyline([right(*f(s, t)) for s in _linspace(-0.85, 0.85, 24)],
                     stroke=AXIS, width=0.7)
    svg.polygon([right(*q) for q in outline], fill="none", stroke=INK, width=1.2)
    svg.dot(right(*f(0, 0)), r=2.6)
    svg.text((right(*f(0, 0))[0] - 16, right(*f(0, 0))[1] + 4), "f(a)", size=10,
             fill=INK)
    svg.text((right(*f(0.6, 0.6))[0] + 8, right(*f(0.6, 0.6))[1]), "W", size=11,
             fill=SOFT)
    return svg


FIGURES = {
    "parametric-surfaces-1": parametric_surfaces_1,
    "parametric-surfaces-2": parametric_surfaces_2,
    "parametric-surfaces-3": parametric_surfaces_3,
    "surface-integrals-1": surface_integrals_1,
    "surface-integrals-2": surface_integrals_2,
    "surface-integrals-3": surface_integrals_3,
    "tangent-planes-and-linear-approximations-2":
        tangent_planes_and_linear_approximations_2,
    "tangent-planes-and-linear-approximations-4":
        tangent_planes_and_linear_approximations_4,
    "lagrange-multipliers-1": lagrange_multipliers_1,
    "lagrange-multipliers-2": lagrange_multipliers_2,
    "lagrange-multipliers-3": lagrange_multipliers_3,
    "fubinis-theorem-1": fubinis_theorem_1,
    "multivariable-taylor-expansions-2": multivariable_taylor_expansions_2,
    "implicit-function-theorem-1": implicit_function_theorem_1,
    "implicit-function-theorem-2": implicit_function_theorem_2,
    "inverse-function-theorem-1": inverse_function_theorem_1,
}
