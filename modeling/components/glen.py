"""010 · Grounds for a single-building study, west at -X.

The short arc of bank is simplified in the local G65 frame from G66
(© OpenStreetMap contributors, ODbL). The rest of the pond and the pavilion
continue outside the slice. Planting, paths and figures are illustrative.
"""

from itertools import pairwise
from math import atan2, hypot, pi
from random import Random

from .garden import ASPHALT, CURB, LAWN
from .grounds import line, paving, plinth
from .masonry import letters
from .mesh import tint
from .plants import hedgerow, shrub, tree
from .street import bench, bicycle, cat, lamp, walker

# Ordered from south to north. Clipped at the western edge of the study.
BANK = [
    (-47.97, -31.34),
    (-45.15, -29.57),
    (-42.58, -26.8),
    (-41.21, -24.02),
    (-40.12, -21.11),
    (-39.61, -15.84),
    (-39.15, -11.06),
    (-38.98, -8.26),
    (-39.39, -6.21),
    (-39.81, -4.36),
    (-40.55, -2.59),
    (-41.39, -0.9),
    (-42.89, 2.26),
    (-43.8, 4.36),
    (-44.42, 7.23),
    (-46.67, 9.96),
    (-47.97, 11.54),
]


def railing(g, points):
    g.part("Diamond railings")
    for (x, y), (u, v) in pairwise(points):
        length = hypot(u - x, v - y)
        n = max(1, round(length / 1.94))
        gap = length / n
        with g.frame((x, y, 0), atan2(v - y, u - x)):
            for i in range(n):
                a = i * gap
                g.block(a, 0, -0.042, 0.109, 0.125, 1.13, "68382b")
                if not g.motion:
                    g.column(a, 0, 1.046, 0.092, 0.111, "81523b", 0.053, 6)
                if g.motion:
                    continue
                g.path(
                    [
                        (a + gap * f, 0, z)
                        for f, z in [(0, 0.59), (0.49, 0.811), (1, 0.59), (0.49, 0.337), (0, 0.59)]
                    ],
                    0.041,
                    "844c36",
                )
            g.block(length * 0.5, 0, 0.977, length, 0.087, 0.086, "81503d")
            if not g.motion:
                g.block(length * 0.5, 0, 0.182, length, 0.087, 0.072, "562e2a")
    g.block(*points[-1], -0.035, 0.109, 0.127, 1.126, "703d36")


def pond_walk(g, rng):
    g.part("Pond edge")
    # A thin water surface follows the shoreline right up to the cut edge.
    for (x, y), (u, v) in pairwise(BANK):
        g.mesh(
            [(-47.996, y, -0.06), (x, y, -0.06), (u, v, -0.06), (-47.996, v, -0.06)],
            [(0, 1, 2), (0, 2, 3)],
            "328582",
        )
        g.beam((x, y, -0.041), (u, v, -0.041), 0.408, "cbb08b", 0.193)
        g.beam((x + 1.721, y, -0.071), (u + 1.721, v, -0.071), 2.328, "ceb48c", 0.094)
        for _ in range(round((v - y) * 3)):
            r = rng.random()
            w = x + (u - x) * r + 47.687
            if w < 0.39:
                continue
            a = -47.799 + w * rng.random() * 0.8
            colour = rng.choice(["64aa9a", "87c3a5", "327172"])
            if g.motion:
                continue
            t = y + (v - y) * r
            g.block(
                a,
                t,
                -0.065,
                min(0.553, w * 0.3),
                0.053,
                0.017,
                colour,
            )
    railing(g, BANK)
    railing(g, [(-34.035, -14.7), (-34.035, -4.892), (-34.391, 3.164), (-34.36, 13.154)])
    for x, y, h, k in [
        (-36.086, -16.803, 7.134, "ginkgo"),
        (-35.399, -5.644, 9.41, "camphor"),
        (-36.762, 4.467, 8.287, "laurel"),
        (-40.571, 9.057, 10.529, "maple"),
    ]:
        tree(g, rng, x, y, h, k)
    for _ in range(15):
        shrub(g, rng, -34.837, rng.uniform(-13.877, 14.843), rng.uniform(0.52, 0.901))


def sign(g):
    g.part("College marker")
    with g.frame((-6.944, -30.07, 0), 0.344):
        g.block(0, 0, -0.014, 1.029, 0.172, 2.674, "8e362d")
        g.block(0.477, -0.016, -0.011, 0.176, 0.229, 2.479, "ae9e8a")
        g.block(-0.054, -0.089, 0.361, 0.813, 0.05, 2.013, "4b3834")
        g.block(-0.09, -0.104, 2.49, 0.711, 0.026, 0.045, "f2ce7e")
        for i, c in enumerate("马克思主义学院"):
            letters(g, c, -0.083, -0.122, 2.205 - i * 0.236, 0.192, 0.191, "fae9bf")


def forecourt(g, rng):
    g.part("Garden approach")
    paving(g, 0, -23.624, 66.75, 19.126, -0.061, "b29b7d", 1.77)
    paving(g, 0, -24.44, 10.974, 22.064, -0.032, "c7ae8e", 0.241)
    for i in range(10):
        for j in range(17):
            colour = tint("cfb697", rng.uniform(0.946, 1.036))
            if not g.motion:
                g.block(
                    (i - 4.5) * 1.057,
                    -15.421 - 1.011 * j,
                    -0.034,
                    1.033,
                    0.991,
                    0.021,
                    colour,
                )
    for side in (-1, 1):
        x = side * 19.088
        g.part("Garden beds")
        paving(g, x, -23.079, 27.645, 15.935, 0.096, CURB, 1.503)
        paving(g, x, -23.079, 27.115, 15.458, 0.138, LAWN, 1.233)
        g.block(side * 5.377, -23.167, 0.062, 0.249, 13.862, 0.352, "d3c099")
        hedgerow(g, rng, side * 5.972, -22.706, 13.921, pi / 2)
        hedgerow(g, rng, side * 11.002, -15.821, 9.402)
        tree(g, rng, side * 8.626, -17.011, 5.887 if side < 0 else 6.229, "laurel")
        for u, v, h, k in [
            (13.584, -18.054, 4.824, "laurel"),
            (23.937, -19.791, 6.66, "ginkgo"),
            (29.206, -17.434, 8.756, "camphor"),
            (11.993, -27.741, 5.809, "ginkgo"),
            (18.104, -24.864, 8.413, "maple"),
            (26.28, -27.582, 8.953, "camphor"),
            (31.053, -25.317, 4.115, "laurel"),
        ]:
            tree(
                g,
                rng,
                side * (u + rng.uniform(-1.401, 1.38)),
                v + rng.uniform(-1.08, 0.76),
                h * rng.uniform(0.87, 1.145),
                k,
            )
        for _ in range(15):
            shrub(
                g,
                rng,
                side * rng.uniform(7.631, 31.434),
                rng.uniform(-29.772, -16.372),
                rng.uniform(0.541, 1.399),
            )
        lamp(g, rng, side * 6.631, -23.686)
        lamp(g, rng, side * 18.077, -31.184)
        bench(g, side * 14.02, -31.467, pi)
    sign(g)


def glen(g):
    rng = Random(1015)
    g.select("Glen", "Base")
    plinth(g, 96, 78, -4)
    g.part("Yard and walk")
    paving(g, 2.841, 1.877, 72.905, 36.476, -0.097, CURB, 3.72)
    paving(g, 2.962, 2.09, 72.478, 35.525, -0.082, "b79f84", 3.511)
    paving(g, 2.29, 19.163, 74.115, 8.091, -0.064, ASPHALT, 3.22)
    paving(g, 36.929, -5.975, 6.363, 54.413, -0.053, ASPHALT, 2.809)
    paving(g, 0, -35.606, 78.025, 8.007, -0.084, ASPHALT, 2.162)
    paving(g, 0, -39.898, 72.69, 0.851, -0.058, CURB, 0.219)
    g.part("Rear beds")
    for d in (-1, 1):
        paving(g, d * 24.1, 14.741, 15.57, 2.217, 0.031, CURB, 0.736)
        paving(g, d * 24.1, 14.741, 15.241, 1.926, 0.043, "9a9749", 0.624)
        hedgerow(g, rng, d * 24.101, 14.754, 14.81)
        tree(g, rng, d * 16.632, 14.944, 5.661, "laurel")
        lamp(g, rng, d * 25.242, 15.778)
    forecourt(g, rng)
    pond_walk(g, rng)
    line(g, rng, -40.411, 26.873, 15, 5.42, 0.125, 9.367, 15.886)
    line(g, rng, -32.028, 32.255, 12, 5.648, 0, 6.481, 12.013, False)
    line(g, rng, 42.64, -29.643, 11, 0.016, 5.248, 9.41, 13.482)
    line(g, rng, -43.261, 14.264, 3, 0.834, 4.357, 6.192, 10.466)
    line(g, rng, -33.317, -41.126, 12, 6.101, 0, 5.371, 9.064)
    for i, col in enumerate(["cb4a33", "b19633", "286c6c", "7f3431"]):
        bicycle(g, -7.218 - i * 0.954, -14.214, -1.103, col)
    for x, y, a, c in [
        (-0.157, -20.841, 0.191, "d05326"),
        (-1.38, -20.243, -0.4, "f9c549"),
        (2.591, -25.254, -2.432, "286a8a"),
        (3.782, -24.881, -2.976, "fff2db"),
        (-8.484, -32.683, 0.887, "bb3529"),
        (-37.58, -13.341, 2.55, "c48628"),
        (34.874, -5.327, 0.166, "faf289"),
        (35.531, -4.382, -0.482, "2b98a7"),
        (-14.551, 16.57, 0.611, "eb9f2d"),
    ]:
        walker(g, rng, x, y, a, c, "394458")
    cat(g, rng, -3.365, -16.211, 0.691)
