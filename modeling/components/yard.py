"""009 · A curving lane around the eastern stair and a short entrance forecourt."""

from math import pi
from random import Random

from .garden import ASPHALT, CURB, LAWN
from .grounds import line, paving, plinth
from .masonry import lathe, letters
from .plants import hedgerow, shrub, tree
from .street import bench, bicycle, cat, lamp, walker


def yard(g):
    rng = Random(962)
    g.select("Yard", "Foundation")
    plinth(g, 86, 68, -1.86)
    g.part("Curving service lane")
    paving(g, 3, -0.86, 69.64, 46.77, -0.092, CURB, 7.13)
    paving(g, 3, -0.86, 69.19, 46.33, -0.086, ASPHALT, 7.04)
    paving(g, 1, -0.81, 49.78, 35.86, -0.067, "baab94", 2.91)
    paving(g, 27.13, 0, 9.87, 8.33, -0.055, "baa287", 1.13)
    paving(g, 0, -18.431, 7.58, 5.45, -0.034, "c7ad8e", 0.138)

    # Entrance paving and stone traffic spheres from F009-02 to 04.
    g.part("Forecourt paving")
    for i in range(-4, 5):
        for j in range(5):
            g.block(
                0.816 * i,
                -17.733 - 0.745 * j,
                -0.039,
                0.804,
                0.729,
                0.019,
                rng.choice(["c7ae8d", "d4bb99", "d3b795", "cbb18d"]),
            )
    for x in [-3.31, -1.35, 1.35, 3.31]:
        lathe(
            g,
            x,
            -20.736,
            [
                (-0.057, 0.302),
                (0.061, 0.304),
                (0.136, 0.221),
                (0.198, 0.147),
                (0.301, 0.228),
                (0.413, 0.251),
                (0.555, 0.207),
                (0.646, 0.111),
                (0.675, 0.019),
            ],
            "aba499",
            12,
        )
    g.part("College marker")
    with g.frame((3.991, -20.162, 0), -0.251):
        g.block(0, 0, -0.085, 0.875, 0.138, 2.988, "62282a")
        g.block(0, -0.085, 0.307, 0.676, 0.053, 2.23, "30282c")
        g.block(0, -0.102, 2.644, 0.618, 0.071, 0.038, "ecbe79")
        for i, c in enumerate("公共管理学院"):
            letters(g, c, 0, -0.12, 2.257 - i * 0.335, 0.237, 0.255, "f4e6ce")
    g.part("Stone marker")
    g.block(-8.69, -18.386, 0.051, 2.581, 0.884, 0.287, "a89d8a")
    g.block(-8.69, -18.386, 0.338, 1.987, 0.481, 1.402, "d4c1a5")
    g.block(-8.69, -18.669, 0.57, 1.761, 0.096, 0.964, "b6a685")
    for s in [-1, 1]:
        g.part("Raised beds")
        paving(g, 13.64 * s, -18.771, 19.75, 3.793, -0.009, CURB, 0.991)
        paving(g, 13.64 * s, -18.771, 19.38, 3.48, 0.034, "91a649", 0.872)
        for x in [5.01, 6.55, 11.08, 12.02, 16.79, 19.48, 21.04]:
            shrub(g, rng, s * x, -18.7, rng.uniform(0.655, 1.239))
        hedgerow(g, rng, s * 13.842, -19.886, 5.772)
        paving(g, 26.251, 5.67 * s, 5.81, 5.981, -0.027, "b58a67", 0.71)
        paving(g, 26.251, 5.67 * s, 5.39, 5.47, 0.002, LAWN, 0.582)
        paving(g, 24.325, 11.779 * s, 2.752, 7.646, -0.027, "bc9063", 0.627)
        paving(g, 24.325, 11.779 * s, 2.464, 7.34, 0.002, "789445", 0.529)
        tree(g, rng, 27.5, 6.753 * s, 3.615 if s < 0 else 4.784, "laurel")
        shrub(g, rng, 24.414, 10.831 * s, 0.724)
        tree(g, rng, 14.527 * s, -18.982, 6.711 if s < 0 else 5.721, "laurel")
        tree(g, rng, 21.914 * s, -18.962, 5.298, "ginkgo")
        bench(g, 7.284 * s, -24.984, pi)
        for x in [10.704, 22.056]:
            lamp(g, rng, x * s, -24.715)
    g.part("Garden walk")
    paving(g, 0, -30, 5.133, 11.539, -0.065, "d0aa7b", 0.181)
    for x, y, h, kind in [
        (-22.91, -27.31, 9.65, "maple"),
        (-28.56, -23.38, 12.4, "camphor"),
        (-13.58, -28, 8.9, "ginkgo"),
        (-7.98, -29.27, 7.55, "laurel"),
        (5.991, -30, 5.34, "ginkgo"),
        (17.53, -28.17, 6.531, "laurel"),
        (25.93, -28.457, 7.74, "copper"),
        (31.93, -25.281, 8.612, "camphor"),
        (39.62, -17.081, 8.43, "ginkgo"),
        (40.27, -9.74, 5.86, "laurel"),
    ]:
        tree(g, rng, x, y, h, kind)
    line(g, rng, -37.61, -23.917, 10, 0.077, 5.48, 8.1, 14.72)
    line(g, rng, -29.02, 25.438, 13, 5.311, 0, 8.44, 13.584)
    line(g, rng, -29.07, 29.678, 12, 5.14, 0, 6.17, 12.982, False)
    line(g, rng, 39.76, 0.386, 5, -0.44, 5.764, 8.2, 14.08)
    line(g, rng, -27, -32.67, 5, 5.457, 0, 5.47, 9.838)
    for j, col in enumerate(["bd462c", "d69940", "2d7b80"]):
        bicycle(g, -6.331 + j * 1.086, -21.281, 0.92, col)
    for x, y, a, c in [
        (-1.273, -21.93, -0.46, "237775"),
        (-0.134, -22.481, 0.278, "d36837"),
        (7.91, -22.068, -1.13, "ead296"),
        (12.578, -23, 2.973, "307c96"),
        (29.74, -12.117, 0.432, "e9a23e"),
        (30.362, -11.068, 1.117, "b34034"),
        (-16.548, 19.227, -2.24, "387776"),
    ]:
        walker(g, rng, x, y, a, c, "31455d")
    cat(g, rng, 2.304, -19.577, -0.963)
