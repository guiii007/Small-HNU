"""Bent tile fields. A roof is a set of ruled slopes sharing hip and ridge curves."""

from math import ceil, pi
from random import Random
from mathutils import Vector
from .mesh import mix, tint
from .paint import BLUE, BRICK, GOLD, IVORY, JADE, OXIDE, RIDGE, TILE, WOOD

PITCH = 0.295
UPPER_RUN = 10.65
BREAK = 5.8 / UPPER_RUN
CROWN = 20.85
EAVE = 15.85


def arch(t):
    return 0.26 * (1 - t) + 0.74 * (1 - t) ** 1.9


def crest(g, start, end, w=0.32, curl=True):
    p, q = Vector(start), Vector(end)
    n = 6 if g.motion else 28
    points = [
        p.lerp(q, i / n) + Vector((0, 0, 0.09 + (0.26 * (abs(2 * i / n - 1) ** 14) if curl else 0)))
        for i in range(n + 1)
    ]
    g.path(points, w * 1.7, JADE, w * 0.62)
    g.path([a + Vector((0, 0, 0.17)) for a in points], w, RIDGE, w * 0.98)
    g.path([a + Vector((0, 0, 0.35)) for a in points], w * 1.08, IVORY, w * 0.24)
    if curl:
        for i in (0, -1):
            a = points[i]
            g.block(a.x, a.y, a.z, w * 1.14, w * 1.14, 0.58, RIDGE)
            g.block(a.x, a.y, a.z + 0.56, w * 1.3, w * 1.3, 0.085, JADE)


def scroll(g, end, direction, scale):
    """Stepped thunder pattern on a pale ridge end, observed in W44."""
    if g.motion:
        return
    d = Vector((direction.x, direction.y, 0)).normalized()
    side = Vector((-d.y, d.x, 0))
    up = Vector((0, 0, 1))
    a = Vector(end)
    for x, z, w, h in [(-0.15, 0.04, 0.85, 0.52), (-0.52, -0.10, 0.58, 0.4), (-0.92, -0.24, 0.48, 0.28)]:
        c = a + (d * x + up * z) * scale
        g.beam(c - d * w * scale / 2, c + d * w * scale / 2, 0.205 * scale, RIDGE, h * scale)
    for sign in [-1, 1]:
        g.path(
            [
                a + (d * x + side * (0.11 * sign) + up * z) * scale
                for x, z in [
                    (-0.96, -0.26),
                    (-0.53, -0.26),
                    (-0.53, -0.09),
                    (0.12, -0.09),
                    (0.12, 0.2),
                    (-0.33, 0.2),
                    (-0.33, 0.05),
                    (-0.12, 0.05),
                ]
            ],
            0.045 * scale,
            JADE,
        )


def slope(
    g,
    inner,
    outer,
    high,
    low,
    lift=(1.1, 1.1),
    hips=(True, True),
    split=0.0,
    edge_scale=1.0,
    end_profile=False,
    seed=91,
    rows=8,
):
    """Local eave faces -Y. inner/outer are (left x, right x, y).
    'split' leaves a straight gable edge above the hip. Set end_profile
    on the abutting half hip to continue the upper roof curvature exactly.
    """
    rng = Random(seed)
    a, b, y0 = inner
    c, d, y1 = outer
    s = edge_scale
    depth = y0 - y1

    def bounds(t):
        r = max(0, (t - split) / (1 - split))
        return (a + (c - a) * r, b + (d - b) * r)

    def point(x, t):
        k = max(0, (t - split) / (1 - split))
        l, r = bounds(t)
        dist = min(5.4 * s, max(1.3, (r - l) * 0.46))
        wing = lift[0] * max(0, 1 - (x - l) / dist) ** 3 + lift[1] * max(0, 1 - (r - x) / dist) ** 3
        height = arch(BREAK + t * (1 - BREAK)) / arch(BREAK) if end_profile else arch(t)
        return Vector((x, y0 - depth * t, low + (high - low) * height + wing * k**2.65))

    def grid(u, t):
        l, r = bounds(t)
        return point(l + (r - l) * u, t)

    # The underside follows the same compound curve as the exposed surface.
    cols = max(14, ceil((d - c) / 1.05))
    if g.motion:
        cols, rows = 10, 4
    ts = sorted(set([i / rows for i in range(rows + 1)] + [split]))
    strips = [[grid(i / cols, t) for i in range(cols + 1)] for t in ts]
    for i, (prev, cur) in enumerate(zip(strips, strips[1:])):
        for j in range(cols):
            quad = [prev[j], cur[j], cur[j + 1], prev[j + 1]]
            g.face(quad, tint(TILE, rng.uniform(0.82, 1.06)))
            if not g.motion:
                g.face([v - Vector((0, 0, 0.15 * s)) for v in reversed(quad)], OXIDE)
    down = Vector((0, 0, 1))
    for edge in (0, 1):
        ridge = [row[-1 if edge else 0] for row in strips]
        if not g.motion:
            g.path([p - down * 0.08 * s for p in ridge], 0.24 * s, JADE, 0.23 * s)
        if hips[edge]:
            hip = [v + down * 0.14 * s for v, t in zip(ridge, ts) if t >= split]
            g.path(hip, 0.37 * s, RIDGE, 0.31 * s)
            if not g.motion:
                g.path([v + down * 0.14 * s for v in hip], 0.21 * s, IVORY, 0.11 * s)
            scroll(g, hip[-1] + down * 0.13 * s, hip[-1] - hip[-2], s)
    if g.motion:
        g.path([p - down * 0.15 * s for p in strips[-1]], 0.32 * s, BRICK, 0.35 * s)
        return
    for dz, width, h, col in [
        (-0.39, 0.24, 0.18, WOOD),
        (-0.25, 0.27, 0.15, BRICK),
        (-0.15, 0.28, 0.045, GOLD),
        (-0.075, 0.32, 0.135, JADE),
    ]:
        g.path([p + down * dz * s for p in strips[-1]], width * s, col, h * s)

    # Independent, parallel glazed ribs. Trim each against the two hip lines.
    count = max(1, round((d - c) / PITCH))
    step = (d - c) / count
    for i in range(count):
        x = c + (i + 0.5) * step
        t0 = (
            split + (1 - split) * ((a - x) / (a - c) if x < a else (x - b) / (d - b))
            if x < a or x > b
            else 0
        )
        t0 = min(1, max(t0, 0))
        ribs = [t0] + [t for t in ts if t > t0 + 0.001]
        shade = tint(mix("15625e", "429d86", rng.random()), rng.uniform(0.94, 1.08))
        stations = []
        for t in ribs:
            l, r = bounds(t)
            stations.extend(
                [
                    point(max(l, x - 0.098), t) + down * 0.016,
                    point(x, t) + down * 0.102,
                    point(min(r, x + 0.098), t) + down * 0.016,
                ]
            )
        faces, colors = [], []
        for j in range(len(ribs) - 1):
            k = 3 * j
            faces.extend([(k, k + 3, k + 4, k + 1), (k + 1, k + 4, k + 5, k + 2)])
            tone = tint(shade, rng.uniform(0.93, 1.05))
            colors.extend([tone, tint(tone, 0.9)])
        if faces:
            g.mesh(stations, faces, colors)
        tip = point(x, 1)
        g.rod(
            tip + Vector((0, 0.03, -0.02)),
            tip + Vector((0, -0.19 * s, -0.03)),
            0.115 * s,
            tint(shade, 0.86),
            sides=6,
        )
        if i % 2 == 0:
            g.beam(
                tip + Vector((0, 0.85, -0.22 * s)), tip + Vector((0, -0.05, -0.42 * s)), 0.112 * s, OXIDE
            )
            g.block(x, y1 - 0.075 * s, tip.z - 0.47 * s, 0.094 * s, 0.04, 0.09 * s, IVORY)
    # Thin staggered courses emphasize glazed scale on the larger roof planes.
    for i in range(1, int(depth / 0.48)):
        t = i * 0.48 / depth
        g.path([grid(j / cols, t) + down * 0.023 for j in range(cols + 1)], 0.036, "336e69", 0.025)


def upper(g):
    g.part("03 · Upper roof | broken gables", "Glaze")
    z = EAVE + (CROWN - EAVE) * arch(BREAK)
    for side in [-1, 1]:
        with g.frame((0, 0, 0), side * pi / 2):
            slope(
                g,
                (-17.3, 17.3, 0),
                (-22.15, 22.15, -UPPER_RUN),
                CROWN,
                EAVE,
                (1.74, 1.74),
                split=BREAK,
                rows=14,
            )
        with g.frame((0, 0, 0), 0 if side < 0 else pi):
            slope(
                g,
                (-5.8, 5.8, -17.3),
                (-UPPER_RUN, UPPER_RUN, -22.15),
                z,
                EAVE,
                (1.74, 1.74),
                (False, False),
                end_profile=True,
            )
            g.panel([(-5.82, z - 0.2), (5.82, z - 0.2), (0, CROWN)], -17.24, IVORY)
            for k, (w, h, color) in enumerate(
                [(4.95, 2.93, JADE), (4.8, 2.81, RIDGE), (4.15, 2.43, WOOD), (3.93, 2.29, BRICK)]
            ):
                g.panel([(-w, z + 0.03), (w, z + 0.03), (0, z + h)], -17.25 - 0.012 * k, color)
            for i in range(-9, 10):
                x = i * 0.38
                g.block(x, -17.31, z, 0.085, 0.06, (3.9 - abs(x)) * 0.575, OXIDE)
            for j in range(1, 5):
                w = 4.0 - j * 0.83
                g.block(0, -17.35, z + j * 0.445, 2 * w, 0.058, 0.07, OXIDE)
            for sign in [-1, 1]:
                for offset, color in [(0, RIDGE), (-0.24, IVORY), (-0.4, JADE)]:
                    g.beam(
                        (0, -17.34, CROWN + offset),
                        (5.83 * sign, -17.34, z + offset),
                        0.24,
                        color,
                        0.155,
                    )
    crest(g, (0, -17.42, CROWN), (0, 17.42, CROWN), 0.39)


def skirt(g):
    g.part("04 · Skirt | corner pavilions", "Glaze")
    for sign in [-1, 1]:
        with g.frame((0, 0, 0), sign * pi / 2):
            slope(g, (-19.3, 19.3, -8.85), (-19.3, 19.3, -13.12), 14.12, 11.5, (0, 0), (False, False))
            for y in (-12.85, -6.45, -3.22, 3.22, 6.45, 12.85):
                pts = [(y, -8.85 - 4.27 * i / 8, 11.5 + 2.62 * arch(i / 8) + 0.115) for i in range(9)]
                g.path(pts, 0.13, BLUE, 0.14)
        with g.frame((0, 0, 0), 0 if sign < 0 else pi):
            if sign < 0:
                # The central roundel interrupts the western drip line.
                slope(g, (-10.3, -2.35, -19.3), (-15.55, -1.48, -24.55), 14.12, 11.5, (1.55, 1.15))
                slope(g, (2.35, 10.3, -19.3), (1.48, 15.55, -24.55), 14.12, 11.5, (1.15, 1.55))
            else:
                slope(g, (-10.3, 10.3, -19.3), (-15.55, 15.55, -24.55), 14.12, 11.5, (1.55, 1.55))
            for k in [-1, 1]:
                with g.frame((0, -19.3, 0), k * pi / 2):
                    slope(
                        g,
                        (-0.025, 0.025, -10.275),
                        (-5.25, 5.25, -15.55),
                        14.12,
                        11.5,
                        (1.55, 1.55),
                        (k < 0, k > 0),
                    )
                with g.frame((0, -19.3, 0), pi):
                    a, b = sorted([k * 8.85, k * 10.3])
                    c, d = sorted([k * 8.85, k * 15.55])
                    slope(
                        g,
                        (a, b, 0),
                        (c, d, -5.25),
                        14.12,
                        11.5,
                        (1.55, 0) if k < 0 else (0, 1.55),
                        (False, False),
                    )
                crest(g, (k * 8.8, -19.3, 14.13), (k * 10.3, -19.3, 14.13), 0.21, False)

    g.part("05 · Porch | west eyebrow", "Glaze")
    slope(g, (-6.05, 6.05, -22.9), (-10.52, 10.52, -27.37), 9.02, 6.78, (1.45, 1.45))
    for k in [-1, 1]:
        with g.frame((0, -22.9, 0), k * pi / 2):
            a, b = sorted([-4.47 * k, 0])
            slope(
                g,
                (-0.012, 0.012, -6.05),
                (a, b, -10.52),
                9.02,
                6.78,
                (1.45, 0) if k == 1 else (0, 1.45),
                (False, False),
            )
    crest(g, (-6.16, -22.94, 9.01), (6.16, -22.94, 9.01), 0.21, False)
    slope(
        g,
        (-2.55, 2.55, -21.85),
        (-4.88, 4.88, -24.43),
        15.62,
        14.06,
        (1.02, 1.02),
        edge_scale=0.85,
        rows=6,
    )
    for k in [-1, 1]:
        with g.frame((0, -21.85, 0), k * pi / 2):
            a, b = sorted([-2.58 * k, 0])
            slope(
                g,
                (-0.01, 0.01, -2.55),
                (a, b, -4.88),
                15.62,
                14.06,
                (1.02, 0) if k == 1 else (0, 1.02),
                (False, False),
                edge_scale=0.85,
            )
    crest(g, (-2.58, -21.85, 15.62), (2.58, -21.85, 15.62), 0.21, False)
    g.part("06 · East apron roof", "Glaze")
    with g.frame((0, 0, 0), pi):
        slope(g, (-6.5, 6.5, -22.8), (-10.85, 10.85, -27.15), 8.98, 6.6, (1.16, 1.16))
        for k in [-1, 1]:
            with g.frame((0, -22.8, 0), k * pi / 2):
                a, b = sorted([-4.35 * k, 0])
                slope(
                    g,
                    (-0.01, 0.01, -6.5),
                    (a, b, -10.85),
                    8.98,
                    6.6,
                    (1.16, 0) if k == 1 else (0, 1.16),
                    (False, False),
                )


def roofs(g):
    upper(g)
    skirt(g)
