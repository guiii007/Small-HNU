"""Illustrative planting and paving. Positions of buildings come from the registry."""

from math import pi
from random import Random
from .garden import terrace, LAWN, CURB, STONE, ASPHALT
from .mesh import tint
from .plants import tree, shrub, hedgerow, GROVES
from .street import walker, bicycle, lamp, bench, cat


def plinth(g, width, depth, y, r=11):
    g.part("Layered plinth")
    with g.frame((0, y, 0)):
        for expand, z, h, color in [
            (-0.72, -2.56, 0.23, "834724"),
            (-0.18, -2.33, 0.21, "c8793d"),
            (-0.25, -2.12, 1.61, "965538"),
            (-0.18, -1.07, 0.12, "e09858"),
            (-0.06, -0.51, 0.17, "dc9549"),
            (0, -0.34, 0.11, "5d7733"),
            (0, -0.23, 0.12, LAWN),
        ]:
            terrace(g, width + expand, depth + expand, r, z, z + h, color)
    g.part("Paving")


def paving(g, x, y, width, depth, z, tone, r=1):
    with g.frame((x, y, 0)):
        terrace(g, width, depth, min(r, width * 0.49, depth * 0.49), z - 0.114, z, tone, 5)


def allee(g, rng):
    # Local view facing the special collections library.
    g.part("Front court")
    paving(g, 0, -0.07, 65.98, 38.8, -0.039, CURB, 4)
    paving(g, 0, -0.07, 65.29, 38.06, -0.033, "c0ab93", 4)
    paving(g, 0, -12.34, 35.8, 11.72, -0.022, "e4cbae")
    paving(g, 0, -27.76, 8.38, 23.61, -0.066, "a67051", 0.6)
    paving(g, 0, -27.76, 7.96, 23.55, -0.06, "c18b61", 0.6)
    # Checker pavers are visible below the shoulders in S01-6 and S23-20.
    for s in (-1, 1):
        for i in range(8):
            for j in range(9):
                tone = tint("c9b293" if (i + j) % 2 else "91867a", rng.uniform(0.95, 1.06))
                g.block(s * (7.75 + i * 1.115), -9.76 - j * 1.035, -0.021, 1.09, 1.01, 0.018, tone)
        for i in range(9):
            g.block(s * 4.09, -20.61 - i * 2.24, -0.061, 0.13, 2.17, 0.04, CURB)
        for i in range(7):
            g.block(
                s * 3.62,
                -12.46 - i * 0.925,
                -0.023,
                7.21,
                0.903,
                0.016,
                tint(STONE, rng.uniform(0.94, 1.05)),
            )
        for i in range(4):
            g.block(s * 5.72, -15.92 - i * 0.81, 0, 0.73, 0.729, 0.014, "b99b82")
        g.part("Reading gardens")
        paving(g, s * 15.81, -27.2, 21.06, 15.25, -0.014, "537539", 3)
        paving(g, s * 15.81, -27.2, 20.67, 14.85, 0, LAWN, 3)
        for x in [6.93, 24.97]:
            hedgerow(g, rng, s * x, -26.04, 9.91, pi / 2)
        hedgerow(g, rng, s * 15.85, -20.79, 14.74)
        for i in range(7):
            shrub(g, rng, s * (8.67 + i * 2.15), -21.24, rng.uniform(0.66, 1.12))
        for i, k in enumerate(["laurel", "maple", "camphor", "ginkgo", "lime", "laurel"]):
            x = (8.99 + 6.29 * (i % 3) + rng.uniform(-1.16, 1.16)) * s
            y = -24.2 - 5.65 * (i // 3)
            h = rng.uniform(5.78, 8.49)
            if abs(x) < 11:
                h *= 0.72
            tree(g, rng, x, y, h, k)
        for x, y in [(5.61, -20.22), (5.57, -32.53), (24.32, -18.34), (31.87, 6.44)]:
            lamp(g, rng, s * x, y)
        bench(g, s * 10.73, -19.77, pi)
        bench(g, s * 17.22, -19.92, pi)
        for j in (-1, 1):
            for i in range(6):
                shrub(g, rng, s * (9.13 + i * 1.14), 12.38 + j * 0.91, rng.uniform(0.57, 0.91))
    for i, tone in enumerate(["1f778e", "e6a934", "d9512b"]):
        bicycle(g, 10.61 + 1.32 * i, -18.72, 0.96, tone)
    for p in [
        (-2.6, -13.4, 0.6, "ffe0ad", "28536d"),
        (-3.37, -14.06, 0.32, "bf653a", "434866"),
        (2.08, -22.6, 2.81, "285688", "2f3845"),
        (1.32, -22.86, 3.35, "e7b729", "f1ded3"),
        (-15.22, -16.97, -1.63, "2d9182", "27425c"),
        (27.42, -16.94, 1.48, "c45031", "f3d69e"),
    ]:
        walker(g, rng, *p)
    cat(g, rng, 8.6, -14.31, -2.45)


def line(g, rng, x, y, count, dx, dy, min_h, max_h, detail=True):
    for i in range(count):
        u = x + dx * i + rng.uniform(-0.67, 0.67)
        v = y + dy * i + rng.uniform(-0.89, 0.89)
        kind = rng.choices(list(GROVES), [23, 27, 12, 8, 6, 9, 8])[0]
        tree(g, rng, u, v, rng.uniform(min_h, max_h), kind, detail)
        if detail:
            shrub(g, rng, u - 0.81, v + 1.17, 1.29)


def court(g):
    rng = Random(1948)
    g.select("Court", "Ground")
    plinth(g, 89, 72, -4.5)
    paving(g, 0, 0, 75, 48, -0.082, CURB, 8)
    paving(g, 0, 0, 74.29, 47.28, -0.078, ASPHALT, 8)
    allee(g, rng)
    for side in (-1, 1):
        line(g, rng, side * 40.21, -27, 9, 0, 5.59, 5.4, 10.88)
        line(g, rng, side * 9.44, -36.2, 5, 5.31 * side, 0, 4.22, 7.67)
        line(g, rng, side * 31, -25.48, 2, 4.22 * side, 0, 8.61, 11.93)
    line(g, rng, -31, 25.44, 12, 5.7, 0, 8.8, 14.64)


def precinct(g, plot):
    """The shared garden replaces both display plinths, not either building."""
    from .garden import beds
    from .street import street

    rng = Random(2026)
    g.select("Precinct", "Ground")
    plinth(g, 95, 145, 23, 14)
    # The two buildings are the only fixed axes. This short stretch of asphalt,
    # the paths and the planting are an illustrative reading of S01-6.
    g.part("Walks")
    paving(g, 0, 16, 54.2, 110, -0.077, CURB, 12)
    paving(g, 0, 16, 53.61, 109.58, -0.073, ASPHALT, 12)
    paving(g, 0, 32.91, 87.54, 5.4, -0.064, ASPHALT, 2.1)
    paving(g, 0, -0.97, 42.5, 63.74, -0.052, CURB, 5.1)
    paving(g, 0, -0.97, 41.7, 63.08, -0.039, STONE, 5)
    paving(g, 0, -39.75, 7.6, 18.93, -0.038, "b87b51", 0.42)
    for i in range(-5, 6):
        g.block(0.58 * i, -35.38, -0.03, 0.29, 4.47, 0.024, "f1e3c4")
    for s in (-1, 1):
        for i in range(-7, 8):
            g.block(23.71 * s, i * 3.88, -0.052, 0.114, 1.91, 0.018, "eadcc7")
        for i in range(16):
            g.block(s * 15.03, 1.62 - i * 1.92, -0.029, 6.12, 0.063, 0.016, "a7977b")
    for i in range(7):
        g.block(0, -28.02 - i * 0.67, -0.014, 20.55, 0.613, 0.009, tint(STONE, rng.uniform(0.92, 1.05)))
    beds(g, rng)
    street(g, rng)
    with g.frame((plot["x"], plot["y"], plot["z"]), plot["yaw"] * pi / 180):
        paving(g, 0, -1.33, 76.5, 48.05, -0.081, ASPHALT, 7)
        allee(g, rng)
        for s in (-1, 1):
            line(g, rng, 9.12 * s, -36.77, 5, 6.17 * s, 0, 5.88, 10.3, False)
            line(g, rng, 31 * s, -25.7, 2, 5.55 * s, 0, 6, 10.3)
    # Clear sightlines along the axis and between the buildings.
    for side in (-1, 1):
        line(g, rng, side * 30, -33, 12, 0, 5.31, 5.27, 9.81, False)
        line(g, rng, side * 39.57, -34, 21, 0, 5.54, 6.54, 12.31, False)
        line(g, rng, side * 10.7, -42.71, 5, side * 6.27, 0, 6.6, 11.1, False)
        for j in range(4):
            tree(
                g,
                rng,
                side * (13.3 + 5.94 * j),
                28.15,
                rng.uniform(4.2, 7.7),
                ["lime", "maple", "ginkgo", "laurel"][j],
            )
        g.part("Links")
        for i in range(6):
            shrub(g, rng, 27.93 * side, -23 + i * 9.77, rng.uniform(1.2, 2.1))
    for x, y, a, c in [
        (-4, 34, -0.88, "e4af43"),
        (-5, 33.73, -1.31, "fbebc7"),
        (11, 32.1, 0.63, "b05228"),
        (15, 36.1, 2.01, "247c88"),
    ]:
        walker(g, rng, x, y, a, c, "34404d")


def site_border(g):
    """Woods beyond the cutaway, only in the two illustrated compositions."""
    g.select("Backdrop", "Ground")
    g.block(0, 23, -3.14, 350, 354, 2.96, "729342")
    g.block(0, -91, -0.18, 7.5, 84, 0.04, "ba845a")
    g.block(-0.51, 133, -0.18, 9.47, 76, 0.04, "b98257")
    rng = Random(1957)
    for i in range(-20, 21):
        for j in range(-22, 23):
            x = 6.7 * i + rng.uniform(-2.71, 2.71)
            y = 6.7 * j + rng.uniform(-2.69, 2.68)
            if abs(x) < 6 or (abs(x) < 45 and abs(y) < 70):
                continue
            # The two projections share a forest to keep tree color/scale coherent.
            wide = abs(0.53 * x + 0.848 * y) < 88 and abs(0.53 * y - 0.848 * x) < 113
            tall = abs(0.94 * x + 0.342 * y) < 68 and abs(0.94 * y - 0.342 * x) < 139
            if not (wide or tall):
                continue
            kind = rng.choices(list(GROVES), [31, 29, 17, 6, 4, 6, 7])[0]
            tree(g, rng, x, y + 23, rng.uniform(7.7, 14.2), kind, detail=False)
