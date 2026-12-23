"""009 · No. 9 Dormitory. F009-01…16, G70–73. Model units are approximate metres."""

from math import atan2, cos, hypot, pi, sin
from random import Random

from .garden import terrace
from .hipped import edges, roof
from .masonry import casement, lathe, letters, panel_door, ring, wall
from .mesh import angles, tint
from .paint import GLASS
from .plants import blob

BRICK = "898680"
COOL = "797975"
PALE = "efe5ce"
CILL = "ceae8a"
WOOD = "7e302d"
FIRE = "9f4134"
SHADE = "512b2e"
IRON = "48535d"
JAMB = "726658"
BASE = "a27d61"
EAVE = 8.61
W = 22.75
D = 16.2
STEP = 4.20
SIDE = 25
STAIR = 29.65
LANDING = 7.45
NECK = 2.4
FLOOR = 0.52
SILLS = (1.35, 5.54)
WIN = 2.17
HEAD = 4.004
HEIGHTS = (HEAD - SILLS[0], 2.39)
RIM = [
    (-W, -D),
    (W, -D),
    (W, -LANDING),
    (SIDE, -LANDING),
    (SIDE, -NECK),
    (STAIR, -NECK),
    (STAIR, NECK),
    (SIDE, NECK),
    (SIDE, LANDING),
    (W, LANDING),
    (W, D),
    (-W, D),
]
# The two open courts are attested by G70. Their inner elevations remain provisional.
COURTS = [[(x - 7, -4.1), (x - 7, 4.1), (x + 7, 4.1), (x + 7, -4.1)] for x in (-10, 10)]


def pipe(g, x):
    g.part("Rainwater heads")
    if g.motion:
        return
    g.column(x, -0.145, 0.16, 0.074, EAVE - 0.664, IRON)
    g.rod((x, -0.145, EAVE - 0.53), (x, -0.57, EAVE - 0.19), 0.079, IRON)
    g.rod((x, -0.145, 0.21), (x, -0.35, 0.108), 0.084, IRON)
    for z in [0.26, 2.96, 5.4, 7.81]:
        g.block(x, -0.094, z, 0.18, 0.249, 0.094, "707b82")


def foundation(g):
    rng = Random(991)
    for contour in (RIM, *COURTS):
        for (x, y), (u, v) in edges(contour):
            w = hypot(u - x, v - y)
            with g.frame(((u + x) / 2, (y + v) / 2, 0), atan2(v - y, u - x)):
                g.part("Rubble footing")
                g.block(0, 0.108, -0.108, w + 0.11, 0.368, 0.544, JAMB)
                g.block(0, 0.092, 0.416, w + 0.227, 0.415, 0.114, CILL)
                g.block(0, 0.114, 7.93, w + 0.116, 0.348, 0.352, PALE)
                if g.motion:
                    continue
                for i in range(round(w / 0.588)):
                    count = round(w / 0.588)
                    a = w * (i / count - 0.5) + 0.012
                    b = a + w / count - 0.023
                    g.panel(
                        [
                            (a, 0.081),
                            (a + 0.113, -0.033),
                            (b - 0.082, 0.013),
                            (b, 0.14),
                            (b - 0.074, 0.336),
                            (b - 0.231, 0.403),
                            (a + 0.057, 0.342),
                        ],
                        -0.086,
                        tint(BASE, rng.uniform(0.86, 1.19)),
                    )
    # Slabs stop at the inner walls. No invented rooms or opaque lids over the wells.
    g.part("Slabs")
    for y in [-1, 1]:
        g.block(0, y * 10.15, -0.074, 45.43, 12.08, 0.517, COOL)
        g.block(0, y * 10.15, 8.088, 45.31, 12, 0.201, COOL)
    for x, w, d in [(-19.875, 5.66, 8.23), (0, 5.91, 8.23), (20.995, 7.91, 14.81), (27.3, 4.51, 4.73)]:
        g.block(x, 0, -0.072, w, d, 0.526, COOL)
        g.block(x, 0, 8.087, w, d, 0.198, COOL)


def sash(g, x, i, w=WIN, n=3, opened=False):
    z, h = SILLS[i], HEIGHTS[i]
    casement(g, x, z, w, h, WOOD, n, 4, 0.26, opened, trim=FIRE)
    g.part("Soldier courses")
    if not i or n == 1:
        g.block(x, -0.021, z - 0.139, w + 0.23, 0.283, 0.139, CILL)
        if not g.motion:
            for k in range(round(w / 0.138)):
                g.block(x - w / 2 + 0.135 * k, -0.171, z - 0.137, 0.011, 0.018, 0.125, JAMB)
    if not i and n == 1:
        g.block(x, -0.05, z + h, w + 0.165, 0.253, 0.259, PALE)


def fan_box(g, x):
    g.part("Lane condensers")
    g.block(x, -0.367, 0.079, 0.945, 0.391, 0.648, "d2cbb6")
    if g.motion:
        return
    g.block(x, -0.381, 0.015, 0.718, 0.27, 0.109, COOL)
    g.rod((x - 0.121, -0.55, 0.398), (x - 0.121, -0.578, 0.398), 0.256, "65706c", sides=16)
    for i in range(-2, 3):
        g.block(x - 0.121, -0.59, 0.398 + i * 0.082, 0.46 - abs(i) * 0.046, 0.024, 0.021, "e0d3b4")
    g.rod((x - 0.121, -0.58, 0.398), (x - 0.121, -0.606, 0.398), 0.061, "c0b6a3")
    g.block(x + 0.303, -0.569, 0.553, 0.19, 0.021, 0.055, "427676")


def long_wall(g, rear):
    xs = [STEP * j for j in range(-5, 6)]
    windows = [(x, i) for x in xs for i in range(2) if x or i]
    opening = 1.83 if rear else 5.55
    h = 2.686 if rear else 3.35
    wall(
        g,
        2 * W,
        FLOOR,
        8.206,
        [(x, SILLS[i], WIN, HEIGHTS[i]) for x, i in windows] + [(0, FLOOR, opening, h)],
        BRICK,
        900 + int(rear),
    )
    for x, i in windows:
        sash(g, x, i, opened=rear and x == -STEP * 5 and not i)
    g.part("Horizontal ribbons")
    for z, h in [(HEAD, 0.263), (5.345, 0.195)]:
        g.block(0, -0.022, z, W * 2 + 0.171, 0.188, h, PALE)
    for x in [-22.36, -14.66, -6.31, 6.31, 14.66, 22.36]:
        pipe(g, x)
    if rear:
        service_door(g)
        for s in [-1, 1]:
            for j in [3.11, 5.55, 6.78, 8.53, 9.65, 11.71, 13.63, 15.74, 16.88, 18.15, 20.35, 21.47]:
                fan_box(g, s * j)
    else:
        g.part("Louvred screens")
        for s in [-1, 1]:
            for x, w in [(8.22, 6.92), (16.86, 9.78)]:
                g.block(x * s, -0.46, 0.007, w, 0.643, 1.092, IRON)
                if g.motion:
                    continue
                for j in range(11):
                    g.block(x * s, -0.795, 0.047 + 0.094 * j, w, 0.057, 0.035, "657277")
                for j in range(1, 6):
                    g.block((x + w * (j / 6 - 0.5)) * s, -0.81, 0.013, 0.041, 0.084, 1.077, "364651")
        porch(g)


def service_door(g):
    panel_door(g, FLOOR, 1.83, 2.686, WOOD)
    g.part("Service steps and canopies")
    for i in range(3):
        g.block(0, -0.89 + i * 0.319, -0.086, 2.635, 0.36, 0.255 + 0.175 * i, "b49b7f")
    g.beam((0, -1.691, -0.033), (0, -0.29, 0.547), 0.528, "95806a", 0.082)
    for z, h, col in [(3.52, 0.177, PALE), (3.697, 0.077, JAMB), (3.774, 0.143, PALE)]:
        with g.frame((0, -0.35, 0)):
            terrace(g, 2.861, 1.21, 0.408, z, z + h, col, 6)


def guardian(g, side):
    """F009-03. Seated lions on square stepped plinths. Carving is interpreted."""
    stone = "e2d6bf"
    white = "f1eadb"
    shadow = "95877e"
    rng = Random(91 + side)
    g.part("Carved guardians")
    for z, w, h, col in [
        (-0.078, 0.808, 0.456, "bda88c"),
        (0.378, 0.731, 0.107, stone),
        (0.485, 0.607, 0.161, "d5c2a8"),
        (0.646, 0.734, 0.107, white),
    ]:
        g.block(0, 0, z, w, w, h, col)
    if g.motion:
        lathe(g, 0, 0, [(0.734, 0.31), (1.18, 0.23), (1.532, 0.269), (1.982, 0.195)], stone)
        return
    for s in [-1, 1]:
        for i in range(5):
            t = (i - 2) * 0.117
            g.rod((t, -0.302, 0.566), (t, -0.339, 0.566), 0.047, "ebdbc3")
            g.rod((s * 0.305, t, 0.566), (s * 0.333, t, 0.566), 0.045, "ebdbc3")

    def lump(pos, size, color=stone, n=7):
        blob(g, rng, pos, size, color, 0.047, n)

    lump((0, 0.037, 1.142), (0.323, 0.241, 0.435))
    for s in [-1, 1]:
        lump((0.203 * s, 0.12, 0.988), (0.172, 0.209, 0.211))
        g.rod((s * 0.15, -0.183, 0.861), (s * 0.213, -0.064, 1.341), 0.077, stone, 0.124)
        lump((s * 0.165, -0.225, 0.861), (0.12, 0.136, 0.091), white)
        for i in [-1, 0, 1]:
            lump((s * 0.165 + i * 0.061, -0.324, 0.838), (0.037, 0.046, 0.043), stone, 5)
    lump((0.155 * side, -0.264, 0.927), (0.114, 0.108, 0.115), stone)
    lump((0, -0.202, 1.359), (0.261, 0.124, 0.149), white)
    g.rod((0, -0.304, 1.295), (0, -0.347, 1.295), 0.069, shadow)
    g.rod((0, -0.335, 1.295), (0, -0.37, 1.295), 0.052, white)
    lump((0, -0.058, 1.68), (0.292, 0.254, 0.286), stone, 10)
    for i, t in enumerate(angles(13)):
        x = 0.292 * cos(t)
        z = 1.687 + 0.274 * sin(t)
        lump((x, -0.049, z), (0.094, 0.151, 0.099), stone if i % 3 else white)
        g.rod((x, -0.177, z), (x, -0.211, z), 0.038, "ccbda8")
        g.rod((x, -0.202, z), (x, -0.222, z), 0.022, white)
    lump((0, -0.249, 1.535), (0.21, 0.122, 0.067), white)
    lump((0, -0.292, 1.598), (0.16, 0.108, 0.069), shadow)
    for s in [-1, 1]:
        lump((s * 0.225, -0.089, 1.862), (0.089, 0.077, 0.103))
        lump((s * 0.119, -0.247, 1.746), (0.087, 0.058, 0.076), white)
        lump((s * 0.115, -0.298, 1.746), (0.036, 0.039, 0.041), "67584e")
        g.rod((s * 0.048, -0.326, 1.794), (s * 0.22, -0.218, 1.856), 0.04, white, 0.061)
        lump((s * 0.091, -0.314, 1.66), (0.108, 0.106, 0.076), white)
        g.rod((s * 0.112, -0.382, 1.544), (s * 0.112, -0.38, 1.638), 0.01, white, 0.031)
    lump((0, -0.392, 1.703), (0.082, 0.062, 0.05), "a99784")


def porch(g):
    g.part("Entrance recess")
    g.block(0, 0.829, FLOOR, 5.638, 0.277, 3.372, COOL)
    g.block(0, 0.738, 3.86, 5.64, 1.49, 0.182, BRICK)
    with g.frame((0, 0.672, 0)):
        panel_door(g, FLOOR, 1.814, 2.492, WOOD)
        with g.frame((0, -0.142, 0)):
            casement(g, 0, 3.011, 1.82, 0.664, SHADE, 3, 2, 0)
    g.part("Entrance recess")
    for s in [-1, 1]:
        g.block(2.794 * s, 0.361, FLOOR, 0.222, 0.741, 3.34, BRICK)
        g.block(2.92 * s, -0.919, FLOOR, 0.298, 1.882, 3.25, COOL)
        g.block(s * 2.7, -0.854, 1.811, 0.091, 0.783, 0.734, "423b34")
        g.block(1.79 * s, 0.584, FLOOR, 1.746, 0.205, 3.314, BRICK)
        for z in [3.172, 3.419]:
            g.block(1.79 * s, 0.46, z, 1.746, 0.197, 0.076, PALE)
            g.block(2.844 * s, -0.724, z, 0.36, 2.372, 0.076, PALE)
            g.block(2.837 * s, -0.032, z, 0.532, 0.386, 0.076, PALE)
    g.part("Entry steps")
    g.block(0, -0.682, -0.081, 6.19, 2.944, 0.607, "b39c83")
    for i in range(3):
        g.block(0, -2.141 - i * 0.324, -0.078, 5.362, 0.349, 0.597 - 0.194 * i, "cdb89a")
    g.part("Rounded lintel")
    for z, h, col in [(3.794, 0.282, PALE), (4.076, 0.072, JAMB), (4.148, 0.293, PALE)]:
        with g.frame((0, -0.817, 0)):
            terrace(g, 6.306, 2.988, 0.568, z, z + h, col)
    for s in [-1, 1]:
        g.part("Banded entrance columns")
        x = 2.493 * s
        y = -1.778
        g.column(x, y, FLOOR, 0.399, 3.287, COOL, sides=24)
        g.column(x, y, 0.498, 0.439, 0.11, CILL, sides=24)
        for z in [3.173, 3.417]:
            g.column(x, y, z, 0.441, 0.076, PALE, sides=24)
        if not g.motion:
            rng = Random(132 + s)
            for j in range(30):
                for k in range(10):
                    a = (k + 0.5 * (j % 2)) * pi / 5
                    b = a + pi / 5 - 0.021
                    z = 0.606 + 0.105 * j
                    g.face(
                        [
                            (x + 0.422 * cos(t), y + 0.422 * sin(t), v)
                            for t, v in [(a, z), (b, z), (b, z + 0.098), (a, z + 0.098)]
                        ],
                        tint(COOL, rng.uniform(0.81, 1.11)),
                    )
        g.part("Festival lanterns")
        lx = s * 1.196
        g.column(lx, -1.501, 3.481, 0.064, 0.326, "96532e")
        lathe(
            g,
            lx,
            -1.501,
            [(3.18, 0.103), (3.263, 0.234), (3.41, 0.286), (3.56, 0.254), (3.665, 0.109)],
            "c62b22",
        )
        for z in [3.164, 3.641]:
            g.column(lx, -1.501, z, 0.125, 0.061, "efaa3c")
        for t in angles(9):
            g.rod(
                (lx + 0.092 * cos(t), -1.501 + 0.092 * sin(t), 3.01),
                (lx + 0.058 * cos(t), -1.501 + 0.058 * sin(t), 3.174),
                0.022,
                "bc3222",
            )
        with g.frame((2.73 * s, -2.566, 0)):
            guardian(g, s)
    g.part("Inscription · No 9")
    for j, c in enumerate("第九寄宿舍"):
        x = (j - 2) * 1.427
        g.block(x, -0.045, 4.545, 0.654, 0.111, 0.682, "645344")
        g.block(x, -0.094, 4.572, 0.598, 0.036, 0.613, "9a8069")
        letters(g, c, x, -0.121, 4.876, 0.495, 0.521, "fff5e1")
    g.block(3.964, -0.089, 0.658, 1.05, 0.157, 0.539, "b4aca0")


def oculus(g, x, z, white):
    """The ribbon ends wrap the corner lights. Bare brick arches frame the stair lights."""
    g.part("White roundels" if white else "Brick voussoirs")
    r = 1.086 if white else 1.116
    samples = 16 if g.motion else 40
    with g.frame((x, 0, z)):

        def pt(t, rad, y):
            return (rad * cos(t), y, rad * sin(t))

        rng = Random(921)
        for i, a in enumerate(angles(samples)):
            b = a + 2 * pi / samples

            def rim(t):
                return pt(t, 1.14 / max(abs(cos(t)), abs(sin(t))), 0)

            g.face([pt(a, r, 0), rim(a), rim(b), pt(b, r, 0)], BRICK)
            if not white:
                g.face(
                    [pt(a, 0.894, -0.007), pt(a, r, -0.007), pt(b, r, -0.007), pt(b, 0.894, -0.007)],
                    tint(BRICK, rng.uniform(0.72, 1.04)),
                )
        if white:
            ring(g, 0, -0.111, 0, r, 0.838, 0.343, PALE)
        else:
            ring(g, 0, 0.001, 0, 0.922, 0.884, 0.226, JAMB)
        ring(g, 0, 0.152, 0, 0.915, 0.789, 0.072, WOOD)
        g.rod((0, 0.252, 0), (0, 0.216, 0), 0.867, GLASS, sides=samples)
        g.block(0, 0.119, -0.824, 0.116, 0.109, 1.646, WOOD)
        if white:
            g.block(0, 0.127, 0, 1.639, 0.097, 0.085, WOOD)
            if not g.motion:
                for s in [-1, 1]:
                    g.block(0.077 * s, 0.083, -0.828, 0.024, 0.04, 1.652, FIRE)
                    g.block(0, 0.087, s * 0.078, 1.628, 0.043, 0.025, FIRE)
        else:
            ring(g, 0, 0.104, 0, 0.484, 0.433, 0.074, WOOD)
            for s in [-1, 1]:
                g.block(s * 0.632, 0.131, -0.024, 0.384, 0.074, 0.055, WOOD)
                g.block(0.085 * s, 0.064, -0.821, 0.028, 0.044, 1.642, FIRE)


def round_end(g, s):
    w = D - LANDING
    with g.frame((W, s * (D + LANDING) / 2, 0), pi / 2):
        u = s * (w / 2 - 2.232)
        zs = (3.166, 6.431)
        wall(g, w, FLOOR, 8.206, [(u, z - 1.14, 2.28, 2.28) for z in zs], BRICK, 920 + s)
        for z in zs:
            oculus(g, u, z, True)
        g.part("Horizontal ribbons")
        for z, h in [(HEAD, 0.263), (5.345, 0.195)]:
            g.block(s * (w / 2 - 1.095), -0.026, z, 2.365, 0.179, h, PALE)
        pipe(g, -s * (w / 2 - 2.697))
        if s < 0:
            fan_box(g, s * (w / 2 - 2.449))


def quarter(g, s):
    # Quadrant between the upper landing doorway and the long wing.
    g.part("Quadrant balconies")
    radius = SIDE - W + 0.061

    def xy(j, r):
        t = pi * 0.5 * j / 18
        return (W + r * cos(t), s * (LANDING + r * sin(t)))

    def arc(j, r, h):
        return (*xy(j, r), h)

    def strip(a, b, h, t, tone):
        for j in range(18):
            ring = [xy(j, a), xy(j, b), xy(j + 1, b), xy(j + 1, a)]
            if a == 0:
                ring.pop()
            ring = ring[::s]
            g.face([(*p, t) for p in ring], tone)
            g.face([(*p, h) for p in reversed(ring)], tone)
            for p, q in edges(ring):
                if p == q:
                    continue
                g.face([(*p, h), (*q, h), (*q, t), (*p, t)], tone)

    strip(0, radius, 4.191, 4.401, "c9b896")
    strip(radius - 0.153, radius, 4.4, 4.967, "d9c29d")
    for i in (0, 4.5, 9, 13.5, 18):
        with g.frame((*xy(i, radius - 0.075), 0), s * i * pi / 36):
            g.block(0, 0, 4.95, 0.144, 0.142, 0.316, "cfbb99")
    for j in range(18):
        g.beam(arc(j, radius - 0.077, 5.258), arc(j + 1, radius - 0.077, 5.258), 0.157, "56463d", 0.081)


def stair_end(g):
    for s in [-1, 1]:
        round_end(g, s)
        yaw = pi if s == 1 else 0
        with g.frame(((W + SIDE) / 2, s * LANDING, 0), yaw):
            wall(
                g,
                SIDE - W,
                FLOOR,
                8.206,
                [(0, 1.35, 1.141, 2.613), (0, 4.399, 1.113, 3.241)],
                BRICK,
                917 + s,
            )
            casement(g, 0, 1.35, 1.141, 2.613, WOOD, 2, 4)
            g.block(0, -0.054, 1.23, 1.223, 0.264, 0.122, CILL)
            panel_door(g, 4.399, 1.113, 3.241, WOOD)
        quarter(g, s)
        with g.frame((SIDE, s * (LANDING + NECK) / 2, 0), pi / 2):
            cols = [(1.165 * i - 0.335) * s for i in [-1, 0, 1]]
            wall(
                g,
                LANDING - NECK,
                FLOOR,
                8.206,
                [(x, SILLS[i], 0.791, HEIGHTS[i]) for i in [0, 1] for x in cols],
                BRICK,
                937 + s,
            )
            for x in cols:
                for i in [0, 1]:
                    sash(g, x, i, 0.791, 1)
            for j in [-1, 1]:
                g.part("Projecting staircase piers")
                g.block(-0.335 * s + j * 0.577, -0.047, FLOOR, 0.205, 0.134, 7.421, BRICK)
            pipe(g, 1.836 * s)
        with g.frame(((SIDE + STAIR) / 2, s * NECK, 0), yaw):
            wall(g, STAIR - SIDE, FLOOR, 8.206, [(0, 4.394, 2.28, 2.28)], BRICK, 954 + s)
            oculus(g, 0, 5.534, False)
            pipe(g, -1.431 * s)
    with g.frame((STAIR, 0, 0), pi / 2):
        wall(g, 2 * NECK, FLOOR, 8.206, [(0, 4.417, 2.28, 2.28), (0, FLOOR, 1.83, 2.686)], BRICK, 956)
        oculus(g, 0, 5.557, False)
        service_door(g)


def courts(g):
    # No photos through the inner court. Use plain, sparsely detailed reveals.
    for n, c in enumerate(COURTS):
        for j, ((x, y), (u, v)) in enumerate(edges(c)):
            w = hypot(u - x, v - y)
            count = 4 if w > 10 else 2
            slots = [
                (w * ((k + 0.5) / count - 0.5), z, 1.52, 2.189) for k in range(count) for z in SILLS
            ]
            with g.frame(((x + u) / 2, (y + v) / 2, 0), atan2(v - y, u - x)):
                wall(g, w, FLOOR, 8.206, slots, COOL, 90 + n * 4 + j, grain=False)
                g.part("Provisional court lights")
                for a, b, d, h in slots:
                    g.block(a, 0.139, b, d, 0.124, h, SHADE)
                    g.block(a, 0.066, b + 0.074, d - 0.165, 0.039, h - 0.148, GLASS)
                    g.block(a, 0.04, b, 0.077, 0.039, h, WOOD)
                    g.block(a, 0.047, b + h * 0.764, d, 0.069, 0.092, WOOD)
        g.part("Court flagstones")
        g.block(-10 + n * 20, 0, -0.063, 14.05, 8.24, 0.123, "bda788")


def dormitory(g):
    g.select("Dormitory", "Footing")
    foundation(g)
    for rear in [False, True]:
        with g.frame((0, D if rear else -D, 0), pi if rear else 0):
            long_wall(g, rear)
    stair_end(g)
    with g.frame((-W, 0, 0), -pi / 2):
        # The far end is mostly obscured by another building in F009-01 and 15.
        wall(g, D * 2, FLOOR, 8.206, [], COOL, 938, grain=False)
        for x in [-12, 0, 12]:
            pipe(g, x)
    courts(g)
    roof(g, [RIM, *COURTS], EAVE, 0.412, overhang=0.55)
