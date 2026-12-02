"""Shared drawing kit for the Agentspace SVG figures.

Every figure is emitted as plain SVG 1.1 in UTF-8 with live text, using the
house palette only (`#312F2F` ink, `#636060` secondary, `#BEB8B7` axes,
`#979797` construction, `#E9E3E2` surface).  The helpers cover the shapes the
figures actually need: axes with filled arrowheads, dimension lines, angle
arcs, smooth curves through sampled points, and an orthographic camera for the
three-dimensional panels.

Nothing here depends on a browser or a maths library; the few transcendental
functions come from `math`.
"""

import math
import re
from xml.sax.saxutils import escape

# --- palette ---------------------------------------------------------------

INK = "#312F2F"     # strokes that carry the argument
SOFT = "#636060"    # secondary strokes and labels
AXIS = "#BEB8B7"    # axes, dimension lines, silhouettes
FADE = "#979797"    # construction geometry, deliberately quiet
LIGHT = "#E9E3E2"   # paper-like surface fill

# Three tones in the same family, for surfaces built from many facets.
TONE_LIT = "#F1ECEB"
TONE_MID = "#E9E3E2"
TONE_DIM = "#DED7D5"

FAMILY = "Geist, Inter, Helvetica, Arial, sans-serif"

CAPTION_SIZE = 11
LABEL_SIZE = 12
SMALL_SIZE = 10

# --- small numeric helpers -------------------------------------------------


def lerp(a, b, t):
    return a + (b - a) * t


def clamp(v, lo, hi):
    return lo if v < lo else hi if v > hi else v


def _n(v):
    """Trim a coordinate to at most two decimals, without a trailing dot."""
    if abs(v) < 0.005:
        return "0"
    s = f"{v:.2f}"
    if s.endswith(".00"):
        s = s[:-3]
    elif s.endswith("0"):
        s = s[:-1]
    if s == "-0":
        s = "0"
    return s


def _pt(p):
    return f"{_n(p[0])},{_n(p[1])}"


def _poly_points(pts, close=False):
    body = " ".join(_pt(p) for p in pts)
    return body + (" " + _pt(pts[0]) if close else "")


def _attrs(**kw):
    out = []
    for key, val in kw.items():
        if val is None:
            continue
        name = key.replace("_", "-")
        out.append(f'{name}="{val}"')
    return (" " + " ".join(out)) if out else ""


# --- the document ----------------------------------------------------------


class Svg:
    """A single SVG document.  Every method appends one element."""

    def __init__(self, width, height, title="", desc=""):
        self.width = width
        self.height = height
        self.title = title
        self.desc = desc
        self.body = []

    # -- primitives ---------------------------------------------------------

    def raw(self, text):
        self.body.append(text)

    def line(self, a, b, stroke=INK, width=1.0, dash=None, cap="round"):
        self.raw(
            f'<line x1="{_n(a[0])}" y1="{_n(a[1])}" x2="{_n(b[0])}" y2="{_n(b[1])}"'
            + _attrs(stroke=stroke, stroke_width=_n(width), stroke_dasharray=dash, stroke_linecap=cap)
            + "/>"
        )

    def polyline(self, pts, stroke=INK, width=1.0, dash=None, cap="round", join="round"):
        if len(pts) < 2:
            return
        self.raw(
            f'<polyline points="{_poly_points(pts)}" fill="none"'
            + _attrs(stroke=stroke, stroke_width=_n(width), stroke_dasharray=dash,
                     stroke_linecap=cap, stroke_linejoin=join)
            + "/>"
        )

    def polygon(self, pts, fill=LIGHT, stroke="none", width=1.0, dash=None, opacity=None):
        self.raw(
            f'<polygon points="{_poly_points(pts, close=True)}"'
            + _attrs(fill=fill, stroke=stroke, stroke_width=_n(width),
                     stroke_dasharray=dash, fill_opacity=opacity, stroke_linejoin="round")
            + "/>"
        )

    def path(self, d, fill="none", stroke=INK, width=1.0, dash=None,
             cap="round", join="round", opacity=None):
        self.raw(
            f'<path d="{d}"'
            + _attrs(fill=fill, stroke=stroke, stroke_width=_n(width),
                     stroke_dasharray=dash, stroke_linecap=cap, stroke_linejoin=join,
                     fill_opacity=opacity)
            + "/>"
        )

    def circle(self, c, r, fill="none", stroke=INK, width=1.0, dash=None):
        self.raw(
            f'<circle cx="{_n(c[0])}" cy="{_n(c[1])}" r="{_n(r)}"'
            + _attrs(fill=fill, stroke=stroke, stroke_width=_n(width), stroke_dasharray=dash)
            + "/>"
        )

    def ellipse(self, c, rx, ry, fill="none", stroke=INK, width=1.0, dash=None):
        self.raw(
            f'<ellipse cx="{_n(c[0])}" cy="{_n(c[1])}" rx="{_n(rx)}" ry="{_n(ry)}"'
            + _attrs(fill=fill, stroke=stroke, stroke_width=_n(width), stroke_dasharray=dash)
            + "/>"
        )

    def dot(self, c, r=2.4, fill=INK):
        self.raw(f'<circle cx="{_n(c[0])}" cy="{_n(c[1])}" r="{_n(r)}" fill="{fill}"/>')

    def ring(self, c, r=2.4, fill="#FFFFFF", stroke=INK, width=1.0):
        self.raw(
            f'<circle cx="{_n(c[0])}" cy="{_n(c[1])}" r="{_n(r)}"'
            + _attrs(fill=fill, stroke=stroke, stroke_width=_n(width))
            + "/>"
        )

    # -- text ---------------------------------------------------------------

    def text(self, p, s, size=LABEL_SIZE, fill=INK, anchor="start", baseline=None):
        if not s:
            return
        self.raw(
            f'<text x="{_n(p[0])}" y="{_n(p[1])}" font-size="{size}" fill="{fill}"'
            + _attrs(text_anchor=None if anchor == "start" else anchor,
                     dominant_baseline=baseline)
            + f">{escape(s)}</text>"
        )

    def caption(self, x, y, lines, size=CAPTION_SIZE, fill=SOFT, spacing=13):
        """A left-aligned block of caption lines, as Algebrica sets them."""
        spans = "".join(
            f'<tspan x="{_n(x)}" y="{_n(y + i * spacing)}">{escape(line)}</tspan>'
            for i, line in enumerate(lines)
        )
        self.raw(
            f'<text font-size="{size}" fill="{fill}" line-spacing="{spacing}">{spans}</text>'
        )

    # -- arrows -------------------------------------------------------------

    def head(self, tip, direction, size=9.0, spread=0.42, fill=INK):
        """A filled triangular arrowhead with its point at `tip`."""
        dx, dy = direction
        norm = math.hypot(dx, dy)
        if norm < 1e-9:
            return
        ux, uy = dx / norm, dy / norm
        bx, by = tip[0] - ux * size, tip[1] - uy * size
        hw = size * spread
        pts = [tip, (bx - uy * hw, by + ux * hw), (bx + uy * hw, by - ux * hw)]
        self.raw(
            f'<polygon points="{_poly_points(pts, close=True)}" fill="{fill}"'
            ' stroke="none" stroke-linejoin="round"/>'
        )

    def arrow(self, a, b, stroke=INK, width=1.0, size=9.0, spread=0.42,
              dash=None, trim=0.0):
        """A stroke from `a` to `b` ending in a filled head at `b`."""
        dx, dy = b[0] - a[0], b[1] - a[1]
        length = math.hypot(dx, dy)
        if length < 1e-9:
            return
        ux, uy = dx / length, dy / length
        foot = (b[0] - ux * size * 0.82, b[1] - uy * size * 0.82)
        start = (a[0] + ux * trim, a[1] + uy * trim)
        self.line(start, foot, stroke=stroke, width=width, dash=dash)
        self.head(b, (ux, uy), size=size, spread=spread, fill=stroke)

    # -- axes ---------------------------------------------------------------

    def axes(self, origin, loaded, stroke=AXIS, width=1.0, size=9.0,
             labels=None, label_fill=AXIS, label_size=12, nudge=0.0):
        """Draw axis arrows from `origin` along each given axis vector.

        `loaded` is a list of (vector, label, label_offset) where each vector is
        the tip in pixels and the offset shifts the label radially outward.
        """
        for i, (tip, label) in enumerate(loaded):
            self.arrow(origin, tip, stroke=stroke, width=width, size=size)
            if label:
                dx, dy = tip[0] - origin[0], tip[1] - origin[1]
                norm = math.hypot(dx, dy) or 1.0
                ux, uy = dx / norm, dy / norm
                off = nudge
                px = tip[0] + ux * (6 + off)
                py = tip[1] + uy * (6 + off)
                anchor = "middle"
                if abs(ux) > 0.45:
                    anchor = "start" if ux > 0 else "end"
                self.text((px, py + 4), label, size=label_size,
                          fill=label_fill, anchor=anchor)

    # -- dimensions ---------------------------------------------------------

    def dim(self, a, b, label, offset=0.0, side=1.0, color=SOFT, width=0.9,
            label_size=SMALL_SIZE, tick=4.0, text_shift=4.0):
        """A dimension line between `a` and `b` with end ticks and a label.

        `offset` shifts the line perpendicular to a-b, on `side` of it.
        """
        dx, dy = b[0] - a[0], b[1] - a[1]
        length = math.hypot(dx, dy) or 1.0
        ux, uy = dx / length, dy / length
        nx, ny = -uy * side, ux * side
        a1 = (a[0] + nx * offset, a[1] + ny * offset)
        b1 = (b[0] + nx * offset, b[1] + ny * offset)
        self.line(a1, b1, stroke=color, width=width)
        for p in (a1, b1):
            self.line((p[0] - ux * tick, p[1] - uy * tick),
                      (p[0] + ux * tick, p[1] + uy * tick),
                      stroke=color, width=width)
        mid = ((a1[0] + b1[0]) / 2, (a1[1] + b1[1]) / 2)
        lx = mid[0] + nx * (text_shift + 5)
        ly = mid[1] + ny * (text_shift + 5)
        anchor = "middle"
        base = None
        if abs(nx) > 0.7:
            anchor = "start" if nx > 0 else "end"
            base = "middle"
        self.text((lx, ly), label, size=label_size, fill=color,
                  anchor=anchor, baseline=base)

    # -- angles -------------------------------------------------------------

    def arc(self, centre, radius, start_deg, end_deg, stroke=SOFT, width=0.9,
            dash=None):
        a0 = math.radians(start_deg)
        a1 = math.radians(end_deg)
        p0 = (centre[0] + radius * math.cos(a0), centre[1] - radius * math.sin(a0))
        p1 = (centre[0] + radius * math.cos(a1), centre[1] - radius * math.sin(a1))
        sweep = end_deg - start_deg
        large = 1 if abs(sweep) > 180 else 0
        flag = 1 if sweep > 0 else 0
        self.path(
            f"M {_n(p0[0])} {_n(p0[1])} A {_n(radius)} {_n(radius)} 0 {large} {flag} "
            f"{_n(p1[0])} {_n(p1[1])}",
            stroke=stroke, width=width, dash=dash,
        )

    def angle(self, centre, radius, start_deg, end_deg, label=None,
              label_radius=None, stroke=SOFT, width=0.9, size=SMALL_SIZE,
              label_fill=SOFT):
        self.arc(centre, radius, start_deg, end_deg, stroke=stroke, width=width)
        if label:
            mid = math.radians((start_deg + end_deg) / 2)
            r = radius if label_radius is None else label_radius
            self.text(
                (centre[0] + r * math.cos(mid), centre[1] - r * math.sin(mid) + 4),
                label, size=size, fill=label_fill, anchor="middle",
            )

    def right_angle(self, corner, u, v, size=7.0, stroke=SOFT, width=0.85):
        """The little square that marks a right angle at `corner`."""
        ux, uy = u
        vx, vy = v
        nu = math.hypot(ux, uy) or 1.0
        nv = math.hypot(vx, vy) or 1.0
        ux, uy = ux / nu, uy / nu
        vx, vy = vx / nv, vy / nv
        p0 = (corner[0] + ux * size, corner[1] + uy * size)
        p1 = (p0[0] + vx * size, p0[1] + vy * size)
        p2 = (corner[0] + vx * size, corner[1] + vy * size)
        self.polyline([p0, p1, p2], stroke=stroke, width=width, cap="butt")

    # -- curves -------------------------------------------------------------

    def smooth(self, pts, **kw):
        """A cubic path through `pts`, using the Catmull-Rom construction."""
        if len(pts) < 2:
            return
        d = smooth_d(pts)
        kw.setdefault("stroke", INK)
        self.path(d, **kw)

    def curve_of(self, fn, x0, x1, steps, panel, **kw):
        """Plot `fn` over [x0, x1] and draw it smoothly."""
        pts = [panel(x, fn(x)) for x in _linspace(x0, x1, steps)]
        self.smooth(pts, **kw)
        return pts

    # -- output -------------------------------------------------------------

    def render(self):
        head = (
            '<svg xmlns="http://www.w3.org/2000/svg" '
            f'width="{self.width}" height="{self.height}" '
            f'viewBox="0 0 {self.width} {self.height}" role="img" '
            'aria-labelledby="fig-title fig-desc" '
            f'font-family="{FAMILY}" fill="none" '
            'stroke-linecap="round" stroke-linejoin="round">'
        )
        parts = [head]
        if self.title:
            parts.append(f'<title id="fig-title">{escape(self.title)}</title>')
        if self.desc:
            parts.append(f'<desc id="fig-desc">{escape(self.desc)}</desc>')
        parts.extend(self.body)
        parts.append("</svg>")
        return "\n".join(parts) + "\n"

    def save(self, path):
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(self.render())


# --- curves ----------------------------------------------------------------


def _linspace(a, b, n):
    if n == 1:
        return [a]
    step = (b - a) / (n - 1)
    return [a + i * step for i in range(n)]


_COORD = re.compile(r'(?:^|\s)(?:x|y|x1|y1|x2|y2|cx|cy)="(-?[\d.]+)"')
_POINTS = re.compile(r'points="([^"]+)"')


def validate(text, width, height, margin=2.0):
    """Report coordinates that fall outside the canvas, or on a zero viewBox."""
    problems = []
    if width <= 0 or height <= 0:
        problems.append("empty canvas")
    lo_x, lo_y = -margin, -margin
    hi_x, hi_y = width + margin, height + margin
    bad = 0
    for m in _COORD.finditer(text):
        v = float(m.group(1))
        key = m.group(0).strip().split("=")[0]
        if key in ("x", "x1", "x2", "cx") and not (lo_x <= v <= hi_x):
            bad += 1
        if key in ("y", "y1", "y2", "cy") and not (lo_y <= v <= hi_y):
            bad += 1
    if bad:
        problems.append(f"{bad} coordinate(s) outside the canvas")
    for m in _POINTS.finditer(text):
        for pair in m.group(1).split():
            if "," not in pair:
                continue
            px, py = pair.split(",")
            if not (lo_x <= float(px) <= hi_x) or not (lo_y <= float(py) <= hi_y):
                bad += 1
    if bad > 0 and not problems:
        problems.append(f"{bad} point(s) outside the canvas")
    return problems



def smooth_d(pts, tension=1.0):
    """Catmull-Rom spline through `pts`, returned as a path `d` string."""
    p = [pts[0]] + list(pts) + [pts[-1]]
    out = [f"M {_n(pts[0][0])} {_n(pts[0][1])}"]
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) * tension / 6.0,
              p1[1] + (p2[1] - p0[1]) * tension / 6.0)
        c2 = (p2[0] - (p3[0] - p1[0]) * tension / 6.0,
              p2[1] - (p3[1] - p1[1]) * tension / 6.0)
        out.append(
            f"C {_n(c1[0])} {_n(c1[1])} {_n(c2[0])} {_n(c2[1])} "
            f"{_n(p2[0])} {_n(p2[1])}"
        )
    return " ".join(out)


# --- flat panels -----------------------------------------------------------


class Panel:
    """Maps maths coordinates to pixels inside a rectangular panel.

    `rect` is (x, y, w, h) in pixels and names the *plotting* box, the region
    the data limits map onto.  With `equal=True` both axes share one scale,
    taken from the tighter of the two, and the box is centred.
    """

    def __init__(self, rect, xlim, ylim, equal=False):
        x, y, w, h = rect
        self.x, self.y, self.w, self.h = x, y, w, h
        self.xlim = xlim
        self.ylim = ylim
        spanx = xlim[1] - xlim[0]
        spany = ylim[1] - ylim[0]
        if equal:
            s = min(w / spanx, h / spany)
            self.sx = self.sy = s
            self.cx = x + w / 2
            self.cy = y + h / 2
            self.ox = (xlim[0] + xlim[1]) / 2
            self.oy = (ylim[0] + ylim[1]) / 2
        else:
            self.sx = w / spanx
            self.sy = h / spany
            self.cx = x
            self.cy = y + h
            self.ox = xlim[0]
            self.oy = ylim[0]

    def __call__(self, x, y):
        return (self.cx + (x - self.ox) * self.sx, self.cy - (y - self.oy) * self.sy)

    def invert(self, px, py):
        return (self.ox + (px - self.cx) / self.sx,
                self.oy + (self.cy - py) / self.sy)



# --- the third dimension ---------------------------------------------------

# The screen rows of the usual axonometric view: a unit step along x moves one
# unit right and a third of a unit down, a unit step along y moves back to the
# right and up, and a unit step along z moves straight up.
BASIS = ((1.00, 0.58, 0.00),
         (0.32, -0.52, -1.00))


class Cam:
    """An axonometric camera for the three-dimensional panels.

    The drawing basis is fixed, so every figure shares one point of view.  The
    null direction of that basis is the line of sight, which is what the
    occlusion test marches along.
    """

    def __init__(self, origin, scale, basis=BASIS, flip=False):
        self.ox, self.oy = origin
        self.s = scale
        self.row_x = basis[0]
        self.row_y = basis[1]
        self.normal = unit(cross(self.row_x, self.row_y))
        if flip:
            self.normal = mul(self.normal, -1.0)
        self.away = self.normal       # points from the eye into the scene

    def __call__(self, x, y, z=0.0):
        rx, ry, rz = self.row_x
        ux, uy, uz = self.row_y
        return (self.ox + self.s * (rx * x + ry * y + rz * z),
                self.oy + self.s * (ux * x + uy * y + uz * z))

    def depth(self, x, y, z=0.0):
        n = self.normal
        return n[0] * x + n[1] * y + n[2] * z

    def flat(self, p):
        return (p[0], p[1])


def unit(v):
    n = math.sqrt(sum(c * c for c in v)) or 1.0
    return tuple(c / n for c in v)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def mul(a, k):
    return tuple(x * k for x in a)


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


# --- occlusion -------------------------------------------------------------


def hidden(cam, fn, xlim, ylim, p, steps=72, reach=3.0, pad=0.0):
    """True when the graph of `fn` stands between the eye and the point `p`.

    The test walks the line of sight outwards from `p` and looks for a place
    where the ray meets the surface again: at such a crossing the surface lies
    nearer the eye than `p` does, so `p` is behind it.
    """
    span = max(xlim[1] - xlim[0], ylim[1] - ylim[0])
    n = cam.away
    gx = pad or 0.0
    prev = None
    for i in range(steps + 1):
        t = (0.05 + (reach - 0.05) * i / steps) * span
        q = (p[0] - n[0] * t, p[1] - n[1] * t, p[2] - n[2] * t)
        if not (xlim[0] - gx <= q[0] <= xlim[1] + gx
                and ylim[0] - gx <= q[1] <= ylim[1] + gx):
            prev = None
            continue
        g = q[2] - fn(q[0], q[1])
        if prev is not None and (g > 0.0) != (prev > 0.0):
            return True
        prev = g
    return False


def visible_runs(cam, pts3, fn, xlim, ylim, steps=72, pad=0.0):
    """Split a 3-D polyline into the runs the surface does not hide."""
    runs = []
    cur = []
    for p in pts3:
        if hidden(cam, fn, xlim, ylim, p, steps=steps, pad=pad):
            if len(cur) > 1:
                runs.append(cur)
            cur = []
        else:
            cur.append(p)
    if len(cur) > 1:
        runs.append(cur)
    return runs


def curve3(svg, cam, pts3, fn=None, xlim=None, ylim=None, stroke=INK,
           width=1.6, dash=None, hidden_dash=None, steps=72, pad=0.0):
    """Draw the projected 3-D curve, hiding the parts the surface blocks."""
    if fn is None:
        svg.polyline([cam(*p) for p in pts3], stroke=stroke, width=width, dash=dash)
        return
    runs = visible_runs(cam, pts3, fn, xlim, ylim, steps=steps, pad=pad)
    if hidden_dash:
        for run in complement_runs(pts3, runs):
            svg.polyline([cam(*q) for q in run], stroke=stroke,
                         width=max(0.6, width * 0.8), dash=hidden_dash)
    for run in runs:
        svg.polyline([cam(*q) for q in run], stroke=stroke, width=width, dash=dash)


def complement_runs(pts3, runs):
    """The stretches of `pts3` that lie outside every run."""
    inside = set()
    for run in runs:
        for p in run:
            inside.add(p)
    out = []
    cur = []
    for p in pts3:
        if p in inside:
            if len(cur) > 1:
                out.append(cur)
            cur = []
        else:
            cur.append(p)
    if len(cur) > 1:
        out.append(cur)
    return out


def wire_graph(svg, cam, fn, xlim, ylim, nu=7, nv=7, steps=80,
               stroke=AXIS, width=0.85, hidden_dash=None,
               emphasize=(), pad=0.0):
    """The graph of `fn` as two families of parameter curves.

    `emphasize` holds (family, value) pairs — ("u", x0) for a curve at constant
    x and ("v", y0) for one at constant y — which are drawn in ink on top.
    """
    curves = []
    for i in range(nu):
        x = lerp(xlim[0], xlim[1], i / (nu - 1)) if nu > 1 else 0.0
        curves.append(("u", x, [(x, y, fn(x, y))
                                for y in _linspace(ylim[0], ylim[1], steps)]))
    for j in range(nv):
        y = lerp(ylim[0], ylim[1], j / (nv - 1)) if nv > 1 else 0.0
        curves.append(("v", y, [(x, y, fn(x, y))
                                for x in _linspace(xlim[0], xlim[1], steps)]))

    def marked(kind, value):
        return any(k == kind and abs(value - v) < 1e-6 for k, v in emphasize)

    for kind, value, pts in curves:
        if marked(kind, value):
            continue
        curve3(svg, cam, pts, fn, xlim, ylim, stroke=stroke, width=width,
               hidden_dash=hidden_dash, pad=pad)
    for kind, value, pts in curves:
        if not marked(kind, value):
            continue
        curve3(svg, cam, pts, fn, xlim, ylim, stroke=INK, width=1.9,
               hidden_dash="3 3", pad=pad)


def graph_edge(svg, cam, fn, xlim, ylim, stroke=AXIS, width=0.85, steps=80,
               sides="tblr"):
    """Trace the boundary of the graph over a rectangle in the domain."""
    edges = {
        "t": [(x, ylim[1], fn(x, ylim[1])) for x in _linspace(xlim[0], xlim[1], steps)],
        "b": [(x, ylim[0], fn(x, ylim[0])) for x in _linspace(xlim[0], xlim[1], steps)],
        "l": [(xlim[0], y, fn(xlim[0], y)) for y in _linspace(ylim[0], ylim[1], steps)],
        "r": [(xlim[1], y, fn(xlim[1], y)) for y in _linspace(ylim[0], ylim[1], steps)],
    }
    for side in sides:
        curve3(svg, cam, edges[side], fn, xlim, ylim, stroke=stroke, width=width)


# --- points, lines and faces in space --------------------------------------


def line3(svg, cam, a, b, **kw):
    svg.line(cam(*a), cam(*b), **kw)


def arrow3(svg, cam, a, b, stroke=INK, width=1.1, size=9.0, dash=None):
    svg.arrow(cam(*a), cam(*b), stroke=stroke, width=width, size=size, dash=dash)


def poly3(svg, cam, pts, **kw):
    svg.polygon([cam(*p) for p in pts], **kw)


def path3(svg, cam, pts, **kw):
    svg.polyline([cam(*p) for p in pts], **kw)


def circle3(cam, centre, radius, plane="z", steps=72, a0=0.0, a1=360.0, scale=1.0):
    """Points of a circle in one of the coordinate planes, projected."""
    pts = []
    n = max(2, int(steps * abs(a1 - a0) / 360.0) + 1)
    for i in range(n):
        t = math.radians(a0 + (a1 - a0) * i / (n - 1))
        c, s = radius * math.cos(t) * scale, radius * math.sin(t)
        if plane == "z":
            p = (centre[0] + c, centre[1] + s, centre[2])
        elif plane == "x":
            p = (centre[0], centre[1] + c, centre[2] + s)
        else:
            p = (centre[0] + c, centre[1], centre[2] + s)
        pts.append(cam(*p))
    return pts


def arc3(cam, centre, radius, plane, a0, a1, steps=48):
    return circle3(cam, centre, radius, plane, steps=steps, a0=a0, a1=a1)


def triad(svg, origin, scale=26.0, labels=("x", "y", "z"), stroke=AXIS,
          width=1.0, size=11, label_fill=AXIS, gap=5.0, basis=BASIS):
    """A small orientation gauge: three short arrows sharing one origin."""
    cam = Cam(origin, scale, basis)
    for name in labels:
        v = {"x": (1, 0, 0), "y": (0, 1, 0), "z": (0, 0, 1)}[name]
        tip = cam(*v)
        svg.arrow(origin, tip, stroke=stroke, width=width, size=7.0)
        dx, dy = tip[0] - origin[0], tip[1] - origin[1]
        n = math.hypot(dx, dy) or 1.0
        anchor = "middle"
        if dx / n > 0.4:
            anchor = "start"
        elif dx / n < -0.4:
            anchor = "end"
        svg.text((tip[0] + dx / n * gap, tip[1] + dy / n * gap + 4), name,
                 size=size, fill=label_fill, anchor=anchor)


# --- shaded facets, for solids that are convex enough for painter's order ---

TONE_LIT = "#F1ECEB"
TONE_MID = "#E9E3E2"
TONE_DIM = "#DED7D5"


def tone_for(normal, lx=-0.42, ly=-0.55, lz=0.72):
    """One of three tones, chosen as if lit from the front left above."""
    L = unit((lx, ly, lz))
    lam = dot(unit(normal), L)
    if lam > 0.30:
        return TONE_LIT
    if lam > -0.12:
        return TONE_MID
    return TONE_DIM


def graph_facets(fn, xlim, ylim, nx, ny):
    """Quads of the graph z = fn(x, y), each with a normal and a depth."""
    xs = _linspace(xlim[0], xlim[1], nx + 1)
    ys = _linspace(ylim[0], ylim[1], ny + 1)
    zs = [[fn(x, y) for y in ys] for x in xs]
    facets = []
    for i in range(nx):
        for j in range(ny):
            a = (xs[i], ys[j], zs[i][j])
            b = (xs[i + 1], ys[j], zs[i + 1][j])
            c = (xs[i + 1], ys[j + 1], zs[i + 1][j + 1])
            d = (xs[i], ys[j + 1], zs[i][j + 1])
            e1 = sub(b, a)
            e2 = sub(d, a)
            normal = cross(e1, e2)
            if normal[2] < 0:
                normal = mul(normal, -1.0)
            facets.append(((a, b, c, d), normal))
    return facets


def draw_graph(svg, cam, fn, xlim, ylim, nx=18, ny=18, seam=0.5):
    """Paint the graph of `fn` as shaded facets, far ones first."""
    facets = graph_facets(fn, xlim, ylim, nx, ny)
    facets.sort(key=lambda f: -sum(cam.depth(*p) for p in f[0]) / 4.0)
    for quad, normal in facets:
        tone = tone_for(normal)
        svg.polygon([cam(*p) for p in quad], fill=tone, stroke=tone, width=seam)


def face(svg, cam, pts3, fill=LIGHT, stroke="none", width=1.0, opacity=None,
         dash=None):
    """A flat face given by its ordered corners."""
    svg.polygon([cam(*p) for p in pts3], fill=fill, stroke=stroke,
                width=width, opacity=opacity, dash=dash)


def graph_under(svg, cam, fn, xlim, ylim, z0, fill=LIGHT, opacity=None):
    """The wall from a rectangle in the plane z = z0 up to the graph."""
    outline = ([(x, ylim[0], z0) for x in _linspace(xlim[0], xlim[1], 24)]
               + [(xlim[1], y, z0) for y in _linspace(ylim[0], ylim[1], 24)]
               + [(x, ylim[1], z0) for x in _linspace(xlim[1], xlim[0], 24)]
               + [(xlim[0], y, z0) for y in _linspace(ylim[1], ylim[0], 24)])
    svg.polygon([cam(*p) for p in outline], fill=fill, stroke="none", opacity=opacity)


def normal_3d(fn, x, y, eps=1e-5):
    """The upward unit normal of the graph z = fn(x, y)."""
    fx = (fn(x + eps, y) - fn(x - eps, y)) / (2 * eps)
    fy = (fn(x, y + eps) - fn(x, y - eps)) / (2 * eps)
    return unit((-fx, -fy, 1.0))


def plane_patch(fn, xlim, ylim, steps=24):
    """The boundary of a rectangle in the plane z = fn(x, y), in 3-D."""
    xs = _linspace(xlim[0], xlim[1], steps)
    ys = _linspace(ylim[0], ylim[1], steps)
    return ([(x, ylim[0], fn(x, ylim[0])) for x in xs]
            + [(xlim[1], y, fn(xlim[1], y)) for y in ys]
            + [(x, ylim[1], fn(x, ylim[1])) for x in reversed(xs)]
            + [(xlim[0], y, fn(xlim[0], y)) for y in reversed(ys)])


# --- two-dimensional panels ------------------------------------------------


def axes2d(svg, panel, xspan, yspan, origin=(0.0, 0.0), labels=("x", "y"),
           stroke=AXIS, width=1.0, size=11, length_x=None, length_y=None):
    """Axes through `origin`, with arrows at the far ends of the spans."""
    ox, oy = origin
    ax = length_x if length_x is not None else xspan[1]
    ay = length_y if length_y is not None else yspan[1]
    tips = ((panel(ax, oy), labels[0] if labels else None),
            (panel(ox, ay), labels[1] if len(labels) > 1 else None))
    for tip, name in tips:
        base = panel(ox, oy)
        svg.arrow(base, tip, stroke=stroke, width=width, size=8.0)
        if name:
            dx, dy = tip[0] - base[0], tip[1] - base[1]
            if abs(dx) > abs(dy):
                svg.text((tip[0] + 4, tip[1] + 10), name, size=size, fill=stroke,
                         anchor="middle")
            else:
                svg.text((tip[0] - 9, tip[1] + 4), name, size=size, fill=stroke,
                         anchor="middle")


def arrow_at(svg, base, vec, stroke=INK, width=1.0, size=7.5, tail=0.0):
    """An arrow drawn from `base` along the pixel vector `vec`."""
    n = math.hypot(vec[0], vec[1]) or 1.0
    u = (vec[0] / n, vec[1] / n)
    a = (base[0] + u[0] * tail, base[1] + u[1] * tail)
    b = (base[0] + vec[0], base[1] + vec[1])
    svg.arrow(a, b, stroke=stroke, width=width, size=size)


def leader(svg, a, b, stroke=FADE, width=0.8, size=6.0):
    """A thin leader line with no head, used to tie a label to a point."""
    svg.line(a, b, stroke=stroke, width=width)


# --- contours --------------------------------------------------------------


def contour_segments(f, xlim, ylim, level, nx=90, ny=90):
    """Marching squares: the segments where f = level inside the box."""
    xs = _linspace(xlim[0], xlim[1], nx + 1)
    ys = _linspace(ylim[0], ylim[1], ny + 1)
    v = [[f(x, y) - level for y in ys] for x in xs]
    segs = []
    for i in range(nx):
        for j in range(ny):
            a, b = v[i][j], v[i + 1][j]
            c, d = v[i + 1][j + 1], v[i][j + 1]
            pts = []
            if (a > 0) != (b > 0):
                pts.append((xs[i] + (xs[i + 1] - xs[i]) * a / (a - b), ys[j]))
            if (b > 0) != (c > 0):
                pts.append((xs[i + 1], ys[j] + (ys[j + 1] - ys[j]) * b / (b - c)))
            if (c > 0) != (d > 0):
                pts.append((xs[i + 1] + (xs[i] - xs[i + 1]) * c / (c - d), ys[j + 1]))
            if (d > 0) != (a > 0):
                pts.append((xs[i], ys[j + 1] + (ys[j] - ys[j + 1]) * d / (d - a)))
            if len(pts) == 2:
                segs.append((pts[0], pts[1]))
            elif len(pts) == 4:
                segs.append((pts[0], pts[1]))
                segs.append((pts[2], pts[3]))
    return segs


def simplify(pts, tol):
    """Douglas-Peucker thinning of a polyline."""
    if len(pts) < 3 or tol <= 0:
        return pts
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        i, j = stack.pop()
        ax, ay = pts[i]
        bx, by = pts[j]
        dx, dy = bx - ax, by - ay
        norm = math.hypot(dx, dy)
        best, index = -1.0, -1
        for m in range(i + 1, j):
            px, py = pts[m]
            if norm < 1e-12:
                d = math.hypot(px - ax, py - ay)
            else:
                d = abs(dy * (px - ax) - dx * (py - ay)) / norm
            if d > best:
                best, index = d, m
        if best > tol and index > 0:
            keep[index] = True
            stack.append((i, index))
            stack.append((index, j))
    return [p for p, k in zip(pts, keep) if k]


def contour_lines(f, xlim, ylim, level, nx=90, ny=90, tolerance=0.0):
    """The same contours, joined into polylines."""
    segs = contour_segments(f, xlim, ylim, level, nx, ny)
    key = {}

    def k(p):
        return (round(p[0], 6), round(p[1], 6))

    for s in segs:
        key.setdefault(k(s[0]), []).append(s)
        key.setdefault(k(s[1]), []).append(s)
    used = set()
    lines = []
    for s in segs:
        if id(s) in used:
            continue
        used.add(id(s))
        pts = [s[0], s[1]]
        grew = True
        while grew:
            grew = False
            for end in (pts[-1], pts[0]):
                for t in key.get(k(end), []):
                    if id(t) in used:
                        continue
                    other = t[1] if k(t[0]) == k(end) else t[0]
                    used.add(id(t))
                    if end is pts[-1]:
                        pts.append(other)
                    else:
                        pts.insert(0, other)
                    grew = True
                    break
                if grew:
                    break
        lines.append(simplify(pts, tolerance) if tolerance else pts)
    return [l for l in lines if len(l) > 3]


def draw_contours(svg, panel, f, xlim, ylim, levels, stroke=AXIS, width=0.9,
                  dash=None, nx=90, ny=90, tolerance=0.004):
    """Draw a family of level curves of `f`."""
    span = max(xlim[1] - xlim[0], ylim[1] - ylim[0])
    for level in levels:
        for line in contour_lines(f, xlim, ylim, level, nx, ny,
                                  tolerance * span):
            svg.polyline([panel(x, y) for x, y in line], stroke=stroke,
                         width=width, dash=dash)


def region_fill(svg, panel, pts, fill=LIGHT, stroke="none", width=1.0, opacity=None):
    svg.polygon([panel(*p) for p in pts], fill=fill, stroke=stroke,
                width=width, opacity=opacity)


# --- solids ----------------------------------------------------------------


def box_corners(lo, hi):
    """The eight corners of an axis-aligned box, in a fixed order."""
    (x0, y0, z0), (x1, y1, z1) = lo, hi
    return {(0, 0, 0): (x0, y0, z0), (1, 0, 0): (x1, y0, z0),
            (0, 1, 0): (x0, y1, z0), (1, 1, 0): (x1, y1, z0),
            (0, 0, 1): (x0, y0, z1), (1, 0, 1): (x1, y0, z1),
            (0, 1, 1): (x0, y1, z1), (1, 1, 1): (x1, y1, z1)}


BOX_FACES = {
    "front": [(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)],
    "back": [(0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)],
    "left": [(0, 0, 0), (0, 1, 0), (0, 1, 1), (0, 0, 1)],
    "right": [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)],
    "top": [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)],
    "bottom": [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)],
}


def draw_box(svg, cam, lo, hi, fills=None, stroke=INK, width=1.0,
             hidden=((0, 0, 0), (0, 1, 0)), visible=("front", "right", "top")):
    """An axis-aligned box, with the three edges at the far corner dashed."""
    corners = box_corners(lo, hi)
    fills = fills or {}
    for name in ("back", "left", "bottom", "front", "right", "top"):
        if name not in fills:
            continue
        svg.polygon([cam(*corners[k]) for k in BOX_FACES[name]],
                    fill=fills[name], stroke="none")
    edges = [
        ((0, 0, 0), (1, 0, 0)), ((1, 0, 0), (1, 1, 0)), ((1, 1, 0), (0, 1, 0)),
        ((0, 1, 0), (0, 0, 0)), ((0, 0, 1), (1, 0, 1)), ((1, 0, 1), (1, 1, 1)),
        ((1, 1, 1), (0, 1, 1)), ((0, 1, 1), (0, 0, 1)), ((0, 0, 0), (0, 0, 1)),
        ((1, 0, 0), (1, 0, 1)), ((1, 1, 0), (1, 1, 1)), ((0, 1, 0), (0, 1, 1)),
    ]
    hidden_set = {(0, 0, 0), (1, 0, 0), (0, 1, 0)}
    for a, b in edges:
        if a in hidden_set and b in hidden_set:
            svg.line(cam(*corners[a]), cam(*corners[b]), stroke=AXIS, width=0.85,
                     dash="4 3")
        else:
            svg.line(cam(*corners[a]), cam(*corners[b]), stroke=stroke, width=width)


def sphere_ellipse(cam, radius):
    """The projected silhouette of a sphere, as (rx, ry, degrees)."""
    r0, r1 = cam.row_x, cam.row_y
    a2 = dot(r0, r0)
    b2 = dot(r1, r1)
    c = dot(r0, r1)
    tr = a2 + b2
    det = a2 * b2 - c * c
    disc = math.sqrt(max(0.0, tr * tr / 4.0 - det))
    l1, l2 = tr / 2.0 + disc, tr / 2.0 - disc
    theta = 0.5 * math.atan2(2.0 * c, a2 - b2)
    return (cam.s * radius * math.sqrt(l1), cam.s * radius * math.sqrt(l2),
            math.degrees(theta))


def sphere(svg, cam, centre, radius, fill="none", stroke=INK, width=1.2,
           dash=None):
    rx, ry, theta = sphere_ellipse(cam, radius)
    c = cam(*centre)
    svg.raw(
        f'<ellipse cx="{_n(c[0])}" cy="{_n(c[1])}" rx="{_n(rx)}" ry="{_n(ry)}"'
        f' fill="{fill}" stroke="{stroke}" stroke-width="{_n(width)}"'
        + (f' stroke-dasharray="{dash}"' if dash else "")
        + f' transform="rotate({_n(theta)} {_n(c[0])} {_n(c[1])})"/>'
    )


def pole_line(svg, cam, centre, radius, u, stroke=FADE, width=0.8, dash=None):
    """The outline of the silhouette circle's two poles, for a sphere."""
    u = unit(u)
    a = add(centre, mul(u, radius))
    b = sub(centre, mul(u, radius))
    svg.line(cam(*a), cam(*b), stroke=stroke, width=width, dash=dash)


def at(svg, pos, label, dx=0.0, dy=0.0, size=10, fill=INK, anchor="start",
       margin=8.0):
    """A label near a projected point, nudged by (dx, dy) and kept on canvas."""
    x = min(max(pos[0] + dx, margin), svg.width - margin)
    y = min(max(pos[1] + dy, margin), svg.height - margin)
    svg.text((x, y), label, size=size, fill=fill, anchor=anchor)


def note(svg, x, y, lines, size=9, fill=SOFT, spacing=12, anchor="start"):
    """A few short lines of annotation set in one block."""
    spans = "".join(
        f'<tspan x="{_n(x)}" y="{_n(y + i * spacing)}">{escape(line)}</tspan>'
        for i, line in enumerate(lines)
    )
    svg.raw(f'<text font-size="{size}" fill="{fill}" text-anchor="{anchor}">'
            f"{spans}</text>")
