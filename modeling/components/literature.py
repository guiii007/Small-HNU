"""007 · 中国语言文学学院. F007-12 for the portico, 15/21 for bays.
Local front looks along -Y. The roof intersections and depth are provisional.
"""

from math import sin, cos, pi
from random import Random
from pathlib import Path
import bpy
from .mesh import tint
from .paint import GLASS
from .library import field

BRICK = "c87950"
LIGHT = "d8905e"
RED = "903d30"
DARK = "582934"
CILL = "d5bf9c"
STONE = "ae9f88"
CAP = "ede0c4"
SLATE = "515b65"
TILE = "727e85"
EAVE = 9.4
END = 34.8
SHOULDER = 26.4
FLOOR = 0.9


def sash(g, x, y, z, w, h, panes=4, door=False, opened=False):
    """The red casements sit behind a double brick reveal."""
    g.part("03 · Oak casements")
    g.block(x, y - 0.015, z, w + 0.06, 0.075, h, DARK)
    g.block(x, y - 0.067, z + 0.065, w - 0.12, 0.033, h - 0.13, GLASS)
    if g.motion:
        g.block(x, y - 0.11, z, 0.085, 0.084, h, RED)
        return
    for d in [-1, 1]:
        g.block(x + d * (w / 2 - 0.046), y - 0.095, z, 0.092, 0.08, h, RED)
    for t in [0, h - 0.095, h - 0.54]:
        g.block(x, y - 0.1, z + t, w, 0.088, 0.094, RED)
    g.block(x, y - 0.11, z, 0.077, 0.084, h - 0.48, RED)
    g.part("04 · Muntins")
    for i in range(1, panes):
        u = x - w / 2 + w * i / panes
        g.block(u, y - 0.117, z + 0.05, 0.027, 0.053, h - 0.1, "b57650")
    for j in range(1, 5):
        g.block(x, y - 0.117, z + 0.063 + (h - 0.61) * j / 5, w - 0.08, 0.04, 0.027, "ba926e")
    if door:
        for d in [-1, 1]:
            a = x + d * w * 0.247
            g.block(a, y - 0.133, z + 0.04, w * 0.442, 0.066, 0.89, RED)
            g.block(a, y - 0.17, z + 0.17, w * 0.327, 0.029, 0.58, DARK)
            g.block(a, y - 0.19, z + 0.21, w * 0.276, 0.026, 0.5, RED)
            g.block(x + d * 0.125, y - 0.19, z + 1.04, 0.033, 0.091, 0.23, "d79a4d")
    if opened:
        with g.frame((x - w * 0.48, y - 0.135, z + 0.07), -0.98):
            for u in [0, w * 0.45]:
                g.block(u, 0, 0, 0.06, 0.056, h - 0.62, RED)
            for j in range(6):
                g.block(w * 0.225, 0, (h - 0.67) * j / 5, w * 0.47, 0.061, 0.05, RED)
            g.block(w * 0.225, 0, 0, 0.026, 0.051, h - 0.62, RED)


def base(g, w, d, y):
    g.part("01 · Stone foundation")
    for z, h, e, c in [
        (-0.06, 0.2, 0.17, "857566"),
        (0.14, 0.195, 0.15, "b9a589"),
        (0.335, 0.23, 0.115, "a48e74"),
        (0.565, 0.26, 0.07, "d3b692"),
        (0.825, 0.075, 0.08, CILL),
    ]:
        g.block(0, y, z, w + 2 * e, d + 2 * e, h, c)


def row(g, width, n, types, seed):
    """A sequence of unequal openings on an elevation at local y=0."""
    rng = Random(seed)
    pitch = width / n
    for i, kind in enumerate(types):
        x = (i - (n - 1) * 0.5) * pitch
        g.part("02 · Brick bays")
        color = tint(BRICK, rng.uniform(0.94, 1.045))
        g.block(x, 0.155, FLOOR, pitch, 0.31, EAVE - FLOOR, color)
        field(g, x, 0, FLOOR, pitch, EAVE - FLOOR, seed + i, color)
        g.part("05 · Brick pilasters")
        for d in (-1, 1):
            w = 0.27 if pitch > 2.8 else 0.207
            u = x + d * (pitch - w) / 2
            g.block(u, -0.072, FLOOR, w, 0.15, EAVE - FLOOR, LIGHT)
            if not g.motion:
                for j in range(1, 31):
                    g.block(u, -0.15, FLOOR + j * 0.27, w, 0.011, 0.014, "b46948")
        for upper in [False, True]:
            if kind == "blind" or (not upper and kind == "high"):
                continue
            door = not upper and kind == "door"
            low = not upper and kind == "strip"
            z = 5.94 if upper else FLOOR if door else 3.13 if low else 1.8
            h = 2.43 if upper else 3.38 if door else 1.09 if low else 2.45
            w = 2.54 if kind == "strip" else 1.57 if door else 1.27 if kind == "thin" else 1.48
            g.part("06 · Lintels and sills")
            for d in [-1, 1]:
                g.block(x + d * (w / 2 + 0.083), -0.094, z, 0.168, 0.197, h, "b76845")
            g.block(x, -0.09, z + h, w + 0.32, 0.19, 0.235, "ae603d")
            if not g.motion:
                for j in range(-6, 7):
                    g.block(
                        x + j * (w + 0.26) / 13,
                        -0.195,
                        z + h,
                        (w + 0.26) / 13 - 0.012,
                        0.022,
                        0.232,
                        tint(LIGHT, rng.uniform(0.84, 1.06)),
                    )
            if not door:
                g.block(x, -0.153, z - 0.109, w + 0.28, 0.33, 0.11, CILL)
            sash(g, x, 0, z, w, h, 6 if kind == "strip" else 4, door, upper and kind == "open")
            if door:
                g.part("07 · Side entrance")
                g.block(x, -0.61, 4.39, 2.34, 1.39, 0.122, "454237")
                for j in range(5):
                    g.block(x, -0.16 - j * 0.29, -0.04, 2.34, 0.31, 0.94 - j * 0.181, STONE)
                for d in [-1, 1]:
                    g.beam((x + d * 0.78, -0.1, 3.81), (x + d * 0.78, -1.04, 4.39), 0.061, DARK)
    g.part("08 · Eave boards")
    for z, h, d, c in [
        (8.98, 0.152, 0.29, "804337"),
        (9.13, 0.14, 0.63, "6d392d"),
        (9.27, 0.182, 1.05, RED),
    ]:
        g.block(0, -0.18, z, width, d, h, c)


def wings(g):
    # Main bar, two deeper end bays and the central projecting tower.
    base(g, 2 * SHOULDER, 14.4, 0)
    g.part("02 · Brick bays")
    g.block(0, 0, FLOOR, 2 * SHOULDER, 13.75, EAVE - FLOOR, BRICK)
    for side in [-1, 1]:
        cx = side * (END + SHOULDER) / 2
        with g.frame((cx, 0, 0)):
            base(g, 8.4, 17.6, 0)
            g.part("02 · Brick bays")
            g.block(0, 0, FLOOR, 7.76, 17.01, EAVE - FLOOR, BRICK)
            for end in [-1, 1]:
                with g.frame((0, 8.8 * end, 0), pi if end > 0 else 0):
                    row(g, 8.4, 3, ["normal"] * 3, 580 + end + side * 8)
            g.part("02 · Brick bays")
            g.block(-side * 4.04, 0, FLOOR, 0.32, 17.58, EAVE - FLOOR, BRICK)
        with g.frame((side * 16.8, -7.2, 0)):
            row(g, 19.2, 6, ["normal"] * 4 + ["open", "normal"], 392 + side)
        # F007-06/07 and F007-16/18 have different blind bays and doors.
        types = (
            ["normal", "normal", "blind", "high", "normal", "normal"]
            if side > 0
            else ["high", "normal", "door", "blind", "normal", "normal"]
        )
        with g.frame((side * END, 0, 0), side * pi / 2):
            row(g, 17.6, 6, types, 102 + side)
        g.part("09 · Rainwater goods")
        for u, y in [(7.47, -7.47), (25.98, -7.47), (25.91, 7.46), (4.99, 7.46), (17.34, 7.46)]:
            g.column(u * side, y, 0.05, 0.067, 9.29, "734333", sides=8)
            for z in [1.1, 4.7, 8.5]:
                g.block(u * side, y, z, 0.168, 0.168, 0.07, "734333")
    with g.frame((0, 7.2, 0), pi):
        row(g, 52.8, 17, ["normal"] * 6 + ["open", "strip", "strip", "normal"] + ["normal"] * 7, 271)
        g.part("10 · Rear stringcourse and shelter")
        g.block(0, -0.146, 4.98, 52.8, 0.062, 0.32, "dccbb1")
        g.block(0, -0.29, 9.06, 52.8, 1.07, 0.411, "e2d9be")
        g.block(23.73, -1.38, 3.27, 5.22, 2.71, 0.115, "786c5a")
        for x in (21.23, 26.14):
            g.block(x, -2.65, 0, 0.071, 0.07, 3.28, DARK)
        if not g.motion:
            for i in range(14):
                g.block(21.18 + i * 0.391, -1.37, 3.38, 0.027, 2.69, 0.03, CILL)
        # A visible service strip rather than a second copy of the portico.
        g.part("11 · Service units")
        for i in range(15):
            x = -20.8 + i * 3.05
            g.block(x, -0.435, 0.07, 1.05, 0.5, 0.749, "b9b29e")
            if not g.motion:
                for j in range(6):
                    g.block(x, -0.7, 0.18 + j * 0.086, 0.85, 0.038, 0.036, "8a857d")


def arch(g, x):
    g.part("13 · Arched red windows")
    y = -8.64
    spring = 7.53
    r = 0.902
    sash(g, x, y, 5.51, 2 * r, spring - 5.51)
    for i in range(30):
        a, b = pi * i / 30, pi * (i + 1) / 30

        def pt(t, radius, depth):
            return (x + radius * cos(t), y - depth, spring + radius * sin(t))

        g.face([(x, y - 0.08, spring), pt(a, r, 0.08), pt(b, r, 0.08)], GLASS)
        g.beam(pt(a, r, 0.1), pt(b, r, 0.1), 0.095, RED)
        if not g.motion and i and i % 5 == 0:
            g.beam((x, y - 0.11, spring), pt(a, r, 0.11), 0.039, "d0b997")
        for inner, outer, offset, c in [(0.96, 1.23, 0.22, CILL), (1.22, 1.284, 0.255, CAP)]:
            g.face(
                [pt(a, inner, offset), pt(a, outer, offset), pt(b, outer, offset), pt(b, inner, offset)],
                c,
            )
            g.face(
                [pt(a, inner, offset), pt(b, inner, offset), pt(b, inner, 0.01), pt(a, inner, 0.01)],
                STONE,
            )
            g.face(
                [pt(a, outer, 0.01), pt(b, outer, 0.01), pt(b, outer, offset), pt(a, outer, offset)], c
            )
    for s in (-1, 1):
        g.block(x + 1.107 * s, y - 0.14, 5.5, 0.292, 0.2, 2.03, CILL)
    g.block(x, y - 0.273, 8.47, 0.22, 0.116, 0.39, CAP)


def relief(g):
    """Typeset F007-12 from right to left. Bake the seven glyphs and unlink the subset."""
    if g.motion:
        return
    g.part("17 · College inscription")
    font = bpy.data.fonts.load(str(Path(__file__).resolve().parents[1] / "fonts" / "plaque.otf"))
    curve = bpy.data.curves.new("Inscription", type="FONT")
    curve.font = font
    curve.body = "院二第學大南湖"
    curve.align_x = "CENTER"
    curve.align_y = "CENTER"
    curve.resolution_u = 3
    obj = bpy.data.objects.new("Typeset", curve)
    bpy.context.scene.collection.objects.link(obj)
    bpy.context.view_layer.update()
    baked = obj.to_mesh()
    baked.calc_loop_triangles()
    if len(baked.loop_triangles) < 100:
        raise ValueError("Plaque glyphs unavailable")
    xs = [v.co.x for v in baked.vertices]
    ys = [v.co.y for v in baked.vertices]
    xr = (min(xs), max(xs))
    yr = (min(ys), max(ys))

    def fit(v, values):
        return (v - values[0]) / (values[1] - values[0]) - 0.5

    g.mesh(
        [(fit(v.co.x, xr) * 4.128, -9.077, 11.35 + fit(v.co.y, yr) * 0.638) for v in baked.vertices],
        [tuple(t.vertices) for t in baked.loop_triangles],
        "4b514a",
    )
    obj.to_mesh_clear()
    bpy.data.objects.remove(obj, do_unlink=True)
    bpy.data.curves.remove(curve)
    bpy.data.fonts.remove(font)


def pediment(g):
    g.part("16 · Stepped parapet and dentils")
    for z, w, h, y, d, c in [
        (9.27, 14.7, 0.35, -8.83, 0.69, STONE),
        (9.62, 14.92, 0.113, -8.83, 1.01, CAP),
        (9.77, 15.18, 0.17, -8.83, 1.17, CILL),
        (9.94, 15.36, 0.091, -8.83, 1.29, "625e53"),
    ]:
        g.block(0, y, z, w, d, h, c)
    for i in range(-29, 30):
        g.block(i * 0.251, -9.346, 9.685, 0.102, 0.145, 0.119, CAP)

    def crown(x, y, z, w, h, rise):
        g.block(x, y, z, w, 0.54, h, STONE)
        for s in [-1, 1]:
            g.block(x + s * w * 0.431, y, z, w * 0.14, 0.565, h - 0.23, "b8ac96")
        a, b, c = (
            (x - w * 0.5, y - 0.27, z + h),
            (x + w * 0.5, y - 0.27, z + h),
            (x, y - 0.27, z + h + rise),
        )
        g.mesh(
            [a, b, c] + [(u, v + 0.54, t) for u, v, t in [a, b, c]],
            [(0, 1, 2), (5, 4, 3), (1, 4, 5, 2), (2, 5, 3, 0)],
            STONE,
        )
        for u in [a, b]:
            g.beam(u, c, 0.685, "807d6c", 0.109)

    crown(0, -8.65, 9.97, 7.2, 1.82, 1.21)
    for s in [-1, 1]:
        g.block(s * 5.31, -8.65, 10.01, 3.38, 0.49, 0.95, "988f7b")
        g.block(s * 5.31, -8.65, 10.94, 3.51, 0.64, 0.112, "69675d")
        crown(s * 5.55, -8.84, 10.2, 1.58, 1.02, 0.395)
        for k in [-1, 0, 1]:
            x = s * 5.55 + k * 0.428
            g.rod((x, -9.115, 11.04), (x, -9.218, 11.04), 0.134, CILL)
            g.block(x, -9.138, 10.542, 0.077, 0.082, 0.37, CILL)
    g.block(0, -8.964, 10.88, 4.61, 0.146, 0.972, "d1c6ac")
    for z in [10.831, 11.852]:
        g.block(0, -9.032, z, 4.79, 0.157, 0.081, CILL)
    relief(g)


def portico(g):
    g.part("12 · Projecting entrance bays")
    g.block(0, -7.77, 0, 14.4, 1.73, 9.51, BRICK)
    g.block(0, -7.78, 0, 14.49, 1.85, 0.91, STONE)
    field(g, 0, -8.635, 0.92, 14.4, 8.47, 104, BRICK)
    for s in [-1, 1]:
        for x in [4.91, 6.765]:
            g.block(s * x, -8.848, 0.891, 1.0, 0.61, 8.45, LIGHT)
            field(g, s * x, -9.153, 0.93, 1, 8.43, 424, LIGHT)
        for z in [1.8, 5.87]:
            sash(g, s * 5.844, -8.654, z, 0.936, 3.09, 3)
            g.block(s * 5.844, -8.895, z - 0.102, 1.19, 0.58, 0.114, CILL)
    g.block(0, -8.703, 0.91, 8.87, 0.126, 4.51, CAP)
    for x in [-2.83, 0, 2.83]:
        sash(g, x, -8.8, 0.92, 1.84, 3.42, 4, True)
        g.block(x, -8.966, 4.36, 2.097, 0.453, 0.158, DARK)
        g.block(x, -8.95, 4.54, 0.324, 0.339, 0.389, "524733")
        arch(g, x)
    g.part("14 · Four fluted columns")
    for x in [-4.2, -1.4, 1.4, 4.2]:
        g.column(x, -11.36, 0.923, 0.386, 4.005, CILL, 0.326, 24)
        for z, h, r, c in [
            (0.9, 0.16, 0.437, STONE),
            (1.06, 0.119, 0.405, CAP),
            (4.66, 0.082, 0.368, CAP),
            (4.759, 0.119, 0.379, CILL),
            (4.88, 0.16, 0.435, CAP),
        ]:
            g.column(x, -11.36, z, r, h, c, sides=24)
        if not g.motion:
            for j in range(20):
                t = pi * j / 10
                g.rod(
                    (x + 0.378 * cos(t), -11.36 + 0.378 * sin(t), 1.128),
                    (x + 0.324 * cos(t), -11.36 + 0.324 * sin(t), 4.69),
                    0.029,
                    CAP,
                    sides=5,
                )
    g.part("15 · Pierced balcony")
    for z, h, w, d, c in [
        (5, 0.411, 9.71, 3.62, CAP),
        (5.407, 0.127, 9.92, 3.83, STONE),
        (5.533, 0.135, 10.11, 4.02, CAP),
        (5.668, 0.116, 10.24, 4.132, "71695a"),
    ]:
        g.block(0, -10.14, z, w, d, h, c)
    for k in range(42):
        g.block(-4.87 + k * 0.237, -12.074, 5.433, 0.085, 0.087, 0.114, CAP)
    for z in [5.782, 6.508]:
        g.block(0, -11.824, z, 9.45, 0.361, 0.161, "736f61")
        for s in (-1, 1):
            g.block(s * 4.57, -10.237, z, 0.319, 3.21, 0.161, "726c60")
    for k in range(4):
        u = -4.5 + k * 3
        g.block(u, -11.83, 5.78, 0.484, 0.446, 0.916, "766e60")
        g.rod((u, -12.061, 6.219), (u, -12.123, 6.219), 0.124, CILL)
        for j in range(1, 6):
            if k != 3:
                g.block(u + 0.45 * j + 0.15, -11.82, 5.888, 0.141, 0.186, 0.711, STONE)
            for s in [-1, 1]:
                if k == 0:
                    g.block(s * 4.57, -11.746 + 0.51 * j, 5.88, 0.143, 0.147, 0.695, STONE)
    g.part("18 · Granite stair")
    g.block(0, -10.42, -0.046, 9.9, 3.56, 0.971, CILL)
    for j in range(6):
        g.block(0, -12.346 - j * 0.36, -0.05, 10.05 + j * 0.114, 0.378, 0.963 - 0.154 * j, STONE)
        g.block(0, -12.346 - j * 0.36, 0.882 - 0.154 * j, 10.14 + j * 0.114, 0.401, 0.051, CILL)
    pediment(g)


# Intersect the pitches analytically. Each valley runs from the ridge T
# to the return at the eave. No overlapping hipped volumes or buried hips.
SPAN, RUN = 30.62, 8.04
CROSS, LENGTH = 5.04, 9.57
RIDGE = LENGTH - CROSS
HIGH, LOW = 12.94, 9.53


def roof_plane(g, kind, rng):
    g.part("19 · Slate roof", "Glaze")
    depth = RUN if kind == "main" else CROSS
    y0 = -RIDGE if kind == "hip" else 0

    def point(x, t, h=0):
        return (x, y0 - t * depth, HIGH - (HIGH - LOW) * t + h)

    def interval(t):
        if kind == "main":
            return (0, SPAN - CROSS * t)
        if kind == "hip":
            return (0, CROSS * t)
        return (RUN * t if kind == "valley" else 0, RIDGE + CROSS * t)

    a, b = interval(0)
    c, d = interval(1)
    for s in (-1, 1):
        face = [point(s * a, 0), point(s * c, 1), point(s * d, 1)]
        if a != b:
            face.append(point(s * b, 0))
        g.face(face[::s], SLATE)
        g.face([(x, y, z - 0.166) for x, y, z in face[::-s]], DARK)
        for z, w, h, color in [(-0.334, 0.192, 0.374, "7b4138"), (-0.086, 0.225, 0.106, "46565d")]:
            g.block(s * (c + d) / 2, y0 - depth, LOW + z, d - c, w, h, color)
        if g.motion:
            continue
        n = round(max(d, b) / 0.218)
        for i in range(n):
            u = max(d, b) * (i + 0.5) / n
            x = s * u
            start = 0 if kind == "main" else max(0, (u - b) / CROSS)
            stop = (
                min(1, (SPAN - u) / CROSS)
                if kind == "main"
                else min(1, u / RUN)
                if kind == "valley"
                else 1
            )
            g.rod(point(x, start), point(x, stop), 0.071, tint(TILE, rng.uniform(0.79, 1.09)), sides=6)
            if stop == 1:
                g.rod(point(x, 1), (x, y0 - depth - 0.108, LOW - 0.047), 0.081, SLATE, sides=8)
        for j in range(1, round(depth / 0.286)):
            t = j / round(depth / 0.286)
            l, r = interval(t)
            g.beam(point(s * l, t), point(s * r, t), 0.019, "394851", 0.014)


def roof(g):
    rng = Random(771)
    for yaw in (0, pi):
        with g.frame((0, 0, 0), yaw):
            roof_plane(g, "main", rng)
    g.part("20 · Ridge caps", "Glaze")
    g.block(0, 0, HIGH - 0.077, SPAN * 2, 0.349, 0.208, SLATE)
    g.rod((-SPAN, 0, HIGH + 0.126), (SPAN, 0, HIGH + 0.126), 0.157, TILE)
    for s in (-1, 1):
        with g.frame((SPAN * s, 0, 0), s * pi / 2):
            for yaw, kind in [(0, "outer"), (pi, "valley"), (pi / 2, "hip"), (-pi / 2, "hip")]:
                with g.frame((0, 0, 0), yaw):
                    roof_plane(g, kind, rng)
            g.part("20 · Ridge caps", "Glaze")
            g.rod((-RIDGE - 0.11, 0, HIGH + 0.13), (RIDGE + 0.11, 0, HIGH + 0.13), 0.156, TILE)
            for j in (-1, 1):
                g.beam((0, 0, HIGH + 0.038), (j * RUN, CROSS, LOW + 0.038), 0.218, "586468", 0.108)
                for d in (-1, 1):
                    g.rod(
                        (j * RIDGE, 0, HIGH + 0.068), (j * LENGTH, d * CROSS, LOW + 0.068), 0.151, TILE
                    )
                g.block(j * RIDGE, 0, HIGH + 0.09, 0.25, 0.35, 0.265, SLATE)


def literature(g):
    g.select("Literature", "Footing")
    wings(g)
    portico(g)
    roof(g)
