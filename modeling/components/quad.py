"""A grass forecourt and a narrow badminton court behind the college."""

from math import pi
from random import Random
from .grounds import plinth, paving, line
from .garden import LAWN, CURB, ASPHALT
from .plants import tree, shrub, hedgerow
from .street import walker, bicycle, lamp, bench, cat


def court(g):
    g.part("Shaded badminton court")
    paving(g, 0, 16.6, 19.6, 9.03, -0.047, "478475")
    for x in (-6.7, -5.94, -1.98, 1.98, 5.94, 6.7):
        g.block(x, 16.6, -0.047, 0.056, 6.122, 0.016, "f5deae")
    for y in (-3.05, -2.59, 2.59, 3.05):
        g.block(0, 16.6 + y, -0.047, 13.402, 0.053, 0.013, "fff1cd")
    for s in (-1, 1):
        g.block(4.34 * s, 16.6, -0.047, 4.72, 0.053, 0.012, "fff1cd")
        g.column(0, 16.6 + s * 3.12, -0.05, 0.047, 1.606, "d99331")
    g.block(0, 16.6, 1.47, 0.041, 6.25, 0.075, "f6ebcc")
    if not g.motion:
        for i in range(42):
            g.block(0, 13.51 + i * 0.15, 0.76, 0.013, 0.016, 0.72, "54514c")
        for i in range(5):
            g.block(0, 16.6, 0.76 + i * 0.15, 0.013, 6.24, 0.014, "54514c")


def quad(g):
    rng = Random(773)
    g.select("Quad", "Foundation")
    plinth(g, 96, 68, -3.3)
    g.part("Stone paths")
    paving(g, 0, 0.8, 82.3, 28.76, -0.092, CURB, 5.3)
    paving(g, 0, 0.8, 81.8, 28.32, -0.087, ASPHALT, 5.1)
    paving(g, 0, -1.84, 74.1, 25.9, -0.059, "c5aa89", 3.1)
    paving(g, 0, -17.31, 79.6, 6.85, -0.067, "cdab79", 2.4)
    paving(g, 0, -26.55, 6.54, 21.34, -0.071, "ac7857")
    paving(g, 0, -26.55, 6.18, 21.32, -0.059, "d7b28a")
    for j in range(23):
        g.block(0, -14.22 - j * 0.983, -0.048, 0.034, 1.01, 0.011, "ad825d")
        g.block(0, -14.22 - j * 0.983, -0.049, 6.19, 0.034, 0.017, "ad825d")
    for s in [-1, 1]:
        g.part("Garden beds")
        paving(g, s * 19.57, -26, 28, 12.18, -0.048, "5c822e", 2.4)
        paving(g, s * 19.57, -26, 27.7, 11.88, -0.034, LAWN, 2.4)
        hedgerow(g, rng, s * 7.29, -24.92, 7.31, pi / 2)
        hedgerow(g, rng, s * 15.23, -21.15, 15.87)
        paving(g, s * 19.85, -11.57, 26.6, 3.98, -0.035, "71893c", 1.91)
        for i in range(12):
            shrub(g, rng, s * (7.89 + i * 2.114), -11.59, rng.uniform(0.64, 1.46))
        for x, y, h, k in [
            (10.85, -11.97, 5.11, "laurel"),
            (22.22, -12.24, 7.35, "camphor"),
            (29, -11.65, 5.26, "ginkgo"),
            (32.55, -23, 10.36, "maple"),
            (26, -25, 8.79, "laurel"),
            (16, -27, 5.69, "ginkgo"),
            (10.48, -29, 5.35, "laurel"),
        ]:
            tree(g, rng, x * s, y, h, k)
        for x in [6.6, 22.04]:
            lamp(g, rng, s * x, -19.49)
            bench(g, s * (x + 3.11), -19.41, pi)
        line(g, rng, s * 43.47, -22.8, 8, 0, 6.09, 7.2, 13.1)
        line(g, rng, s * 6.64, -33.75, 6, s * 5.45, 0, 5.05, 9.11)
        line(g, rng, s * 14.01, 16.15, 5, s * 5.6, 0, 7.4, 12.1)
    line(g, rng, -37, 25, 14, 5.67, 0, 9.35, 14.22)
    court(g)
    for i, tone in enumerate(["d69c48", "2e898d", "d26943"]):
        bicycle(g, 9.48 + i * 1.38, -14.57, 0.76, tone)
    for x, y, a, c in [
        (-3.02, -14.89, 2.4, "f0c459"),
        (-2.26, -15.66, 2.95, "963627"),
        (1.36, -19.88, 0.3, "347d7a"),
        (2.11, -20.55, 0.04, "fddea2"),
        (-14.08, -15.6, 1.56, "384965"),
        (21.32, -18.01, -1.65, "b44235"),
        (-4.69, 15.45, -1.28, "eddfcf"),
        (4.2, 17.67, 1.1, "276a7e"),
    ]:
        walker(g, rng, x, y, a, c, "354153")
    cat(g, rng, 4.94, -14.85, 0.75)
