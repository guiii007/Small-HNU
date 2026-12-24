"""Green glazed roof of 010. One ridge joins two hip-and-gable roofs.

The rising eaves, pointed gables and unequal lengths front and back are
visible in H75 and F010-12. Pitch, tile module and scrolls are illustrative.
All surfaces share a height parameter from ridge (0) to eave (1).
"""

from itertools import pairwise
from math import ceil, cos, pi, sin
from random import Random

from .mesh import mix, tint
from .roofs import arch

CENTRE = 26.58
WIDTH = 7.63
AXIS = -3.16
RUN = 8.124
EAVE = 13.22
HIGH = 17.435
SPLIT = 0.305
LENGTH = 14.212
END = 10.611
LIFT = 1.199
IVORY = "eadac0"
LIME = "f6e7ca"
CYAN = "619486"
GLAZE = "357772"
GREEN = "29635b"
UNDER = "793535"


def flatten(t):
    return max(0, (t - SPLIT) / (1 - SPLIT))


def half(t):
    return END + (LENGTH - END) * flatten(t)


def z(t):
    return EAVE + (HIGH - EAVE) * arch(t)


def swept(t, distance):
    return z(t) + LIFT * max(0, 1 - distance / 2.665) ** 2.35 * flatten(t) ** 2.56


def above(p, dz):
    return p[0], p[1], p[2] + dz


def tile(g, centres, across, color):
    """A single continuous half barrel intersecting the surface along its feet."""
    if len(centres) < 2:
        return
    ring = [(0.071 * cos(i * pi / 4), 0.083 * sin(i * pi / 4) - 0.016) for i in range(5)]
    pts = [(x + dx * across[0], y + dx * across[1], v + dz) for x, y, v in centres for dx, dz in ring]
    faces = []
    for j in range(len(centres) - 1):
        for i in range(4):
            k = 5 * j + i
            faces.append((k, k + 1, k + 6, k + 5))
    a = centres[0]
    b = centres[-1]
    if (b[0] - a[0]) * across[1] - (b[1] - a[1]) * across[0] < 0:
        faces = [tuple(reversed(f)) for f in faces]
    g.mesh(pts, faces, color)


def strip_limits(ticks, limits, u):
    """Clip one tile roll to the linear extents on each side of the gable break."""
    positions = []
    for a, b in pairwise(ticks):
        l, r = limits(a)
        p, q = limits(b)
        first, last = 0, 1
        for d, e in [(u - l, u - p), (r - u, q - u)]:
            if d < 0 and e < 0:
                last = -1
                break
            if d < 0:
                first = max(first, -d / (e - d))
            if e < 0:
                last = min(last, d / (d - e))
        if first >= last - 1e-7:
            continue
        start = a + (b - a) * first
        if not positions or abs(positions[-1] - start) > 1e-6:
            positions.append(start)
        positions.append(a + (b - a) * last)
    return positions


def plane(g, rng, limits, point, across, break_at=0):
    rows = 5 if g.motion else 10
    ts = sorted({SPLIT, break_at, 1, *[i / rows for i in range(rows) if i / rows >= break_at]})
    l0 = min(limits(t)[0] for t in ts)
    r0 = max(limits(t)[1] for t in ts)
    n = max(5, ceil((r0 - l0) / (2.1 if g.motion else 0.679)))
    g.part("Bent tile fields", "Glaze")
    grid = []
    for t in ts:
        l, r = limits(t)
        grid.append([point(l + (r - l) * i / n, t) for i in range(n + 1)])
    for row, nxt in pairwise(grid):
        for i in range(n):
            polygon = [row[i], nxt[i], nxt[i + 1], row[i + 1]]
            if polygon[0] == polygon[-1]:
                polygon.pop()
            area = sum(x * v - y * u for (x, y, _), (u, v, _) in zip(polygon, polygon[1:] + polygon[:1]))
            if area < 0:
                polygon.reverse()
            g.face(polygon, tint(GLAZE, rng.uniform(0.91, 1.067)))
            if not g.motion:
                g.face([above(v, -0.178) for v in polygon[::-1]], UNDER)

    # All samples in a row have equal spacing. Only the lifted end points
    # require subdivisions in the fascia and in the thin lap lines.
    def required(row):
        return (
            [0]
            + [
                j
                for j in range(1, len(row) - 1)
                if abs(row[j - 1][2] - 2 * row[j][2] + row[j + 1][2]) > 0.000001
            ]
            + [len(row) - 1]
        )

    ends = required(grid[-1])
    g.part("Layered eaves")
    for dz, w, h, c in [
        (-0.277, 0.232, 0.304, UNDER),
        (-0.144, 0.257, 0.054, "cc8742"),
        (-0.064, 0.301, 0.134, GREEN),
    ]:
        if g.motion and c != UNDER:
            continue
        g.path([above(grid[-1][j], dz) for j in ends], w, c, h)
    if g.motion:
        return
    g.part("Glazed barrel tiles", "Glaze")
    count = round((r0 - l0) / 0.207)
    for i in range(count):
        u = l0 + (r0 - l0) * (i + 0.5) / count
        tt = strip_limits(ts, limits, u)
        if not tt:
            continue
        profile = [point(u, t) for t in tt]
        tone = mix("32706b", "86b39a", rng.uniform(0.065, 0.86))
        tile(g, profile, across, tone)
        if tt[-1] == 1:
            x, y, v = profile[-1]
            dx, dy, _ = profile[-2]
            delta = max(0.00001, ((x - dx) ** 2 + (y - dy) ** 2) ** 0.5)
            g.rod(
                (x, y, v),
                (x + (x - dx) * 0.211 / delta, y + (y - dy) * 0.211 / delta, v - 0.049),
                0.078,
                tone,
                sides=7,
            )
    g.part("Tile laps", "Glaze")
    # Follow the built mesh, not the analytic curve, to keep each narrow lap
    # just above its individual roof course even at the lifted corners.
    laps = 14 if break_at else 31
    for i in range(1, laps):
        t = break_at + (1 - break_at) * i / laps
        j = next(j for j in range(len(ts) - 1) if ts[j + 1] >= t)

        def row_at(v, j=j):
            u = (v - ts[j]) / (ts[j + 1] - ts[j])
            return [
                above(tuple(a + u * (b - a) for a, b in zip(p, q)), 0.014)
                for p, q in zip(grid[j], grid[j + 1])
            ]

        p = row_at(t - 0.00145)
        q = row_at(t + 0.00145)
        for k, j2 in pairwise(sorted(set(required(p) + required(q)))):
            points = [p[k], q[k], q[j2], p[j2]]
            a, b, c, _ = points
            if (b[0] - a[0]) * (c[1] - a[1]) < (c[0] - a[0]) * (b[1] - a[1]):
                points.reverse()
            g.face(points, GREEN)


def cap(g, points):
    g.part("Lime ridges")
    g.path([above(p, 0.117) for p in points], 0.379, IVORY, 0.239)
    if not g.motion:
        g.path([above(p, 0.269) for p in points], 0.258, LIME, 0.109)


def gable(g):
    """A small recessed jade panel between the white verges above each end hip."""
    w = WIDTH * SPLIT
    bottom = z(SPLIT)
    g.part("Gable panels")
    if not g.motion:
        g.panel(
            [(-w * 0.773, bottom + 0.189), (w * 0.773, bottom + 0.189), (0, HIGH - 0.436)],
            -END - 0.043,
            CYAN,
        )
    for sign in [-1, 1]:
        ridge = [(sign * w * i / 8, -END, z(SPLIT * i / 8)) for i in range(9)]
        base = (0, -END, bottom - 0.103)
        for a, b in pairwise(ridge):
            tri = [base, b, a]
            g.face(tri[::sign], IVORY)
        g.path(ridge, 0.394, IVORY, 0.311)
        g.path([above(p, 0.154) for p in ridge], 0.257, LIME, 0.114)
        if not g.motion:
            for i in range(8):
                u = (i + 0.1) / 8
                g.rod(
                    (sign * w * u, -END - 0.09, z(u * SPLIT) - 0.217),
                    (sign * w * u, -END - 0.21, z(u * SPLIT) - 0.217),
                    0.067,
                    "a79878",
                )
    g.block(0, -END, bottom - 0.082, w * 2 + 0.262, 0.296, 0.198, LIME)


def ridge(g, length):
    g.part("Decorated ridge")
    g.block(0, 0, HIGH - 0.048, length, 0.491, 0.343, IVORY)
    g.block(0, 0, HIGH + 0.281, length + 0.089, 0.553, 0.116, LIME)
    if g.motion:
        return
    for s in [-1, 1]:
        g.block(s * (length / 2 - 0.044), 0, HIGH + 0.259, 0.233, 0.454, 0.264, LIME)
        for j in range(5):
            x = s * (length / 2 - 0.363 - j * 0.652)
            for d in [-1, 1]:
                pts = [
                    (x + s * u, 0.256 * d, HIGH + 0.133 + v)
                    for u, v in [
                        (-0.355, 0.087),
                        (-0.355, -0.046),
                        (0.196, -0.046),
                        (0.196, 0.086),
                        (-0.063, 0.086),
                        (-0.063, 0.017),
                    ]
                ]
                g.path(pts, 0.028, "8b9781")
    if length > 40:
        for s in [-1, 1]:
            g.block(0.715 * s, 0, HIGH + 0.229, 1.408, 0.456, 0.277, IVORY)
            g.block(0.288 * s, 0, HIGH + 0.439, 0.593, 0.529, 0.158, LIME)
            for d in [-1, 1]:
                g.path(
                    [
                        (s * x, d * 0.278, HIGH + v)
                        for x, v in [
                            (0, 0.16),
                            (0.16, 0.16),
                            (0.16, 0.386),
                            (0.446, 0.386),
                            (0.446, 0.124),
                            (0.996, 0.124),
                            (0.996, 0.304),
                            (0.722, 0.304),
                            (0.722, 0.222),
                        ]
                    ],
                    0.039,
                    "7a8279",
                )


def wing(g, rng, s):
    c = s * CENTRE

    # One continuous outer slope, two inner slopes cut by the perpendicular roof.
    def long(y, t):
        return (c + s * WIDTH * t, y, swept(t, half(t) - abs(y)))

    def short(y, t):
        return (c - s * WIDTH * t, y, swept(t, half(t) - abs(y)))

    plane(g, rng, lambda t: (-half(t), half(t)), long, (0, 1))
    plane(g, rng, lambda t: (-half(t), AXIS - RUN * t), short, (0, 1))
    plane(g, rng, lambda t: (AXIS + RUN * t, half(t)), short, (0, 1))
    for d in [-1, 1]:

        def hip(x, t, d=d):
            return (x, d * half(t), swept(t, t * WIDTH - abs(x - c)))

        plane(g, rng, lambda t: (c - WIDTH * t, c + WIDTH * t), hip, (1, 0), SPLIT)
        with g.frame((c, 0, 0), 0 if d < 0 else pi):
            gable(g)
        for side in [-1, 1]:
            ts = [SPLIT + (1 - SPLIT) * i / 10 for i in range(11)]
            path = [hip(c + side * WIDTH * t, t) for t in ts]
            cap(g, path)
            x, y, v = path[-1]
            g.block(x, y, v + 0.061, 0.197, 0.224, 0.374, LIME)
        g.part("Roof valleys", "Glaze")
        valley = [short(AXIS + d * RUN * i / 10, i / 10) for i in range(11)]
        g.path([above(v, 0.029) for v in valley], 0.316, "36615a", 0.13)
        g.path([above(v, 0.087) for v in valley], 0.105, "8ba593", 0.049)
    with g.frame((c, 0, 0), pi / 2):
        ridge(g, END * 2)


def green_roof(g):
    rng = Random(1074)
    for side in [-1, 1]:

        def main(x, t, s=side):
            return (x, AXIS + s * RUN * t, z(t))

        plane(g, rng, lambda t: (-CENTRE + WIDTH * t, CENTRE - WIDTH * t), main, (1, 0))
        wing(g, rng, side)
    with g.frame((0, AXIS, 0)):
        ridge(g, CENTRE * 2)
