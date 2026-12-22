"""A cutaway of the pond, with the close-up view framed by foliage."""

from math import sin, cos, pi
from random import Random
from .grounds import plinth, paving, line
from .pavilion import bridge
from .mesh import tint
from .plants import tree, shrub
from .street import bench, lamp, walker, cat


def bank(g):
    g.part("Bridge landing")
    g.block(0, -10.92, 0.009, 3.2, 1.07, 1.08, "a1917b")
    for k in [-1, 1]:
        g.block(6.1 * k, -11.125, 0, 9.24, 1.16, 1.095, "c6b49b")
        for i in range(7):
            x = (1.14 + i * 1.47) * k
            g.block(x, -10.7, 1.095, 0.103, 0.1, 0.87, "633b32")
            g.column(x, -10.7, 1.96, 0.083, 0.098, "714339", 0.059)
            if i == 6:
                continue
            for h in [1.21, 1.86]:
                g.block(x + 0.735 * k, -10.7, h, 1.47, 0.054, 0.057, "633b32")
            points = [
                (x + k * (0.735 + u), -10.7, 1.55 + z)
                for u, z in [(-0.49, 0), (0, 0.253), (0.49, 0), (0, -0.253), (-0.49, 0)]
            ]
            g.path(points, 0.043, "71433b")
    for i in range(6):
        g.block(0, -11.55 - 0.28 * i, 0, 2.57, 0.30, 1.07 - 0.17 * i, "d4c2aa")


def lotus(g, rng):
    g.part("Lotus pads", "Foliage")
    for k in range(16):
        a = k * 2 * pi / 16
        xc, yc = 8.41 * cos(a), 8.66 * sin(a)
        if abs(xc) < 2.5 and yc < 0:
            continue
        for i in range(33):
            t = rng.random() * pi * 2
            r = rng.uniform(0.1, 2.82)
            x, y = xc + r * cos(t), yc + r * sin(t)
            w = rng.uniform(0.14, 0.354)
            z = rng.uniform(0.025, 0.214)
            bloom = rng.random() < 0.058
            tone = rng.choice(["378665", "589640", "6aab60", "408762", "98b751", "417d45"])
            if abs(x) < 1.34 and y < 0 or (x / 10.44) ** 2 + (y / 11.45) ** 2 > 1 or y < -10.31:
                continue
            if g.motion and i % 2:
                continue
            if not g.motion:
                g.rod((x, y, 0), (x, y, z), 0.012, "688849", sides=4)
            n = 6 if g.motion else 11
            pts = [(x, y, z)] + [
                (
                    x + w * cos(t + j * 5.98 / n),
                    y + w * sin(t + j * 5.98 / n),
                    z + w * (0.163 + 0.22 * sin(j * 5.98 / n)),
                )
                for j in range(n + 1)
            ]
            g.mesh(
                pts,
                [(0, j, j + 1) for j in range(1, n + 1)],
                [tint(tone, 1 + 0.16 * cos(j * 5.98 / n)) for j in range(n)],
            )
            if bloom and not g.motion:
                g.rod((x, y, z), (x, y, z + 0.26), 0.014, "648240")
                for j in range(9):
                    u = 2 * pi * j / 9
                    g.rod(
                        (x, y, z + 0.22),
                        (x + 0.125 * cos(u), y + 0.125 * sin(u), z + 0.34),
                        0.058,
                        "ffadac" if j % 2 else "fff0cf",
                        0.007,
                        5,
                    )
                g.column(x, y, z + 0.238, 0.061, 0.075, "ffc65a")
    g.part("Glints and rings")
    if g.motion:
        return
    for i in range(300):
        x, y = rng.uniform(-9, 9), rng.uniform(-10, 10)
        if x * x + y * y > 90 or x * x + y * y < 6:
            continue
        g.block(
            x,
            y,
            0.011,
            rng.uniform(0.04, 0.32),
            0.022,
            0.006,
            rng.choice(["52a895", "569e88", "378981", "357b79", "82bab1"]),
        )
    for x, y in [(3.2, -3.1), (-3.6, -5.87), (-4.4, 0.8), (1.3, 4)]:
        for j in range(3):
            r = 0.19 + j * 0.168
            g.path(
                [(x + r * cos(i * 0.22), y + r * sin(i * 0.22), 0.015) for i in range(4, 27)],
                0.015,
                "74af9d",
            )


def pond(g):
    rng = Random(503)
    g.select("Pond", "Pond bed")
    plinth(g, 28, 30, 0, 6)
    g.part("Jade water")
    paving(g, 0, 0, 23, 24, 0.009, "32817a", 8.8)
    g.part("Stone shore")
    for i in range(100):
        a, b = 2 * pi * i / 100, 2 * pi * (i + 1) / 100
        for r, z, w, c in [
            (1, 0.041, 0.39, "928577"),
            (1, 0.28, 0.43, "dbcaac"),
            (1.041, 0.25, 0.53, "b99b7f"),
        ]:
            g.beam(
                (r * 10.9 * cos(a), r * 11.48 * sin(a), z),
                (r * 10.9 * cos(b), r * 11.48 * sin(b), z),
                w,
                c,
                0.23,
            )
    bridge(g)
    bank(g)
    lotus(g, rng)
    g.part("Woodland path")
    paving(g, 0, -13.48, 18.46, 1.89, 0.013, "c19d78", 0.84)
    for i in range(29):
        t = i * 2 * pi / 29
        x, y = 12.36 * cos(t), 13.18 * sin(t)
        h = rng.uniform(4.6, 8.02)
        if y < -10 and abs(x) < 9:
            continue
        kind = rng.choice(["lime", "laurel", "camphor", "camphor", "ginkgo", "maple"])
        tree(g, rng, x, y, h if y > 0 else h * 0.68, kind)
    for i in range(75):
        t = i * 2 * pi / 75
        if sin(t) < -0.8:
            continue
        shrub(g, rng, 11.7 * cos(t), 12.46 * sin(t), rng.uniform(0.42, 0.98))
    for s in [-1, 1]:
        lamp(g, rng, 5.1 * s, -12.96)
        bench(g, 3.88 * s, -12.59, pi)
    walker(g, rng, -1.37, -13.36, 0.57, "d65a34", "332d2a")
    walker(g, rng, -2.16, -13.59, 0.89, "fff2d6", "304d65")
    cat(g, rng, 2.21, -13.22, 0.9)
