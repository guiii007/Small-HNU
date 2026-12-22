"""005 · 吹香亭. Front faces the bridge (-Y); no surveyed elevation or north.
F005-04: step rhythm, lions, plaque. 02,06: arches. S01-14: hip count.
"""

from math import pi, sin, cos, sqrt
from random import Random
from .mesh import tint

STONE = "c8b599"
CAP = "ecdec2"
BASE = "a49380"
WOOD = "51342c"
DARK = "352a2b"
SLATE = "445365"
TILE = "66778a"
RIDGE = "317c7a"
GLINT = "8ab6a9"
FLOOR = 1.43
R = 2.45
C = 2.19
AP = R * sqrt(3) / 2


def lathe(g, x, y, profile, color, n=14):
    for (z, r), (h, s) in zip(profile, profile[1:]):
        if h > z:
            g.column(x, y, z, r, h - z, color, s, n)


def platform(g):
    rng = Random(455)
    g.select("Pavilion", "01 · Hexagonal foundation")
    for z, h, r, t in [
        (-0.12, 0.18, R + 0.1, BASE),
        (0.06, 0.07, R + 0.13, STONE),
        (0.13, 1.13, R - 0.018, BASE),
        (1.26, 0.1, R + 0.04, STONE),
        (1.36, 0.07, R + 0.07, CAP),
    ]:
        g.column(0, 0, z, r, h, t, sides=6)
    for k in range(6):
        with g.frame((0, 0, 0), k * pi / 3):
            for j in range(5):
                n = 4 + (j % 2)
                for i in range(n):
                    g.block(
                        R * ((i + 0.5) / n - 0.5),
                        -AP + 0.012,
                        0.14 + j * 0.224,
                        R / n - 0.009,
                        0.034,
                        0.214,
                        tint(STONE, rng.uniform(0.87, 1)),
                    )
    g.part("02 · Stone columns")
    for k in range(6):
        with g.frame((0, 0, 0), k * pi / 3):
            x, y = -C * 0.5, -C * sqrt(3) / 2
            g.block(x, y, FLOOR, 0.275, 0.275, 2.85, STONE)
            for z, h, w, c in [
                (0, 0.06, 0.348, BASE),
                (0.06, 0.09, 0.31, CAP),
                (2.72, 0.12, 0.34, CAP),
                (2.84, 0.08, 0.42, BASE),
            ]:
                g.block(x, y, FLOOR + z, w, w, h, c)
    g.part("03 · Perforated stone seats")
    for k in range(1, 6):
        with g.frame((0, 0, 0), k * pi / 3):
            y = -2.005
            for z, h, d, w, color in [
                (0, 0.075, 0.24, 2.04, BASE),
                (0.075, 0.093, 0.155, 2.04, STONE),
                (0.335, 0.083, 0.155, 2.04, STONE),
                (0.42, 0.075, 0.29, 2.09, CAP),
            ]:
                g.block(0, y, FLOOR + z, w, d, h, color)
            for x in [-0.94, 0, 0.94]:
                g.block(x, y, FLOOR, 0.106, 0.25, 0.51, STONE)
                g.block(x, y, FLOOR + 0.51, 0.145, 0.25, 0.035, CAP)
            for j in [-1, 1]:
                for t in [-0.315, -0.14, 0.14, 0.315]:
                    x = 0.47 * j + t
                    g.block(x, y, FLOOR + 0.167, 0.082, 0.143, 0.175, STONE)
                    for s in [-1, 1]:
                        g.block(x, y, FLOOR + 0.237 + s * 0.061, 0.128, 0.143, 0.034, STONE)
    g.part("04 · Stone table and stools")
    lathe(
        g,
        0,
        0.49,
        [
            (FLOOR, 0.26),
            (1.51, 0.29),
            (1.57, 0.17),
            (2.01, 0.16),
            (2.08, 0.27),
            (2.10, 0.55),
            (2.19, 0.55),
        ],
        STONE,
        24,
    )
    g.column(0, 0.49, 2.19, 0.54, 0.023, CAP, sides=24)
    for i in range(4):
        a = pi * i / 2 + 0.32
        x, y = 0.86 * cos(a), 0.49 + 0.86 * sin(a)
        lathe(
            g,
            x,
            y,
            [(FLOOR, 0.14), (1.49, 0.18), (1.58, 0.14), (1.72, 0.174), (1.8, 0.155), (1.86, 0.19)],
            STONE,
        )
        g.column(x, y, 1.86, 0.19, 0.036, CAP)


def beamwork(g):
    g.part("05 · Lintels and brackets")
    for k in range(6):
        with g.frame((0, 0, 0), k * pi / 3):
            y = -C * sqrt(3) / 2
            g.block(0, y, 4.115, C + 0.19, 0.205, 0.245, DARK)
            g.block(0, y, 4.335, C + 0.35, 0.262, 0.095, WOOD)
            g.block(0, y, 4.427, C + 0.13, 0.262, 0.365, DARK)
            g.block(0, y, 3.905, C, 0.075, 0.052, WOOD)
            for j in [-1, 1]:
                g.block(0.905 * j, y, 3.79, 0.056, 0.103, 0.325, DARK)
                g.beam((0.91 * j, y, 3.78), (0.66 * j, y, 4.13), 0.061, WOOD)
                for d in [0, 0.1]:
                    g.block(1.07 * j, y - 0.09, 4.17 + d, 0.25 + d * 1.3, 0.50 + 1.95 * d, 0.085, WOOD)
            if not g.motion:
                for i in range(-8, 9):
                    x = i * 0.107
                    g.block(x, y, 3.95, 0.026, 0.046, 0.17, WOOD)
                    g.block(x + 0.042, y, 4.017, 0.071, 0.048, 0.021, WOOD)
                    g.block(x + 0.067, y, 4.022, 0.022, 0.048, 0.053, WOOD)
                    g.block(x + 0.043, y, 4.066, 0.056, 0.048, 0.022, WOOD)
    g.part("06 · Plaque frame")
    g.block(0, -2.025, 3.97, 0.98, 0.09, 0.375, WOOD)
    g.block(0, -2.075, 3.996, 0.9, 0.023, 0.315, "ad8253")
    # Don't invent a font or the text of the couplets.
    for s in [-1, 1]:
        g.block(0, -2.094, 4.14 if s > 0 else 4, 0.881, 0.012, 0.012, "dcb67a")


def tile_point(t, u, h=0):
    # Six radial fans with common boundaries and upturned ends.
    return (1.79 * t * u, -3.10037 * t, 4.59 + 2.23 * (1 - t) ** 2.16 + 0.86 * abs(u * t) ** 4.35 + h)


def roof(g):
    rng = Random(505)
    for k in range(6):
        with g.frame((0, 0, 0), pi * k / 3):
            g.part("07 · Swept roof shell", "Glaze")
            n = 10 if g.motion else 24
            m = 8 if g.motion else 18
            for i in range(m):
                u, v = 2 * i / m - 1, 2 * (i + 1) / m - 1
                shade = tint(SLATE, rng.uniform(0.88, 1.1))
                for j in range(n):
                    a, b = 0.02 + 0.98 * j / n, 0.02 + 0.98 * (j + 1) / n
                    pts = [(a, u), (b, u), (b, v), (a, v)]
                    g.face([tile_point(t, s) for t, s in pts], shade)
                    g.face([tile_point(t, s, -0.146) for t, s in reversed(pts)], DARK)
                g.face(
                    [
                        tile_point(1, u, -0.146),
                        tile_point(1, v, -0.146),
                        tile_point(1, v),
                        tile_point(1, u),
                    ],
                    TILE,
                )
            g.part("08 · Radiating round tiles", "Glaze")
            if not g.motion:
                for i in range(1, 20):
                    u = i / 10 - 1
                    for j in range(16):
                        t = 0.065 + 0.935 * j / 16
                        t2 = t + 0.935 / 16
                        g.rod(
                            tile_point(t, u, 0.009),
                            tile_point(t2, u, 0.009),
                            0.048 * t,
                            tint(TILE, rng.uniform(0.94, 1.09)),
                            0.048 * t2,
                            6,
                            False,
                        )
                    x, y, z = tile_point(1, u)
                    g.rod((x, y + 0.035, z), (x, y - 0.035, z), 0.056, TILE, sides=10)
                    g.rod((x, y - 0.035, z), (x, y - 0.04, z), 0.028, GLINT, sides=8)
                    g.beam(tile_point(0.62, u, -0.16), tile_point(1, u, -0.16), 0.066, WOOD, 0.058)
                for j in range(1, 16):
                    f = j / 16
                    g.path(
                        [tile_point(f, 2 * i / m - 1, 0.0025) for i in range(m + 1)],
                        0.011,
                        tint(SLATE, 0.7),
                    )
            g.part("09 · Six glazed hips", "Glaze")
            for z, w, c in [(-0.13, 0.18, DARK), (0.035, 0.127, RIDGE), (0.115, 0.052, GLINT)]:
                g.path([tile_point(0.012 + 0.988 * i / n, 1, z) for i in range(n + 1)], w, c)
            x, y, z = tile_point(1, 1, 0.09)
            for t in [0, 0.05, 0.1]:
                g.column(x + t * 0.5, y - 0.866 * t, z + t, 0.062 - t * 0.2, 0.12, RIDGE, 0.041)
            g.column(x + 0.05, y - 0.087, z + 0.22, 0.047, 0.115, "a78f60", 0.005)
    g.part("10 · Finial", "Glaze")
    lathe(
        g,
        0,
        0,
        [
            (6.51, 0.18),
            (6.73, 0.26),
            (6.79, 0.21),
            (6.89, 0.134),
            (7.07, 0.116),
            (7.12, 0.076),
            (7.19, 0.136),
            (7.27, 0.145),
            (7.36, 0.107),
            (7.399, 0.013),
        ],
        RIDGE,
        20,
    )
    for z in (6.82, 6.93, 7.04):
        g.column(0, 0, z, 0.155, 0.026, GLINT, sides=16)


def guardian(g, x, y, z):
    g.block(x, y, z, 0.23, 0.26, 0.075, BASE)
    g.column(x, y, z + 0.075, 0.1, 0.185, STONE, 0.083)
    g.column(x, y - 0.055, z + 0.22, 0.112, 0.116, STONE, 0.091, 9)
    g.block(x, y - 0.144, z + 0.237, 0.116, 0.073, 0.062, CAP)
    for s in (-1, 1):
        g.column(x + s * 0.08, y - 0.01, z + 0.31, 0.037, 0.055, STONE, 0.026)
        g.block(x + s * 0.042, y - 0.15, z + 0.292, 0.019, 0.015, 0.022, DARK)
        g.block(x + s * 0.065, y - 0.092, z + 0.073, 0.056, 0.113, 0.068, CAP)


def bridge(g):
    g.select("Pond", "Twin masonry arches")
    for x in [-1, 1]:
        for cy in [-4.22, -8.24]:
            for j in range(20):
                a, b = pi * j / 20, pi * (j + 1) / 20

                def p(t, u=0):
                    return (x * (0.85 + u), cy + 1.87 * cos(t), 0.05 + 0.72 * sin(t))

                q, r = p(a), p(b)
                side = [q, r, (r[0], r[1], 0.94), (q[0], q[1], 0.94)]
                g.face(side[::-x], BASE)
                if x == 1:
                    g.face([q, r, p(b, -1.7), p(a, -1.7)], "776b5b")
                g.face(
                    [
                        p(a, 0.008),
                        p(b, 0.008),
                        (x * 0.858, r[1] + 0.11 * cos(b), r[2] + 0.15 * sin(b)),
                        (x * 0.858, q[1] + 0.11 * cos(a), q[2] + 0.15 * sin(a)),
                    ][::-x],
                    tint(STONE, 0.87 if j % 2 else 0.95),
                )
    for y in [-2.21, -6.23, -10.25]:
        g.block(0, y, -0.06, 1.7, 0.29, 1.02, BASE)
    g.block(0, -6.2, 0.92, 1.82, 8.32, 0.125, STONE)
    g.part("Steps and paving")
    for i in range(28):
        y = -10.27 + i * 0.297
        z = 0.095 * min(i - 7, 3, 20 - i) if 8 <= i <= 19 else 0
        z = max(0, z)
        if i >= 25:
            z = (i - 24) * 0.11
        g.block(0, y, 1.04, 1.78, 0.295, 0.052 + z, tint(CAP, 0.91 if i % 2 else 0.96))
        g.block(0, y, 1.092 + z, 0.256, 0.29, 0.007, STONE)
    g.part("Stone parapets and paired guardians")
    for s in [-1, 1]:
        x = s * 0.819
        rail = [
            (-10.35, 1.09),
            (-9.2, 1.09),
            (-8.13, 1.09),
            (-7.23, 1.38),
            (-6.23, 1.38),
            (-5.21, 1.38),
            (-4.27, 1.09),
            (-3.14, 1.09),
            (-2.18, 1.43),
        ]
        for i, (y, z) in enumerate(rail):
            g.block(x, y, z - 0.06, 0.155, 0.157, 0.706, STONE)
            g.block(x, y, z + 0.646, 0.177, 0.18, 0.055, CAP)
            g.block(x, y, z + 0.71, 0.138, 0.14, 0.057, STONE)
            if i == 0:
                guardian(g, x, y, z + 0.767)
            if i:
                prev, h = rail[i - 1]
                for off in [0.166, 0.547]:
                    g.beam((x, prev, h + off), (x, y, z + off), 0.11, CAP, 0.118)


def pavilion(g):
    platform(g)
    beamwork(g)
    roof(g)
