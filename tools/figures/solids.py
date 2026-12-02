"""Figures about solids: boxes, coordinate cells, cones and spheres."""

import math

from svgkit import (
    AXIS, FADE, INK, LIGHT, SOFT, Cam, Panel, Svg, _linspace, arrow3, at,
    circle3, curve3, draw_box, face, line3, mul, sphere, triad, unit,
    wire_graph, add, sub,
)


def _point3(cam, p, label, dx=5, dy=-4, size=10, color=INK, anchor="start"):
    q = cam(*p)
    return (q[0] + dx, q[1] + dy), label, size, color, anchor



def triple_integrals_1():
    svg = Svg(
        300, 290,
        "A box partitioned into sub-boxes",
        "The rectangular box B from a to b along x, c to d along y and e to g "
        "along z is divided by a grid into sub-boxes. One sub-box is shaded, "
        "with a sample point inside and edge lengths delta x i, delta y j and "
        "delta z k.",
    )
    cam = Cam((136, 178), 46)
    lo, hi = (-0.85, -0.55, -0.6), (0.85, 0.55, 0.6)
    draw_box(svg, cam, lo, hi,
             fills={"front": LIGHT, "right": LIGHT, "top": LIGHT})
    for k in (1, 2):
        t = -0.85 + 1.7 * k / 3
        svg.line(cam(t, -0.55, -0.6), cam(t, -0.55, 0.6), stroke=FADE, width=0.7)
        svg.line(cam(t, -0.55, -0.6), cam(t, 0.55, -0.6), stroke=FADE, width=0.7)
        u = -0.55 + 1.1 * k / 3
        svg.line(cam(-0.85, u, -0.6), cam(0.85, u, -0.6), stroke=FADE, width=0.7)
        svg.line(cam(0.85, u, -0.6), cam(0.85, u, 0.6), stroke=FADE, width=0.7)
        v = -0.6 + 1.2 * k / 3
        svg.line(cam(-0.85, -0.55, v), cam(0.85, -0.55, v), stroke=FADE, width=0.7)
        svg.line(cam(0.85, -0.55, v), cam(0.85, 0.55, v), stroke=FADE, width=0.7)
    cell = ((0.28, -0.55, 0.2), (0.85, -0.18, 0.6))
    draw_box(svg, cam, cell[0], cell[1],
             fills={"front": "#E1DAD8", "right": "#E1DAD8", "top": "#E1DAD8"})
    svg.dot(cam(0.58, -0.36, 0.42), r=2.2)
    svg.text((100, 112), "(x*, y*, z*)", size=9, fill=INK)
    p_ = cam(0.58, -0.36, 0.42)
    svg.line((146, 116), (p_[0], p_[1]), stroke=FADE, width=0.7)

    edges = [
        (cam(-0.85, -0.55, -0.6), cam(0.85, -0.55, -0.6), "Δx", 0, 18),
        (cam(0.85, -0.55, -0.6), cam(0.85, 0.55, -0.6), "Δy", 18, 10),
        (cam(0.85, 0.55, -0.6), cam(0.85, 0.55, 0.6), "Δz", 18, 0),
    ]
    for a, b, name, dx, dy in edges:
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        svg.text((mid[0] + dx, mid[1] + dy), name, size=10, fill=SOFT,
                 anchor="middle")
    svg.text((66, 148), "B", size=13, fill=SOFT)
    triad(svg, (24, 270), scale=22)
    return svg
def triple_integrals_2():
    svg = Svg(
        300, 268,
        "A z-simple solid and its shadow",
        "A solid between an upper surface and a lower surface over a plane "
        "region Omega. A vertical segment at a point of Omega runs from the "
        "lower value to the upper one, and a dashed line drops to the shadow "
        "point.",
    )
    cam = Cam((146, 196), 60)
    upper = lambda x, y: 0.95 - 0.34 * (x * x + y * y)
    lower = lambda x, y: 0.12
    radius = 1.15
    ring = circle3(cam, (0, 0, 0.12), radius, "z", steps=90)
    svg.polygon(ring, fill=LIGHT, stroke="none")
    circle = lambda z, steps=90: circle3(cam, (0, 0, z), radius, "z", steps=steps)
    svg.polyline(circle(0.12), stroke=INK, width=1.1)
    svg.polyline([cam(radius * math.cos(t), radius * math.sin(t),
                      upper(radius * math.cos(t), radius * math.sin(t)))
                  for t in _linspace(0, 2 * math.pi, 90)], stroke=INK, width=1.3)
    for k in range(4):
        a = math.pi * k / 4
        dx, dy = math.cos(a), math.sin(a)
        svg.polyline([cam(r * dx, r * dy, upper(r * dx, r * dy))
                      for r in _linspace(0, radius, 26)], stroke=AXIS, width=0.8)
    for k in range(8):
        a = 2 * math.pi * k / 8 + 0.2
        dx, dy = math.cos(a), math.sin(a)
        svg.polyline([cam(r * dx, r * dy, upper(r * dx, r * dy))
                      for r in _linspace(0, radius, 26)], stroke=FADE, width=0.75)
    for k in range(8):
        a = 2 * math.pi * k / 8 + 0.2
        x, y = radius * math.cos(a), radius * math.sin(a)
        svg.line(cam(x, y, 0.12), cam(x, y, upper(x, y)), stroke=FADE, width=0.7)
    px, py = 0.42, 0.26
    top = (px, py, upper(px, py))
    bottom = (px, py, 0.12)
    svg.line(cam(*bottom), cam(*top), stroke=INK, width=1.6)
    svg.dot(cam(*bottom), r=2.2)
    svg.dot(cam(*top), r=2.2)
    svg.text((236, 118), "φ₂(x, y)", size=9, fill=INK)
    svg.text((196, 196), "φ₁(x, y)", size=9, fill=INK)
    svg.line(cam(*bottom), cam(px, py, -0.05), stroke=FADE, width=0.8, dash="3 3")
    svg.text((146, 256), "the vertical segment ends on the shadow in Ω", size=9,
             fill=SOFT, anchor="middle")
    svg.text((cam(-0.95, 0.25, 0.12)[0], cam(-0.95, 0.25, 0.12)[1]), "Ω",
             size=12, fill=SOFT)
    triad(svg, (24, 248), scale=22)
    return svg



def triple_integrals_3():
    svg = Svg(
        286, 280,
        "The standard tetrahedron in the first octant",
        "The tetrahedron with vertices at the origin and the unit points on the "
        "three axes, cut out by the plane x + y + z = 1. The slanted face is "
        "shaded and a dashed horizontal slice sits inside it.",
    )
    cam = Cam((122, 206), 120)
    A, B, C = (1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)
    O = (0.0, 0.0, 0.0)
    svg.polygon([cam(*A), cam(*B), cam(*C)], fill=LIGHT, stroke=INK, width=1.1)
    for p_, q_ in ((O, A), (O, B), (A, B), (A, C), (B, C)):
        line3(svg, cam, p_, q_, stroke=INK, width=1.1)
    line3(svg, cam, O, C, stroke=AXIS, width=0.9, dash="4 3")
    z0 = 0.45
    svg.polygon([cam(1 - z0, 0, z0), cam(0, 1 - z0, z0), cam(0, 0, z0)],
                fill="none", stroke=SOFT, width=0.9, dash="4 3")
    at(svg, cam(0, 0, z0), "z = 0.45", dx=10, dy=6, size=9, fill=SOFT)
    at(svg, cam(*O), "O", dx=-12, dy=14, size=11, fill=INK)
    at(svg, cam(*A), "1", dx=8, dy=14, size=10, fill=SOFT)
    at(svg, cam(*B), "1", dx=8, dy=4, size=10, fill=SOFT)
    at(svg, cam(*C), "1", dx=-10, dy=-6, size=10, fill=SOFT, anchor="end")
    at(svg, cam(0.34, 0.34, 0.32), "x + y + z = 1", dx=10, dy=0, size=9,
       fill=SOFT)
    triad(svg, (22, 258), scale=22)
    return svg
def _axes3(svg, cam, length=1.5, labels=("x", "y", "z"), stroke=AXIS,
           size=11):
    for name, v in zip(labels, ((1, 0, 0), (0, 1, 0), (0, 0, 1))):
        tip = cam(*mul(v, length))
        base = cam(0, 0, 0)
        svg.arrow(base, tip, stroke=stroke, width=1.0, size=8)
        dx, dy = tip[0] - base[0], tip[1] - base[1]
        n = math.hypot(dx, dy) or 1.0
        anchor = "middle"
        if dx / n > 0.4:
            anchor = "start"
        elif dx / n < -0.4:
            anchor = "end"
        svg.text((tip[0] + dx / n * 6, tip[1] + dy / n * 6 + 4), name, size=size,
                 fill=stroke, anchor=anchor)


def cylindrical_coordinates_1():
    svg = Svg(
        290, 262,
        "A point in cylindrical coordinates",
        "A point P above the xy-plane, its projection Q, the segment OQ of "
        "length r, the azimuth theta from the positive x-axis to OQ, and the "
        "height z from Q up to P.",
    )
    cam = Cam((136, 196), 74)
    _axes3(svg, cam, 1.62)
    r, theta, height = 1.12, math.radians(34), 1.02
    Q = (r * math.cos(theta), r * math.sin(theta), 0.0)
    P = (Q[0], Q[1], height)
    svg.line(cam(0, 0, 0), cam(*Q), stroke=INK, width=1.6)
    svg.line(cam(*Q), cam(*P), stroke=INK, width=1.3, dash="5 3")
    svg.line(cam(0, 0, 0), cam(*P), stroke=FADE, width=1.0, dash="4 3")
    svg.line(cam(*Q), cam(Q[0], 0, 0), stroke=FADE, width=0.8, dash="3 3")
    svg.line(cam(*Q), cam(0, Q[1], 0), stroke=FADE, width=0.8, dash="3 3")
    arc = circle3(cam, (0, 0, 0), 0.5, "z", steps=40, a0=0, a1=34)
    svg.polyline(arc, stroke=SOFT, width=0.9)
    svg.dot(cam(*P), r=2.6)
    svg.dot(cam(*Q), r=2.4)
    svg.text((cam(*P)[0] + 6, cam(*P)[1] - 4), "P", size=11, fill=INK)
    svg.text((cam(*Q)[0] + 7, cam(*Q)[1] + 12), "Q", size=11, fill=INK)
    svg.text((cam(0.5 * Q[0], 0.5 * Q[1], 0)[0] - 2,
              cam(0.5 * Q[0], 0.5 * Q[1], 0)[1] + 14), "r", size=11, fill=INK,
             anchor="middle")
    svg.text((cam(*Q)[0] + 12, cam(*Q)[1] - 0.5 * height * cam.s * 0.0 - 8),
             "z", size=11, fill=INK)
    svg.text((cam(0.62 * math.cos(math.radians(15)),
                  0.62 * math.sin(math.radians(15)), 0)[0],
              cam(0.62 * math.cos(math.radians(15)),
                  0.62 * math.sin(math.radians(15)), 0)[1] + 14), "θ", size=11,
             fill=SOFT, anchor="middle")
    svg.text((cam(0, 0, 0)[0] - 10, cam(0, 0, 0)[1] + 12), "O", size=11,
             fill=INK, anchor="end")
    return svg




def cylindrical_coordinates_2():
    svg = Svg(
        316, 268,
        "The cylindrical volume element",
        "A small curvilinear box bounded by two rays, two circular arcs and two "
        "heights, whose sides are dr, r d theta and dz, so its volume is "
        "r dr d theta dz.",
    )
    cam = Cam((132, 162), 60)
    r0, dr = 0.95, 0.45
    t0, t1 = -12.0, 40.0
    z0, dz = 0.2, 0.75
    for z in (z0, z0 + dz):
        for r in (r0, r0 + dr):
            svg.polyline(circle3(cam, (0, 0, z), r, "z", steps=40, a0=t0, a1=t1),
                         stroke=INK, width=1.1)
        for t in (t0, t1):
            a = math.radians(t)
            svg.line(cam(r0 * math.cos(a), r0 * math.sin(a), z),
                     cam((r0 + dr) * math.cos(a), (r0 + dr) * math.sin(a), z),
                     stroke=INK, width=1.1)
    for r in (r0, r0 + dr):
        for t in (t0, t1):
            a = math.radians(t)
            svg.line(cam(r * math.cos(a), r * math.sin(a), z0),
                     cam(r * math.cos(a), r * math.sin(a), z0 + dz),
                     stroke=INK, width=1.1)
    svg.polygon([cam((r0 + dr) * math.cos(math.radians(t1)),
                     (r0 + dr) * math.sin(math.radians(t1)), z)
                 for z in (z0 + dz, z0)]
                + [cam(r0 * math.cos(math.radians(t1)),
                       r0 * math.sin(math.radians(t1)), z)
                   for z in (z0, z0 + dz)],
                fill=LIGHT, stroke="none")
    svg.text((244, 192), "r dθ", size=10, fill=SOFT)
    svg.text((172, 158), "dr", size=10, fill=SOFT, anchor="end")
    svg.text((246, 92), "dz", size=10, fill=SOFT)
    _axes3(svg, cam, 1.75)
    return svg

def cylindrical_coordinates_3():
    svg = Svg(
        292, 272,
        "The solid under z = 4 above the paraboloid z = r squared",
        "The paraboloid z = r squared meets the plane z = 4 in the circle r = 2. "
        "The solid between them is the region from r squared up to 4 over the "
        "disc of radius 2, with a vertical segment showing the two limits.",
    )
    cam = Cam((132, 156), 48)
    radius, top = 1.0, 1.0
    ring = lambda z, r, steps=90: circle3(cam, (0, 0, z), r, "z", steps=steps)
    svg.polygon(ring(top, radius), fill=LIGHT, stroke="none")
    paraboloid = lambda x, y: x * x + y * y
    for k in (0.3, 0.55, 0.8):
        svg.polyline(ring(k * k, k), stroke=AXIS, width=0.8)
    for j in range(8):
        a = 2 * math.pi * j / 8 + 0.2
        dx, dy = math.cos(a), math.sin(a)
        svg.polyline([cam(r * dx, r * dy, paraboloid(r * dx, r * dy))
                      for r in _linspace(0, radius, 26)], stroke=FADE, width=0.75)
    svg.polyline(ring(top, radius), stroke=INK, width=1.3)
    px, py = 0.1, -0.5
    base = paraboloid(px, py)
    svg.line(cam(px, py, base), cam(px, py, top), stroke=INK, width=1.6)
    svg.dot(cam(px, py, base), r=2.2)
    svg.dot(cam(px, py, top), r=2.2)
    at(svg, cam(px, py, top), "z = 4", dx=8, dy=-4, size=9, fill=INK)
    at(svg, cam(px, py, base), "z = r²", dx=8, dy=12, size=9, fill=INK)
    svg.text((190, 106), "r = 2", size=9, fill=SOFT)
    _axes3(svg, cam, 1.4)
    return svg
def spherical_coordinates_1():
    svg = Svg(
        292, 268,
        "A point in spherical coordinates",
        "A point P with distance rho from the origin, azimuth theta of its "
        "projection Q on the xy-plane, and polar angle phi measured from the "
        "positive z-axis to OP.",
    )
    cam = Cam((140, 200), 74)
    _axes3(svg, cam, 1.66)
    rho, theta, phi = 1.32, math.radians(38), math.radians(52)
    P = (rho * math.sin(phi) * math.cos(theta),
         rho * math.sin(phi) * math.sin(theta),
         rho * math.cos(phi))
    Q = (P[0], P[1], 0.0)
    svg.line(cam(0, 0, 0), cam(*P), stroke=INK, width=1.6)
    svg.line(cam(*Q), cam(*P), stroke=FADE, width=0.9, dash="4 3")
    svg.line(cam(0, 0, 0), cam(*Q), stroke=FADE, width=0.9, dash="4 3")
    svg.polyline(circle3(cam, (0, 0, 0), 0.42, "z", steps=40, a0=0,
                         a1=math.degrees(theta)), stroke=SOFT, width=0.9)
    svg.polyline([cam(0.52 * math.sin(math.radians(a)), 0,
                      0.52 * math.cos(math.radians(a)))
                  for a in _linspace(0, math.degrees(phi), 30)],
                 stroke=SOFT, width=0.9)
    svg.dot(cam(*P), r=2.6)
    svg.dot(cam(*Q), r=2.2)
    svg.text((cam(*P)[0] + 6, cam(*P)[1] - 4), "P", size=11, fill=INK)
    svg.text((cam(*Q)[0] + 6, cam(*Q)[1] + 13), "Q", size=10, fill=INK)
    svg.text((cam(0.66 * P[0], 0.66 * P[1], 0.66 * P[2])[0] - 12,
              cam(0.66 * P[0], 0.66 * P[1], 0.66 * P[2])[1] + 3), "ρ", size=11,
             fill=INK)
    svg.text((cam(0.55 * math.cos(math.radians(18)),
                  0.55 * math.sin(math.radians(18)), 0)[0],
              cam(0.55 * math.cos(math.radians(18)),
                  0.55 * math.sin(math.radians(18)), 0)[1] + 14), "θ", size=11,
             fill=SOFT, anchor="middle")
    svg.text((cam(0.30 * math.sin(math.radians(26)), 0,
                  0.30 * math.cos(math.radians(26)))[0],
              cam(0.30 * math.sin(math.radians(26)), 0,
                  0.30 * math.cos(math.radians(26)))[1] + 3), "φ", size=11,
             fill=SOFT)
    return svg


def spherical_coordinates_2():
    svg = Svg(
        300, 268,
        "The spherical volume element",
        "A small curvilinear cell bounded by two spheres, two cones and two "
        "half-planes, whose edges have lengths d rho, rho d phi and "
        "rho sin phi d theta.",
    )
    cam = Cam((152, 198), 96)
    rho, drho = 1.02, 0.26
    phi0, phi1 = math.radians(38), math.radians(62)
    th0, th1 = math.radians(12), math.radians(46)
    pt = lambda r, p, t: (r * math.sin(p) * math.cos(t),
                          r * math.sin(p) * math.sin(t),
                          r * math.cos(p))
    verts = {}
    for ri, r in enumerate((rho, rho + drho)):
        for pi, p in enumerate((phi0, phi1)):
            for ti, t in enumerate((th0, th1)):
                verts[(ri, pi, ti)] = pt(r, p, t)
    edges = []
    for ri in (0, 1):
        for pi in (0, 1):
            edges.append(((ri, pi, 0), (ri, pi, 1)))
        for ti in (0, 1):
            edges.append(((ri, 0, ti), (ri, 1, ti)))
    for pi in (0, 1):
        for ti in (0, 1):
            edges.append(((0, pi, ti), (1, pi, ti)))
    svg.polygon([cam(*verts[(1, 1, 0)]), cam(*verts[(1, 1, 1)]),
                 cam(*verts[(1, 0, 1)]), cam(*verts[(1, 0, 0)])],
                fill=LIGHT, stroke="none")
    for a, b in edges:
        svg.line(cam(*verts[a]), cam(*verts[b]), stroke=INK, width=1.1)
    mid = lambda k: cam(*verts[k])
    svg.text((mid((0, 0, 1))[0] + 6, mid((0, 0, 1))[1] + 12), "dρ", size=9,
             fill=SOFT)
    svg.text((mid((1, 1, 1))[0] + 4, mid((1, 1, 1))[1] + 15), "ρ sin φ dθ",
             size=9, fill=SOFT)
    svg.text((mid((1, 0, 1))[0] - 8, mid((1, 0, 1))[1] - 8), "ρ dφ", size=9,
             fill=SOFT, anchor="end")
    _axes3(svg, cam, 1.5)
    return svg


def spherical_coordinates_3():
    svg = Svg(
        280, 268,
        "The solid inside a sphere and a cone",
        "The ball of radius 2 and the cone of half-angle pi over 4 about the "
        "positive z-axis. Their intersection is the ice-cream-cone solid, "
        "shaded as the spherical cap above the cone.",
    )
    cam = Cam((138, 190), 52)
    rho = 2.0 * 0.62
    # the ball
    sphere(svg, cam, (0, 0, 0), rho, stroke=AXIS, width=1.0)
    svg.polyline(circle3(cam, (0, 0, 0), rho, "z", steps=90), stroke=AXIS,
                 width=0.8, dash="3 3")
    phi = math.radians(45)
    rim = rho * math.sin(phi)
    zrim = rho * math.cos(phi)
    cap = [cam(rim * math.cos(t), rim * math.sin(t), zrim)
           for t in _linspace(0, 2 * math.pi, 90)]
    for t in _linspace(0, 2 * math.pi, 90):
        svg.raw("")
    upper = []
    for i in range(1, 7):
        p = phi * i / 7
        rr = rho * math.sin(p)
        zz = rho * math.cos(p)
        upper.append(circle3(cam, (0, 0, zz), rr, "z", steps=72))
    svg.polygon([cam(rho * math.sin(phi) * math.cos(t),
                     rho * math.sin(phi) * math.sin(t), zrim)
                 for t in _linspace(0, 2 * math.pi, 90)]
                + [cam(0, 0, rho)], fill=LIGHT, stroke="none")
    svg.polygon([cam(rho * math.sin(phi) * math.cos(t),
                     rho * math.sin(phi) * math.sin(t), zrim)
                 for t in _linspace(0, 2 * math.pi, 90)], fill=LIGHT,
                stroke="none")
    for ring in upper:
        svg.polyline(ring, stroke=FADE, width=0.7)
    for k in range(8):
        a = 2 * math.pi * k / 8 + 0.2
        svg.polyline([cam(rho * math.sin(p) * math.cos(a),
                          rho * math.sin(p) * math.sin(a), rho * math.cos(p))
                      for p in _linspace(phi, 0.02, 26)], stroke=FADE, width=0.7)
    svg.polyline(cap, stroke=INK, width=1.3)
    svg.polyline(circle3(cam, (0, 0, zrim), rim, "z", steps=90), stroke=INK,
                 width=1.2)
    for k in range(8):
        a = 2 * math.pi * k / 8 + 0.2
        svg.line(cam(0, 0, 0), cam(rim * math.cos(a), rim * math.sin(a), zrim),
                 stroke=AXIS, width=0.8)
    svg.text((cam(0, 0, rho + 0.12)[0], cam(0, 0, rho + 0.12)[1]), "ρ = 2",
             size=9, fill=SOFT, anchor="middle")
    svg.text((cam(0.55 * math.sin(math.radians(22)), 0,
                  0.55 * math.cos(math.radians(22)))[0] - 12,
              cam(0.55 * math.sin(math.radians(22)), 0,
                  0.55 * math.cos(math.radians(22)))[1] + 3), "π/4", size=9,
             fill=SOFT)
    _axes3(svg, cam, 1.55)
    return svg




def laplacian_1():
    svg = Svg(
        296, 262,
        "Value at the centre and average over a small sphere",
        "A small sphere around a point P at the minimum of the graph of f, the "
        "level f(P) and the higher average level of f over the sphere, with the "
        "positive gap between them marked.",
    )
    cam = Cam((140, 152), 44)
    centre = (0.0, 0.0, 0.0)
    sphere(svg, cam, centre, 1.0, fill=LIGHT, stroke=INK, width=1.2)
    svg.polyline(circle3(cam, (0, 0, 0), 1.0, "z", steps=90), stroke=SOFT,
                 width=0.8)
    svg.polyline(circle3(cam, (0, 0, 0), 1.0, "x", steps=90), stroke=SOFT,
                 width=0.8)
    for z, color, dash in ((-1.0, INK, None), (0.62, SOFT, "4 3")):
        a = cam(-1.15, -0.85, z)
        b = cam(1.15, 0.85, z)
        svg.line(a, b, stroke=color, width=1.0, dash=dash)
    svg.dot(cam(*centre), r=2.6)
    at(svg, cam(*centre), "P", dx=8, dy=4, size=11, fill=INK)
    svg.arrow(cam(0, 0, -0.98), cam(0, 0, 0), stroke=SOFT, width=1.0, size=7)
    at(svg, cam(0, 0, -0.55), "r", dx=8, dy=4, size=9, fill=SOFT)
    svg.text((231, 118), "average over S", size=9, fill=SOFT)
    svg.text((231, 197), "f(P)", size=9, fill=INK)
    svg.text((148, 246), "the gap between them is positive", size=9, fill=SOFT,
             anchor="middle")
    triad(svg, (22, 246), scale=20)
    return svg

def laplacian_3():
    svg = Svg(
        322, 250,
        "Curvilinear coordinate boxes and metric factors",
        "Left: a cylindrical coordinate cell with edge lengths dr, r d theta and "
        "dz. Right: a spherical coordinate cell with edge lengths d rho, "
        "rho d phi and rho sin phi d theta.",
    )
    cam = Cam((84, 168), 62)
    r0, dr = 0.65, 0.34
    t0, t1 = -20.0, 34.0
    z0, dz = 0.05, 0.66
    for z in (z0, z0 + dz):
        for r in (r0, r0 + dr):
            svg.polyline(circle3(cam, (0, 0, z), r, "z", steps=30, a0=t0, a1=t1),
                         stroke=INK, width=1.0)
        for t in (t0, t1):
            a = math.radians(t)
            svg.line(cam(r0 * math.cos(a), r0 * math.sin(a), z),
                     cam((r0 + dr) * math.cos(a), (r0 + dr) * math.sin(a), z),
                     stroke=INK, width=1.0)
    for r in (r0, r0 + dr):
        for t in (t0, t1):
            a = math.radians(t)
            svg.line(cam(r * math.cos(a), r * math.sin(a), z0),
                     cam(r * math.cos(a), r * math.sin(a), z0 + dz),
                     stroke=INK, width=1.0)
    svg.text((14, 16), "(a) cylindrical", size=10, fill=INK)
    svg.text((84, 214), "dr,  r dθ,  dz", size=9, fill=SOFT, anchor="middle")

    cam2 = Cam((236, 168), 54)
    rho, drho = 0.9, 0.26
    phi0, phi1 = math.radians(30), math.radians(58)
    th0, th1 = math.radians(4), math.radians(40)
    pt = lambda r, p, t: (r * math.sin(p) * math.cos(t),
                          r * math.sin(p) * math.sin(t),
                          r * math.cos(p))
    verts = {}
    for ri, r in enumerate((rho, rho + drho)):
        for pi, p in enumerate((phi0, phi1)):
            for ti, t in enumerate((th0, th1)):
                verts[(ri, pi, ti)] = pt(r, p, t)
    for ri in (0, 1):
        for pi in (0, 1):
            svg.line(cam2(*verts[(ri, pi, 0)]), cam2(*verts[(ri, pi, 1)]),
                     stroke=INK, width=1.0)
        for ti in (0, 1):
            svg.line(cam2(*verts[(ri, 0, ti)]), cam2(*verts[(ri, 1, ti)]),
                     stroke=INK, width=1.0)
    for pi in (0, 1):
        for ti in (0, 1):
            svg.line(cam2(*verts[(0, pi, ti)]), cam2(*verts[(1, pi, ti)]),
                     stroke=INK, width=1.0)
    svg.text((184, 16), "(b) spherical", size=10, fill=INK)
    svg.text((240, 214), "dρ,  ρ dφ,  ρ sin φ dθ", size=9, fill=SOFT,
             anchor="middle")
    return svg
FIGURES = {
    "triple-integrals-1": triple_integrals_1,
    "triple-integrals-2": triple_integrals_2,
    "triple-integrals-3": triple_integrals_3,
    "cylindrical-coordinates-1": cylindrical_coordinates_1,
    "cylindrical-coordinates-2": cylindrical_coordinates_2,
    "cylindrical-coordinates-3": cylindrical_coordinates_3,
    "spherical-coordinates-1": spherical_coordinates_1,
    "spherical-coordinates-2": spherical_coordinates_2,
    "spherical-coordinates-3": spherical_coordinates_3,
    "laplacian-1": laplacian_1,
    "laplacian-3": laplacian_3,
}
