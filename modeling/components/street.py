"""Original campus miniatures. Local facing direction is -Y."""

from math import cos, sin, pi
from .plants import blob
from .paint import GOLD, IVORY, WOOD, JADE, CARVE
from .mesh import tint

IRON = "25454a"
PINE = "bc6b35"
TIRE = "30303a"


def bench(g, x, y, angle=0):
    g.part("Benches", "Wood")
    with g.frame((x, y, 0.016), angle):
        for side in (-1, 1):
            for t in (-0.19, 0.19):
                g.block(0.82 * side, t, 0, 0.119, 0.116, 0.434, IRON)
            g.block(0.82 * side, 0, 0.34, 0.13, 0.61, 0.095, IRON)
            g.beam((0.82 * side, 0.19, 0.1), (0.82 * side, 0.35, 0.94), 0.08, IRON)
        for i in range(4):
            g.block(0, (i - 1.5) * 0.147, 0.439, 2.27, 0.128, 0.072, PINE)
        for i in range(3):
            g.block(0, 0.23 + 0.03 * i, 0.565 + 0.145 * i, 2.27, 0.07, 0.122, PINE)


def lamp(g, rng, x, y):
    g.part("Globe lamps", "Enamel")
    for z, r, h, tone in [
        (0.0, 0.31, 0.16, CARVE),
        (0.16, 0.208, 0.53, IRON),
        (0.69, 0.16, 0.09, GOLD),
        (0.78, 0.087, 2.61, IRON),
        (3.39, 0.147, 0.09, GOLD),
        (3.48, 0.219, 0.156, IRON),
    ]:
        g.column(x, y, z, r, h, tone, sides=8)
    blob(g, rng, (x, y, 3.918), (0.335, 0.335, 0.35), "fff6c8", 0, 9)
    g.column(x, y, 4.208, 0.17, 0.17, IRON, 0.024, 8)


def bicycle(g, x, y, angle, paint):
    g.part("Bikes", "Enamel")
    with g.frame((x, y, 0.032), angle):
        for cx in (-0.576, 0.576):
            loop = [(cx + 0.34 * cos(i * pi / 8), 0, 0.34 + 0.34 * sin(i * pi / 8)) for i in range(17)]
            g.path(loop, 0.049, TIRE)
            for i in range(4):
                g.beam(loop[i], loop[i + 8], 0.012, "c6bfaa")
        rear = (-0.576, 0, 0.34)
        hub = (-0.09, 0, 0.345)
        seat = (-0.252, 0, 0.764)
        head = (0.405, 0, 0.772)
        g.path([rear, hub, head, seat, rear], 0.045, paint)
        g.beam(seat, hub, 0.04, paint)
        g.beam((0.576, 0, 0.34), (0.36, 0, 1.04), 0.044, IRON)
        g.beam((0.36, -0.26, 1.04), (0.36, 0.26, 1.04), 0.042, TIRE)
        g.block(-0.24, 0, 0.755, 0.269, 0.19, 0.068, TIRE)
        g.block(0.57, 0, 0.758, 0.286, 0.34, 0.198, IRON)
        g.block(0.57, 0, 0.907, 0.3, 0.366, 0.063, "795932")
        g.beam(hub, (-0.12, -0.19, 0), 0.029, IRON)


def walker(g, rng, x, y, angle, shirt, trousers, bag="c67332", step=1):
    g.part("Passing students", "Cloth")
    with g.frame((x, y, 0.024), angle):
        skin = rng.choice(["efb383", "efbe93", "ce8f69"])
        for sign in (-1, 1):
            dx = sign * 0.107
            foot = step * 0.236 * sign
            knee = (dx, 0.54 * foot - 0.072, 0.458)
            g.rod((dx, 0, 0.908), knee, 0.104, trousers, 0.075, 7)
            g.rod(knee, (dx, foot, 0.114), 0.079, trousers, 0.069, 6)
            g.block(dx, foot - 0.034, 0.006, 0.165, 0.256, 0.1, "fff8de")
            g.block(dx, foot, 0.1, 0.143, 0.15, 0.046, "fdf2d3")
            elbow = (sign * 0.272, -foot * 0.62, 1.079)
            g.rod((sign * 0.192, 0, 1.372), elbow, 0.084, shirt, 0.072, 6)
            g.rod(elbow, (sign * 0.261, -foot * 0.93 - 0.047, 0.899), 0.065, skin, 0.051, 6)
        g.rod((0, 0, 0.82), (0, -0.03, 1.42), 0.224, shirt, 0.218, 8)
        g.column(0, -0.03, 1.4, 0.095, 0.14, skin, sides=7)
        blob(g, rng, (0, -0.059, 1.603), (0.188, 0.186, 0.226), skin, 0.018, 8)
        blob(g, rng, (0, -0.023, 1.709), (0.211, 0.208, 0.174), "382425", 0.033, 8)
        if rng.random() < 0.43:
            blob(g, rng, (0, 0.136, 1.592), (0.16, 0.12, 0.189), "382425", 0.04, 6)
        if bag:
            g.block(0, 0.203, 1.006, 0.329, 0.154, 0.392, bag)
            g.block(0, 0.28, 1.02, 0.295, 0.056, 0.189, tint(bag, 0.77))
            for sign in (-1, 1):
                g.beam((sign * 0.137, -0.165, 1.115), (sign * 0.15, -0.172, 1.403), 0.044, bag)
                g.beam((sign * 0.15, -0.172, 1.403), (sign * 0.131, 0.173, 1.403), 0.044, bag)


def cat(g, rng, x, y, angle):
    g.part("Courtyard cats", "Cloth")
    with g.frame((x, y, 0.012), angle):
        blob(g, rng, (0, 0, 0.231), (0.153, 0.22, 0.236), "ef8b32", 0.035)
        blob(g, rng, (0, -0.131, 0.442), (0.17, 0.16, 0.158), "ff9e36", 0.035)
        for side in [-1, 1]:
            g.column(side * 0.1, -0.12, 0.515, 0.09, 0.134, "ea7925", 0.009, 4)
            g.column(side * 0.066, -0.149, 0, 0.043, 0.215, IVORY, sides=6)
            g.block(side * 0.073, -0.273, 0.46, 0.03, 0.024, 0.032, WOOD)
        g.path(
            [(0, 0.133, 0.092), (0.21, 0.28, 0.078), (0.279, 0.014, 0.05), (0.21, -0.082, 0.09)],
            0.075,
            "ef8b32",
        )


def street(g, rng):
    for sign in (-1, 1):
        for y in (-28.4, -11.9, 11.9, 28.4):
            lamp(g, rng, 19.72 * sign, y)
        lamp(g, rng, sign * 10.21, -28.04)
        for y in (-19.7, 18.4):
            bench(g, 17.57 * sign, y, sign * pi / 2)
        bench(g, sign * 14.41, -26.55)
    for i, c in enumerate(["207771", "ecae25", "d7422f", "3b6480"]):
        bicycle(g, -13.46 + i * 1.06, -27.78, 1.03 + 0.12 * i, c)
    for i in range(3):
        bicycle(g, 18.27, 14.03 + i * 0.8, -0.49, "dd9d34" if i == 0 else JADE)
    for group in [
        (-3, -31, 0.9, "f4e8bb", "2d4563", "af4734", 1),
        (-2.4, -31.65, 1.18, "296f9e", "1e3945", "fbba34", -0.87),
        (4.2, -29.9, 3.25, "b93328", "ebd395", None, 0.52),
        (5, -30.3, 3.1, "fff2cd", "263a52", "29404e", -0.87),
        (15.2, -12.73, 2.79, "e9ac2d", "384041", "ecf6c9", 1),
        (15.1, -6.1, 1.16, "fff5d6", "427697", "a6472a", 0.87),
        (19, 4.5, 0.29, "298776", "32415b", None, 0.95),
        (19.79, 4.77, 0.31, "feead3", "87392c", "c86037", -0.96),
        (-20, 9, 1.6, "f0c25b", "6d452f", None, 0.37),
        (-17.76, -4.38, 2.85, "e15735", "3c5d6e", "594858", -0.79),
        (11.7, 30, 0.23, "96b9d3", "692f28", None, 0.86),
        (13, 31, 0.32, "a1718f", "3a435e", "b67d3f", 1),
        (-12, -37.6, 1.63, "ee9962", "513449", None, 0.95),
        (-12.7, -38.3, 1.41, "f9eee1", "485256", "4e6481", -0.8),
    ]:
        walker(g, rng, *group)
    cat(g, rng, 8.1, -29.81, 0.2)
    cat(g, rng, 17.62, 17.01, -0.38)
