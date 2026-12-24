"""010 · School of Marxism. +Y toward the two rear recesses, pond to the left.

F010-01 to 22, H74–76 and the dimensions estimated from G65 are discussed in
references/buildings/marxism. The upper rear wing is intentionally simpler.
"""

from math import cos, pi, sin
from random import Random

from .arcade import DOOR, RADIUS, RUBY, SPRING, WINDOWS, fanlight, outline, porch
from .crossroof import AXIS, CENTRE, green_roof
from .masonry import casement, panel_door, ring, wall
from .paint import GLASS, PIPE

FACING = -10.10
BACK = 3.78
CENTRAL = 20.25
OUTER = 32.91
DEPTH = 12.96
TOP = 12.759
BRICK = "b85d43"
RUST = "ab523c"
TRIM = "e6cc9f"
STONE = "c6b295"
LINTEL = "d77b51"
DARK = "71332d"
SOFFIT = "723334"
TEAL = "4e7b79"
SILLS = (1.615, 5.625, 9.698)
W = 1.607
H = 2.437


def frieze(g, width):
    g.part("Blue diamond frieze")
    g.block(0, -0.039, 12.125, width + 0.109, 0.11, 0.599, "ddc99e")
    g.block(0, -0.073, 12.114, width + 0.179, 0.092, 0.069, TEAL)
    g.block(0, -0.021, 12.713, width + 0.157, 0.213, 0.174, SOFFIT)
    if g.motion:
        return
    count = round(width / 0.793)
    for i in range(count):
        x = (i + 0.5 - count / 2) * width / count
        outline(
            g,
            x,
            -0.097,
            12.44,
            [(0, 0.224), (-0.227, 0), (0, -0.224), (0.227, 0), (0, 0.224)],
            0.023,
            TEAL,
        )
        for s in [-1, 1]:
            outline(g, x, -0.101, 12.44, [(s * 0.091, 0), (0, s * 0.076), (-0.095 * s, 0)], 0.03, TEAL)
            outline(
                g,
                x + 0.391,
                -0.098,
                12.44,
                [(0.183 * cos(pi * j / 7), s * (0.267 - 0.173 * sin(pi * j / 7))) for j in range(8)],
                0.024,
                TEAL,
            )


def pipe(g, x, reach=1.243):
    if g.motion:
        return
    g.part("Rainwater pipes")
    g.path(
        [
            (x, -0.454, 0.107),
            (x, -0.123, 0.265),
            (x, -0.123, 12.011),
            (x, -0.232, 12.641),
            (x, -reach, 12.982),
        ],
        0.108,
        PIPE,
    )
    for v in [0.236, 2.34, 4.34, 6.34, 8.34, 10.34, 12.018]:
        g.block(x, -0.113, v, 0.161, 0.271, 0.063, "527369")


def louvres(g, x):
    """Protruding red screens in pairs per elevation. F010-02, 10, 20."""
    g.part("Vermilion louvres")
    g.block(x, -0.372, -0.047, 1.028, 0.764, 12.826, DARK)
    for s in [-1, 1]:
        g.block(x + s * 0.488, -0.391, -0.022, 0.051, 0.873, 12.851, "bf4837")
    step = 12.802 / (12 if g.motion else 125)
    for j in range(12 if g.motion else 125):
        v = 0.025 + j * step
        g.face(
            [
                (x - 0.49, -0.762, v),
                (x + 0.49, -0.762, v),
                (x + 0.49, -0.811, v + 0.061),
                (x - 0.49, -0.811, v + 0.061),
            ],
            "b84336",
        )
        if not g.motion:
            for d in [-1, 1]:
                u = x + d * 0.52
                g.face(
                    [
                        (u, y, z)
                        for y, z in [(-0.73, v), (-0.012, v), (-0.012, v + 0.057), (-0.73, v + 0.057)]
                    ][::d],
                    "a74537",
                )


def vent(g, x, v, width=0.278, back=0):
    """Dark little square breathers in the lintel bands."""
    g.part("Brick vents")
    g.block(x, back - 0.012, v, width, 0.045, width * 0.746, "452b28")
    if not g.motion:
        g.block(x, back - 0.039, v + width * 0.667, width, 0.06, width * 0.122, "753324")


def skirting(g, width, height=1.533, opening=0):
    g.part("Base courses")
    n = 2 if opening else 1
    span = (width - opening) / n
    for k in range(n):
        x = (opening + span) * (k - 0.5) if opening else 0
        g.block(x, -0.03, -0.109, span, 0.096, height + 0.106, STONE)
        g.block(x, -0.041, height - 0.027, span + 0.024, 0.151, 0.1, TRIM)
        if not g.motion:
            for j in range(2):
                g.block(x, -0.081, j * height / 2, span, 0.021, 0.017, "867962")
                for i in range(round(span / 1.068)):
                    u = x - span * 0.5 + (i + (1 if j else 0.45)) * 1.068
                    if u < x + span * 0.5:
                        g.block(u, -0.081, j * height / 2, 0.014, 0.023, height / 2, "867962")


def sash(g, hole, open_light=False, lintel=True, trim=True):
    x, z, w, h = hole
    casement(g, *hole, RUBY, divisions=2, rows=4, light=0.386, opened=open_light, trim="99382f")
    g.part("Window heads and sills")
    if trim:
        g.block(x, -0.054, z - 0.093, w + 0.156, 0.205, 0.092, TRIM)
    if g.motion or not lintel:
        return
    g.block(x, -0.016, z + h, w + 0.058, 0.041, 0.269, LINTEL)
    for i in range(17):
        g.block(x + (i - 8) * w / 17, -0.04, z + h, 0.016, 0.014, 0.268, "993f2c")


def main_face(g):
    rng = Random(104)
    regular = [
        (s * x, z, W, H) for s in (-1, 1) for x in (6.922, 10.008, 13.091, 16.162, 19.249) for z in SILLS
    ]
    ground = [(s * 4.024, SILLS[0], 1.765, H + 0.067) for s in (-1, 1)]
    upper = [(x, SILLS[2], W, H) for x in WINDOWS]
    arches = [(x, 5.278, 2 * RADIUS, SPRING + RADIUS - 5.278) for x in WINDOWS]
    wall(g, 2 * CENTRAL, -0.1, TOP, [*regular, *ground, *upper, DOOR, *arches], BRICK, 104)
    skirting(g, 2 * CENTRAL, opening=DOOR[2] + 0.069)
    frieze(g, 2 * CENTRAL)
    for hole in [*regular, *upper, *ground]:
        x, z, _w, h = hole
        sash(g, hole, rng.random() < 0.134, z != SILLS[2], abs(x) > 5.3)
        if abs(x) > 5.3:
            if z == SILLS[0]:
                vent(g, x, 0.699, 0.287, -0.088)
            if z != SILLS[2]:
                vent(g, x, z + h + 0.672, 0.263)
    for x in WINDOWS:
        fanlight(g, x, BRICK)
    porch(g)
    for s in (-1, 1):
        for x in (8.457, 17.687):
            louvres(g, x * s)
        for x in (5.965, 14.642):
            pipe(g, s * x)
    aircon(g, 4.91, 5.384)
    aircon(g, -3.022, 5.384)


def aircon(g, x, z):
    if g.motion:
        return
    g.part("Condenser casings")
    g.block(x, -0.272, z, 0.829, 0.418, 0.566, "e4cfaa")
    g.block(x, -0.266, z - 0.044, 0.881, 0.531, 0.054, "695d51")
    g.rod((x - 0.139, -0.5, z + 0.283), (x - 0.139, -0.436, z + 0.283), 0.221, "6b615b", sides=12)
    ring(g, x - 0.139, -0.521, z + 0.283, 0.237, 0.217, 0.049, STONE, 16)
    for j in range(5):
        g.block(x - 0.139, -0.515, z + 0.283 + (j - 2) * 0.062, 0.392, 0.02, 0.018, STONE)


def end_face(g, seed):
    """Three full-height recessed bays, separated by brick piers. F010-12, 17."""
    width = OUTER - CENTRAL
    centres = (-3.171, 0, 3.171)
    holes = [(x, z, 1.742, H) for x in centres for z in SILLS]
    wall(g, width, -0.118, TOP, holes, BRICK, seed)
    skirting(g, width, 1.54)
    frieze(g, width)
    for hole in holes:
        x, z, _w, _h = hole
        sash(g, hole, seed == 17 and x < 0 and z == SILLS[1], False, True)
        if z != SILLS[0]:
            g.part("Stone spandrels")
            g.block(x, -0.042, z - 1.567, 1.866, 0.123, 1.449, "e2c697")
            g.block(x, -0.08, z - 1.6, 1.865, 0.158, 0.096, TRIM)
            vent(g, x, z - 0.901, 0.268, -0.101)
        else:
            vent(g, x, 0.681, 0.289, -0.089)
    for a, b in zip(
        [-width / 2, *[x + 0.932 for x in centres]], [*[x - 0.932 for x in centres], width / 2]
    ):
        with g.frame(((a + b) / 2, -0.245, 0)):
            g.part("Brick pilasters")
            g.block(0, 0.14, -0.1, b - a, 0.284, 12.223, RUST)
            if not g.motion:
                u = (b - a) / 2
                for i in range(13, 103):
                    z = i * 0.118
                    g.panel([(-u, z), (u, z), (u, z + 0.009), (-u, z + 0.009)], -0.007, "96462d")
            skirting(g, b - a, 1.497)
    for s in [-1, 1]:
        pipe(g, s * 5.121)


def side_face(g, seed):
    """Seven lights on each long side. The centre remains open for a service door."""
    width = DEPTH * 2
    sill = 1.527
    lights = [(j * 3.182, z, 1.631, H) for j in range(-3, 4) for z in SILLS if j or z != SILLS[0]]
    door = (0, 0.187, 1.677, 2.441)
    transom = (0, 2.706, 1.677, SILLS[0] + H - 2.706)
    wall(g, width, -0.113, TOP, [*lights, door, transom], BRICK, seed)
    frieze(g, width)
    skirting(g, width, sill, opening=1.705)
    for x, z, w, h in lights:
        sash(g, (x, z, w, h), z == SILLS[2] and x == 6.364, False, False)
    casement(g, *transom, RUBY, divisions=2, light=0)
    panel_door(g, *door[1:], RUBY)
    g.part("Door canopy")
    g.block(0, -0.639, 2.571, 2.437, 1.439, 0.113, STONE)
    g.block(0, -0.637, 2.674, 2.455, 1.461, 0.051, "806e57")
    g.block(0, -0.362, -0.107, 2.311, 0.772, 0.273, "9e8169")
    for z in SILLS:
        g.part("Stone strings")
        if z != SILLS[2]:
            g.block(0, -0.074, z + H, 21.03, 0.209, 0.119, TRIM)
        if z != SILLS[0]:
            g.block(0, -0.071, z - 0.12, 21.03, 0.204, 0.12, TRIM)
        else:
            for s in (-1, 1):
                g.block(s * 5.691, -0.068, z - 0.129, 9.647, 0.219, 0.129, TRIM)
    for s in [-1, 1]:
        louvres(g, 4.778 * s)
        pipe(g, s * 11.372)
    pipe(g, -1.598)
    for x in [-2.897, 2.697, 3.685]:
        aircon(g, x, 0.044)


def wings(g):
    width = OUTER - CENTRAL
    for s in (-1, 1):
        x = CENTRE * s
        for d in (-1, 1):
            with g.frame((x, d * DEPTH, 0), 0 if d < 0 else pi):
                end_face(g, 13 + 2 * s + 2 * d)
        with g.frame((s * OUTER, 0, 0), pi * s / 2):
            side_face(g, 16 + s)
        for start, end in [(-DEPTH, FACING), (BACK, DEPTH)]:
            with g.frame((s * CENTRAL, (start + end) / 2, 0), -pi * s / 2):
                short = end == FACING
                offsets = [] if short else [s * (-2.351), s * 0.256]
                holes = [(a, z, 1.28, H) for a in offsets for z in SILLS]
                wall(g, end - start, -0.095, TOP, holes, RUST, 13)
                skirting(g, end - start)
                frieze(g, end - start)
                for hole in holes:
                    sash(g, hole, lintel=False)
        g.part("Wing soffits")
        g.block(x, 0, 12.844, width + 0.309, 26.129, 0.285, SOFFIT)
        g.block(x, 0, 13.017, width - 0.156, 25.787, 0.41, SOFFIT)
        g.block(x, 0, 13.352, width - 1.497, 24.51, 0.284, SOFFIT)
        g.part("Grounding")
        g.block(x, 0, -0.147, width - 0.057, 25.84, 0.348, "93775c")


def rear_recess(g, side):
    # Looking into F010-16: a high third floor behind a two-storey projection.
    start = 8.369
    width = CENTRAL - start
    centre = side * (CENTRAL + start) / 2
    with g.frame((centre, BACK, 0), pi):
        xs = [side * j for j in [-4.196, -1.582, 0.694, 2.547, 4.398]]
        lights = [(x, z, 1.327, H) for x in xs for z in SILLS if x * side > 0.35 or z == SILLS[2]]
        door = (side * 2.547, 0.152, 1.181, 2.598)
        lights = [h for h in lights if not (abs(h[0] - door[0]) < 1 and h[1] == SILLS[0])]
        wall(g, width, -0.109, TOP, [door, *lights], RUST, 116)
        for a, b in [(-width / 2, door[0] - 0.612), (door[0] + 0.612, width / 2)]:
            with g.frame(((a + b) / 2, 0, 0)):
                skirting(g, b - a, 1.169)
        panel_width = door[2]
        with g.frame((door[0], 0, 0)):
            panel_door(g, door[1], panel_width, door[3], RUBY)
            g.block(0, -0.446, 2.745, 1.943, 0.963, 0.136, STONE)
            g.block(0, -0.226, -0.133, 1.703, 0.547, 0.268, "ac8f73")
        for hole in lights:
            sash(g, hole, lintel=False)
        frieze(g, width)
        pipe(g, side * 3.164)
        aircon(g, -side * 4.731, 9.121)
        aircon(g, -side * 3.872, 9.121)

    # Projecting corner with two deep bays and a weathered parapet.
    w = 5.772
    d = 3.152
    x = side * (CENTRAL - w / 2)
    with g.frame((x, BACK + d, 0), pi):
        openings = [(x, z, 1.564, 2.295) for z in SILLS[:2] for x in [-1.27, 1.27]]
        wall(g, w, -0.1, 9.021, openings, BRICK, 113)
        for hole in openings:
            sash(g, hole, lintel=True, trim=False)
        skirting(g, w, 1.159)
    with g.frame((x - side * w / 2, BACK + d / 2, 0), -pi * side / 2):
        wall(g, d, -0.12, 9.021, [], RUST, 118)
        skirting(g, d, 1.167)
    g.part("Recess parapets")
    g.block(x, BACK + d / 2, 8.387, w, d, 0.181, "7e6356")
    g.block(x, BACK + d, 8.397, w, 0.093, 0.083, "a15239")
    g.block(x, BACK + d - 0.111, 8.984, w + 0.106, 0.288, 0.096, "624939")
    g.block(x - side * (w / 2 - 0.117), BACK + d / 2, 8.984, 0.282, d + 0.055, 0.096, "624939")


def ribbon(g, x, z, w, h):
    """Light metal top-storey glazing. The first two floors have timber joinery."""
    g.part("Upper ribbon glazing")
    trim = "d8d9c9"
    g.block(x, 0.134, z, w + 0.052, 0.118, h, GLASS)
    for u in (-0.47, 0, 0.47):
        g.block(x + w * u, 0.057, z, 0.064, 0.084, h, trim)
    for v in (0, 0.695, 0.978):
        g.block(x, 0.053, z + h * v, w + 0.015, 0.089, 0.067, trim)
    if not g.motion:
        g.block(x - w * 0.421, 0.069, z + 0.092, w * 0.397, 0.028, h * 0.568, "6a797f")


def rear_addition(g):
    """A short, low-pitched grey roof is a placeholder for the unseen planes."""
    half = 8.369
    rear = 12.846
    cant = 9.888
    end = 14.573
    floor = 7.931
    top = 13.267
    with g.frame((0, rear, 0), pi):
        holes = [
            ((j - 3.5) * 2.058, z, 1.316, h)
            for j in range(8)
            for z, h in [(1.211, 2.524), (5.654, 2.183)]
        ]
        wall(g, half * 2, -0.117, floor, holes, "ad583f", 115)
        for hole in holes:
            sash(g, hole, hole[0] == holes[3][0] and hole[1] > 4, False, False)
        skirting(g, half * 2, 0.704)
        aircon(g, -2.614, 4.761)
        aircon(g, 2.034, 0.532)
    for s in [-1, 1]:
        with g.frame((half * s, (BACK + rear) / 2, 0), pi * s / 2):
            wall(g, rear - BACK, -0.118, floor, [], RUST, 114)
            skirting(g, rear - BACK, 0.711)
    g.part("Cantilever and ribs")
    g.block(0, (BACK + end) / 2, floor - 0.212, 2 * cant, end - BACK, 0.233, "b7a188")
    for i in range(-5, 6):
        g.block(i * 1.838, end - 1.083, floor - 0.338, 0.155, 2.161, 0.136, "b1997e")
    g.block(0, (BACK + rear) / 2, -0.139, half * 2, rear - BACK, 0.35, "97745a")

    with g.frame((0, end, 0), pi):
        holes = [((i - 4.5) * 1.871, 10.142, 1.854, 2.157) for i in range(10)]
        wall(g, 2 * cant, floor, top, holes, "b57155", 115)
        for hole in holes:
            ribbon(g, *hole)
        g.block(0, -0.023, 12.46, 2 * cant, 0.141, 0.758, "cbb9a3")
        for i in range(7):
            vent(g, (i - 3) * 2.674, 8.888, 0.361)
    for s in (-1, 1):
        with g.frame((s * cant, (BACK + end) / 2, 0), s * pi / 2):
            openings = [(s * (j - 2) * 1.786, 10.112, 1.322, 2.247) for j in range(5)]
            wall(g, end - BACK, floor, top, openings, "ad674e", 113)
            for op in openings:
                ribbon(g, *op)
            aircon(g, s * 2.859, 9.379)
            g.block(0, -0.015, 12.439, end - BACK, 0.165, 0.756, "cbb7a6")
    g.part("Estimated grey rear roof")
    start = 4.214
    length = end + 0.517 - start
    centre = start + length / 2
    peak = 14.121
    run = length / 2
    w = cant + 0.436
    for s in [-1, 1]:
        with g.frame((s * cant, centre, 0), pi * s / 2):
            g.panel([(-run, top - 0.012), (run, top - 0.012), (0, peak)], 0, "b16c53")
        g.beam((0, centre, peak), (0, centre + s * run, top), 2 * w, "536167", 0.167)
        g.block(0, centre + s * run, top - 0.248, w * 2, 0.213, 0.256, "55433d")
        if not g.motion:
            for i in range(84):
                x = (i - 41.5) * w / 42
                g.rod(
                    (x, centre, peak + 0.085),
                    (x, centre + s * run, top + 0.075),
                    0.061,
                    "62797c",
                    sides=5,
                )
    g.block(0, centre, peak - 0.071, w * 2 + 0.13, 0.336, 0.293, "929b8c")


def marxism(g):
    g.select("Marxism", "Core")
    with g.frame((0, FACING, 0)):
        main_face(g)
    wings(g)
    for s in [-1, 1]:
        rear_recess(g, s)
    rear_addition(g)
    g.part("Horizontal soffits")
    g.block(0, AXIS, 12.824, CENTRAL * 2 + 0.537, BACK - FACING + 0.317, 0.227, SOFFIT)
    g.block(0, AXIS, 13.014, CENTRAL * 2 + 0.384, BACK - FACING - 0.038, 0.367, SOFFIT)
    g.block(0, AXIS, -0.118, 2 * CENTRAL + 0.058, BACK - FACING, 0.274, "986951")
    green_roof(g)
