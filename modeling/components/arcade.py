"""010 · Entry, two unequal terraces and the arched joinery from H74–76 & F010-04.

Scrolls and fretwork use a simplified repeating pattern. All dimensions are
estimates in metres in a local frame on the outer face of the central wall.
"""

import itertools
from math import cos, pi, sin, tau

from .masonry import casement, lathe, ring
from .mesh import angles
from .paint import GLASS

RUBY = "7d2e2a"
TERRACOTTA = "a14636"
IRON = "413534"
STONE = "e0ceb0"
BONE = "faebc9"
ASH = "968478"
SLATE = "776960"
FLOOR = 0.671
SPRING = 7.391
RADIUS = 0.785
WINDOWS = (-3.947, -1.051, 1.051, 3.947)
COLS = (-5.397, -1.799, 1.799, 5.397)
DOOR = (0, FLOOR, 3.841, 3.45)


def outline(g, x, y, z, points, width, colour):
    """Shallow metal and timber fretwork seen from outside the opening."""
    if g.motion:
        return
    # A single connected ribbon rather than hundreds of cylindrical bars.
    vertices = []
    for i, (u, v) in enumerate(points):
        a, b = points[max(i - 1, 0)]
        c, d = points[min(i + 1, len(points) - 1)]
        scale = width * 0.5 / max(0.00001, ((c - a) ** 2 + (d - b) ** 2) ** 0.5)
        vertices.extend((x + u + s * (d - b) * scale, y, z + v - s * (c - a) * scale) for s in (-1, 1))
    g.mesh(vertices, [(i, i + 1, i + 3, i + 2) for i in range(0, len(vertices) - 2, 2)], colour)


def double_light(g, x, z, w, h):
    """Wrought diamond-and-cross divisions in each upper leaf."""
    g.block(x, 0.062, z, w, 0.075, h, GLASS)
    if g.motion:
        return
    g.block(x, 0.018, z, w + 0.04, 0.027, 0.041, TERRACOTTA)
    for s in (-1, 1):
        g.block(x + s * w * 0.52, 0.012, z, 0.074, 0.074, h + 0.064, RUBY)
    step = w / 2
    n = round(h / step)
    for j in range(n):
        a = h * j / n
        outline(
            g,
            x,
            -0.014,
            z + a,
            [(0, 0), (-step, h / n / 2), (0, h / n), (step, h / n / 2), (0, 0)],
            0.038,
            TERRACOTTA,
        )
        if j:
            g.block(x, 0.01, z + a - 0.014, w, 0.035, 0.029, RUBY)
    for pos in [-0.198, 0.198]:
        g.block(x + pos * w, 0.001, z, 0.026, 0.028, h, RUBY)


def entrance(g):
    _, z, w, h = DOOR
    g.part("Ruby fanlight and doors")
    g.block(0, 0.207, z, w + 0.055, 0.12, h, "492529")
    g.block(0, 0.071, z + 2.543, w, 0.114, 0.916, RUBY)
    g.block(0, -0.012, z + 2.513, w + 0.04, 0.105, 0.108, TERRACOTTA)
    for s in (-1, 1):
        g.block(s * 0.49 * w, 0.049, z, 0.129, 0.193, h, RUBY)
        double_light(g, s * 1.388, z + 2.687, 0.739, 0.643)
    double_light(g, 0, z + 2.687, 1.782, 0.643)
    for i in range(4):
        x = (i - 1.5) * 0.922
        g.block(x, 0.099, z, 0.91, 0.143, 2.537, RUBY)
        double_light(g, x, z + 1.31, 0.637, 1.105)
        for v, d in [(0.119, 0.691), (0.899, 0.315)]:
            g.block(x, 0.012, z + v, 0.716, 0.064, d, TERRACOTTA)
            g.block(x, -0.022, z + v + 0.045, 0.634, 0.031, d - 0.09, RUBY)
        if i in (1, 2):
            a = x * 0.21
            g.block(a, -0.074, z + 1.113, 0.058, 0.092, 0.239, "c69049")
    g.block(0, -0.079, FLOOR - 0.018, w + 0.238, 0.383, 0.051, STONE)


def fanlight(g, x, brick):
    r = RADIUS
    z = SPRING
    g.part("Recessed round fanlights")
    casement(g, x, 5.278, 2 * r, z - 5.278, RUBY, divisions=2, rows=1, light=0)
    for d in [-1, 1]:
        double_light(g, x + 0.384 * d, 5.931, 0.586, 1.327)
    n = 10 if g.motion else 32
    pts = [(x + r * cos(pi * i / n), z + r * sin(pi * i / n)) for i in range(n + 1)]
    g.panel(pts, 0.141, GLASS)
    # Fill the spandrels above each cutout, return the concave reveal to the glazing.
    for (a, b), (c, d) in itertools.pairwise(pts):
        p = [(c, d), (a, b), (a, z + r), (c, z + r)]
        if b > z + r - 1e-5:
            del p[2]
        if d > z + r - 1e-5:
            p.pop()
        g.panel(p, 0, brick)
        g.face([(a, 0, b), (c, 0, d), (c, 0.168, d), (a, 0.168, b)], brick)
    g.block(x, 0.035, z - 0.051, 2 * r, 0.136, 0.093, RUBY)
    for d in (-1, 1):
        a = x + d * (r + 0.126)
        g.column(a, -0.082, 5.264, 0.139, z - 5.279, STONE)
        g.block(a, -0.084, z - 0.064, 0.324, 0.343, 0.079, BONE)
        g.block(a, -0.063, 5.278, 0.339, 0.325, 0.157, STONE)
    for lo, hi, y, c in [
        (-0.101, 0.029, 0.009, RUBY),
        (0.002, 0.259, -0.151, STONE),
        (0.224, 0.271, -0.181, BONE),
        (-0.003, 0.023, -0.18, BONE),
    ]:
        if g.motion and (hi - lo) < 0.064:
            continue
        for j in range(n):
            a, b = pi * j / n, pi * (j + 1) / n

            def edge(t, rho, y=y):
                return (x + (r + rho) * cos(t), y, z + (r + rho) * sin(t))

            l, f, p, q = edge(a, lo), edge(a, hi), edge(b, hi), edge(b, lo)
            g.face([l, f, p, q], c)
            if lo == 0.002:
                g.face([p, f, (f[0], 0.013, f[2]), (p[0], 0.013, p[2])], c)
                g.face([l, q, (q[0], 0.013, q[2]), (l[0], 0.013, l[2])], c)
    if g.motion:
        return
    outline(
        g,
        x,
        0.028,
        z,
        [(0.339 * cos(t), 0.339 * sin(t)) for t in [pi * i / 16 for i in range(17)]],
        0.046,
        TERRACOTTA,
    )
    for j in range(1, 6):
        t = pi * j / 6
        g.beam(
            (x + 0.338 * cos(t), 0.033, z + 0.338 * sin(t)),
            (x + 0.75 * cos(t), 0.033, z + 0.75 * sin(t)),
            0.033,
            TERRACOTTA,
        )
    g.part("Stone volutes")
    for j in range(13):
        a = pi * (j + 0.5) / 13
        v = [a + 0.11 + tau * 1.246 * i / 15 for i in range(16)]
        points = [((0.112 - 0.006 * i) * cos(t), (0.112 - 0.006 * i) * sin(t)) for i, t in enumerate(v)]
        u = x + (r + 0.123) * cos(a)
        w = z + (r + 0.123) * sin(a)
        outline(g, u, -0.154, w, points, 0.032, "a67a55")
        outline(g, u, -0.182, w + 0.011, points, 0.021, BONE)


def pillar(g, x):
    g.part("Porch supports")
    y = -2.791
    g.block(x, y, FLOOR - 0.027, 0.707, 0.709, 1.132, STONE)
    g.block(x, y, FLOOR + 1.068, 0.751, 0.741, 0.076, BONE)
    g.column(x, y, 1.785, 0.294, 3.105, BONE, 0.258, 24)
    if g.motion:
        return
    for line in angles(16):
        u, v = cos(line), sin(line)
        g.rod(
            (x + 0.258 * u, y + 0.258 * v, 4.308),
            (x + 0.25 * u, y + 0.25 * v, 4.823),
            0.016,
            "b69776",
            sides=5,
        )
    lathe(g, x, y, [(4.786, 0.261), (4.815, 0.299), (4.859, 0.303), (4.921, 0.376)], STONE, 24)
    g.block(x, y, 4.889, 0.72, 0.701, 0.078, BONE)


def rail(g, width, z, pitch, upper=False):
    """A face aligned with the outer edge of a terrace."""
    g.part("Upper stone railing" if upper else "Lower stone railing")
    post = 0.268 if upper else 0.392
    count = round(width / pitch)
    space = width / count
    tone = STONE if upper else SLATE
    g.block(0, 0, z, width + post, 0.28, 0.114, tone)
    g.block(0, 0, z + 0.492, width + post + 0.062, 0.308, 0.157, BONE if upper else ASH)
    for i in range(count + 1):
        g.block((i - count / 2) * space, 0, z + 0.077, post, 0.271, 0.443, tone)
    if g.motion:
        return
    for i in range(count):
        x = (i - count / 2 + 0.5) * space
        n = round((space - post) / 0.364)
        cell = (space - post) / n
        for j in range(n):
            u = x + (j - (n - 1) / 2) * cell
            h = z + 0.302
            g.block(u + cell / 2, 0, z + 0.105, 0.026, 0.042, 0.399, IRON)
            if not upper:
                ring(g, u, -0.029, h, 0.178, 0.157, 0.053, IRON, n=16)
            else:
                g.block(u, -0.007, h, cell, 0.047, 0.028, IRON)
                g.block(u, 0, h - 0.189, 0.027, 0.053, 0.38, IRON)
            for a in range(4):
                c = cos(pi * a / 2)
                s = sin(pi * a / 2)
                pts = (
                    [(0.036, 0.176), (0.036, 0.048), (0.121, 0.048), (0.121, 0.107), (0.075, 0.107)]
                    if upper
                    else [(0.16, 0.013), (0.017, 0.013), (0.017, 0.159), (0.055, 0.082), (0.119, 0.078)]
                )
                outline(g, u, -0.02, h, [(c * p - s * q, s * p + c * q) for p, q in pts], 0.023, IRON)


def terrace(g, upper):
    depth = 1.238 if upper else 3.212
    width = 10.762 if upper else 11.798
    post = 0.268 if upper else 0.392
    z = 8.955 if upper else 4.881
    h = 0.517 if upper else 0.504
    g.part("Front terraces")
    g.block(0, -depth / 2, z, width, depth + 0.02, h, STONE if upper else ASH)
    g.block(0, -depth / 2, z + 0.031, width + 0.187, depth + 0.125, 0.111, BONE if upper else SLATE)
    y = -depth + 0.146
    with g.frame((0, y, 0)):
        rail(g, width - post, z + h - 0.036, (width - post) / 6, upper)
    for s in (-1, 1):
        x = s * (width - post) / 2
        with g.frame((x, y * 0.5, 0), s * pi / 2):
            rail(g, -y, z + h - 0.037, 1.61, upper)
        if g.motion:
            continue
        v = 2.49 * s
        lathe(
            g,
            v,
            y * 0.602,
            [(z - 0.269, 0.143), (z - 0.23, 0.159), (z - 0.143, 0.062), (z - 0.137, 0.031), (z, 0.031)],
            IRON,
            12,
        )
        g.column(v, y * 0.602, z - 0.296, 0.084, 0.046, "ffe6b0")


def porch(g):
    g.part("Four granite steps")
    g.block(0, -1.73, -0.122, 12.114, 3.541, FLOOR + 0.122, "ada08c")
    for i in range(4):
        v = -3.752 - 0.371 * i
        h = FLOOR - (i + 1) * 0.15
        g.block(0, v, -0.082, 12.023, 0.48, h + 0.078, "887969")
        g.block(0, v, h - 0.038, 12.093, 0.491, 0.057, "c5b59c")
    for x in COLS:
        pillar(g, x)
    entrance(g)
    terrace(g, False)
    terrace(g, True)
