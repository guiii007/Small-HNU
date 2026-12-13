"""002 Old Library. A local east-facing elevation looks toward -Y.
+X is approximately north, +Y west. See S01-6/8, S02-3, S23-20 and G61.
"""

from math import pi, cos, sin
from random import Random

from .mesh import tint
from .paint import BRICK, OXIDE, EDGE, GLASS, RIDGE, IVORY, JADE, PIPE
from .roofs import slope, arch, crest, BREAK
from .walls import window, oculus

CLAY = "bb5940"
LIT = "d37150"
MORTAR = "a34b38"
PALE = "dac7ad"
SLATE = "756e62"
IRON = "333c40"
BAY = 4.49
WING = 23.25
HIP = 6.94
WING_END = 14.75
WING_EAVE = 10.32
CORNICE = 13.85


def field(g, x, y, z, w, h, seed=401, base=CLAY):
    """Horizontal coursing and a few uneven fired bricks. A plane per visible mark."""
    if g.motion:
        return
    rng = Random(seed)
    rows = max(1, round(h / 0.137))
    for i in range(rows):
        v = z + h * i / rows
        if i % 2 == 0:
            g.panel(
                [(x - w / 2, v), (x + w / 2, v), (x + w / 2, v + 0.014), (x - w / 2, v + 0.014)],
                y - 0.004,
                tint(base, 0.84),
            )
        for j in range(round(w * 0.22)):
            a = x - w / 2 + rng.uniform(0.01, w - 0.32)
            b = a + 0.292
            g.panel(
                [(a, v + 0.019), (b, v + 0.019), (b, v + 0.126), (a, v + 0.126)],
                y - 0.007,
                tint(base, rng.uniform(0.81, 1.16)),
            )


def bands(g, x, y, z, width, height):
    """Vertical glazing set behind the piers, subdivided by dark metal spandrels."""
    g.block(x, y - 0.049, z, width, 0.12, height, IRON)
    step = height / 3
    for i in range(3):
        v = z + i * step + 0.12
        g.block(x, y - 0.119, v, width - 0.092, 0.039, step - 0.29, GLASS)
        g.block(x, y - 0.15, v - 0.14, width, 0.149, 0.125, EDGE)
        if not g.motion:
            g.block(x, y - 0.153, v + 0.73 * step, width, 0.042, 0.062, IRON)
            for j in (1, 2):
                g.block(x + width * (j / 3 - 0.5), y - 0.15, v, 0.036, 0.04, step - 0.3, IRON)
            g.block(
                x - width * 0.286, y - 0.15, v + 0.76 * step, width * 0.211, 0.018, 0.16 * step, "66767b"
            )
            for j in range(1, 5):
                g.block(x, y - 0.145, v + j * step * 0.145, width, 0.035, 0.033, IRON)


def balcony(g, x, y, z, w, reach):
    g.block(x, y - reach / 2, z, w, reach, 0.28, SLATE)
    g.block(x, y - reach / 2, z + 0.18, w + 0.105, reach + 0.05, 0.12, PALE)
    g.block(x, y - reach, z + 0.31, w, 0.18, 0.17, "a39a8b")
    for side in (-1, 1):
        g.block(x + side * (w / 2 - 0.11), y - reach / 2, z + 0.36, 0.19, reach, 0.65, PALE)
    for t in [-0.5, -0.165, 0.165, 0.5]:
        g.block(x + t * (w - 0.22), y - reach, z + 0.39, 0.175, 0.22, 0.65, PALE)
    for t in [0.56, 0.74, 0.92]:
        g.block(x, y - reach, z + t, w, 0.103, 0.056, IRON)
    g.block(x, y - reach, z + 0.98, w + 0.025, 0.27, 0.087, "b5ac99")


def arcade(g):
    """A recessed porch with three actual open arches, piers, springers and an inner wall."""
    g.part("02 · Stone arcade")
    y = -9.43
    z = 2.12
    radius = 1.8
    g.block(0, -8.66, 0, 15.12, 3.75, 0.55, "ae9783")
    for i in range(4):
        depth = (4 - i) * 0.384
        g.block(0, -10.45 - depth * 0.5, 0, 13.18, depth, 0.137 * (i + 1), "ad9984")
        g.block(0, -10.45 - depth + 0.055, 0.137 * (i + 1) - 0.043, 13.27, 0.195, 0.048, PALE)
    for s in (-1, 1):
        g.block(s * 6.91, -11.09, 0, 0.61, 1.5, 0.64, SLATE)
        g.block(s * 6.91, -11.09, 0.61, 0.69, 1.55, 0.12, PALE)
    g.block(0, -7.34, 0.54, 14.98, 0.2, 4.17, "f4dfbd")
    window(g, 0, 0.56, 3.12, 2.71, 6, 4, y=-7.48, door=True)
    for side in [-1, 1]:
        window(g, side * BAY, 1.14, 1.36, 1.94, 4, 5, y=-7.47)
        g.block(side * 7.04, -8.39, 0.52, 0.79, 1.92, 4.13, CLAY)
        if not g.motion:
            for c in [-1, 1]:
                x = side * 0.81
                g.beam((x - 0.5 * c, -7.694, 1.12), (x + 0.5 * c, -7.694, 2.57), 0.042, IRON)
        g.block(side * 1.83, -7.65, 0.59, 0.34, 0.06, 2.87, JADE)
    for i in [-1.5, -0.5, 0.5, 1.5]:
        u = BAY * i
        w = BAY - 2 * radius
        g.block(u, y + 0.31, 0.53, w, 0.65, z - 0.5, PALE)
        g.block(u, y + 0.2, 0.53, w + 0.086, 0.94, 0.17, "c5b199")
        g.block(u, y + 0.285, z - 0.07, w + 0.37, 0.9, 0.14, IVORY)
        g.panel([(u - 0.46, z - 0.07), (u, z - 0.52), (u + 0.46, z - 0.07)], y - 0.056, "b8a180")
        g.panel([(u - 0.36, z - 0.11), (u, z - 0.46), (u + 0.36, z - 0.11)], y - 0.061, RIDGE)

    def ring(cx, t, r, v):
        return (cx + r * cos(t), v, z + r * sin(t))

    for k in (-1, 0, 1):
        u = k * BAY
        n = 12 if g.motion else 36
        for i in range(n):
            t0 = pi * i / n
            t1 = pi * (i + 1) / n
            a, b = ring(u, t0, radius, y), ring(u, t1, radius, y)
            c, d = ring(u, t0, radius, y + 0.59), ring(u, t1, radius, y + 0.59)
            g.face([a, b, d, c], PALE)
            g.face([a, b, (b[0], y, 4.72), (a[0], y, 4.72)], CLAY)
            g.face([c, d, (d[0], y + 0.59, 4.72), (c[0], y + 0.59, 4.72)], CLAY)
            g.face(
                [
                    ring(u, t, v, y - 0.047)
                    for t, v in [(t0, radius), (t0, radius + 0.285), (t1, radius + 0.285), (t1, radius)]
                ],
                PALE if i % 4 else "cfb994",
            )
            if not g.motion:
                g.beam(
                    ring(u, t0, radius + 0.28, y - 0.08),
                    ring(u, t1, radius + 0.28, y - 0.08),
                    0.085,
                    IVORY,
                )
                if i % 2 == 0:
                    g.beam(
                        ring(u, t0, radius + 0.135, y - 0.068),
                        ring(u, t1, radius + 0.191, y - 0.068),
                        0.049,
                        "edddbf",
                    )
        for sign in (-1, 1):
            g.block(
                u + sign * (radius + BAY / 2) / 2, y + 0.285, z, BAY / 2 - radius, 0.56, 4.72 - z, CLAY
            )
        balcony(g, u, y, 4.54, BAY - 0.04, 1.33 if k else 1.77)
    g.block(0, -8.43, 4.41, 14.73, 2.02, 0.25, PALE)


def tower(g):
    g.select("Library", "01 · Reading room | red brick")
    # The lower block ends behind the white reveal so light reaches the arcade.
    g.block(0, -3.67, 0.06, 14.99, 7.18, 4.53, CLAY)
    g.block(0, -4.69, 4.56, 14.99, 9.28, CORNICE - 4.85, CLAY)
    g.block(0, -4.69, CORNICE - 0.48, 15.45, 9.66, 0.42, PALE)
    for sign in (-1, 1):
        with g.frame((sign * 7.51, -4.73, 0), sign * pi / 2):
            field(g, 0, 0, 4.7, 9, 8.46)
    arcade(g)
    g.part("03 · Nine high lights", "Glass")
    for i in range(-4, 5):
        bands(g, i * 1.61, -9.34, 4.79, 1.024, 8.57)
    for i in range(-5, 5):
        x = (i + 0.5) * 1.61
        w = 0.583 if abs(i + 0.5) < 4 else 0.78
        g.block(x, -9.436, 4.64, w, 0.35, 8.83, LIT)
        field(g, x, -9.611, 4.68, w, 8.67, i + 51, LIT)
        g.block(x, -9.57, 13.21, w + 0.029, 0.32, 0.216, PALE)
    g.part("04 · Cornice | ochre inlay")
    cornice(g, 0, -9.71, CORNICE - 0.498, 15.64, 18)


def cornice(g, x, y, z, w, n):
    g.block(x, y, z, w, 0.395, 0.42, PALE)
    for d in [0, 0.393]:
        g.block(x, y - 0.195, z + d, w, 0.11, 0.067, IVORY)
    if g.motion:
        return
    for i in range(n):
        u = x + w * ((i + 0.5) / n - 0.5)
        g.block(u, y - 0.209, z + 0.086, w / n * 0.79, 0.055, 0.24, JADE)
        g.block(u, y - 0.249, z + 0.113, w / n * 0.55, 0.031, 0.177, "bc9749")
        g.rod((u, y - 0.253, z + 0.209), (u, y - 0.29, z + 0.209), 0.092, IVORY, sides=4)


def bridges(g):
    g.part("05 · Shoulders | recessed links")
    g.block(0, 0.03, 0, 36.8, 10.05, 9.57, CLAY)
    g.block(0, 0.03, 0, 36.89, 10.14, 0.54, SLATE)
    for sign in (-1, 1):
        x = sign * 9.8
        g.block(x, -3.66, 0.01, 4.69, 8.72, 10.86, CLAY)
        g.block(x, -8.03, 0, 4.75, 0.17, 0.64, "bdaf9c")
        g.block(x, -8.046, 0.58, 4.66, 0.098, 9.94, MORTAR)
        for j in (-1, 0, 1):
            bands(g, x + 1.192 * j, -8.105, 0.81, 0.899, 9.58)
        g.part("06 · Shoulder terraces", "Glaze")
        # A shallow skirt around a flat recessed parapet.
        with g.frame((x, -3.51, 0)):
            g.block(0, 0.09, 10.77, 4.73, 8.89, 0.21, SLATE)
            for k in [-1, 1]:
                g.block(k * 2.214, 0.04, 10.92, 0.16, 9.27, 0.49, PALE)
            g.block(0, -4.56, 10.92, 4.54, 0.18, 0.49, PALE)
            g.block(0, 4.56, 10.92, 4.54, 0.18, 0.49, PALE)
            slope(
                g,
                (-2.3, 2.3, -4.56),
                (-3.51, 3.51, -5.77),
                11.06,
                10.28,
                (0.35, 0.35),
                edge_scale=0.64,
                rows=4,
            )
            with g.frame((0, 0, 0), sign * pi / 2):
                slope(
                    g,
                    (-4.56, 4.56, -2.3),
                    (-5.77, 4.56, -3.51) if sign > 0 else (-4.56, 5.77, -3.51),
                    11.06,
                    10.28,
                    (0.35 if sign > 0 else 0, 0.35 if sign < 0 else 0),
                    hips=(False, False),
                    edge_scale=0.64,
                    rows=4,
                )
        g.part("05 · Shoulders | recessed links")
        g.block(sign * 11.97, -8.13, 0.34, 0.43, 0.56, 10.32, LIT)
        g.block(sign * 11.97, -8.13, 0, 0.52, 0.6, 0.63, PALE)
        cornice(g, x, -8.31, 9.88, 4.92, 6)
        field(g, sign * 14.78, -5.017, 0.68, 5.2, 8.78)
        # Ascending openings on the stair wall. The opposite side is inferred.
        for j in range(3):
            oculus(g, sign * (13.44 + j * 1.08), 4.23 + 1.06 * j, 0.51, -5.045, octagon=True)
        window(g, sign * 14.74, 0.55, 2.18, 2.83, 4, 5, y=-5.04, door=True)
        g.block(sign * 14.74, -5.86, 3.32, 3.66, 1.83, 0.18, PALE)
        for k in (-1, 1):
            g.block(sign * 14.74 + k * 1.58, -6.47, 0, 0.184, 0.18, 3.34, PALE)
        with g.frame((sign * 12.45, 5.073, 0), pi):
            field(g, 0, 0, 0.6, 9.8, 8.83)
            for u in (-2.52, 0, 2.52):
                for h in [0.98, 5.94]:
                    window(g, u, h, 1.21, 2.33, 3, 5)
    # The transverse roof is common to the two wings.

    g.part("07 · Cross roofs", "Glaze")
    with g.frame((0, 0.23, 0)):
        for angle in (0, pi):
            with g.frame((0, 0, 0), angle):
                slope(g, (-20.65, 20.65, 0), (-21.22, 21.22, -5.97), 11.93, 9.79, (0, 0), (False, False))
        crest(g, (-20.55, 0, 11.93), (20.55, 0, 11.93), 0.27, False)


def western_stack(g):
    g.part("08 · West stack")
    g.block(0, 8.91, 0, 14.64, 13.1, 10.31, CLAY)
    g.block(0, 8.91, 0, 14.8, 13.28, 0.55, SLATE)
    with g.frame((0, 15.48, 0), pi):
        field(g, 0, 0, 0.59, 14.6, 9.49)
        for sign in (-1, 1):
            for z in (1.36, 5.85):
                window(g, sign * 2.86, z, 0.87, 2.57, 2, 6)
            g.column(sign * 4.66, -0.23, 0.08, 0.084, 9.52, PIPE, sides=7)
            g.beam((sign * 4.66, -0.23, 9.58), (sign * 4.66, -1.42, 10.34), 0.144, PIPE)
    for sign in (-1, 1):
        with g.frame((sign * 7.34, 9.1, 0), sign * pi / 2):
            field(g, 0, 0, 0.56, 12.4, 9.2)
            for j in (0, 3.6, -2.26):
                for z in (1.06, 5.94):
                    window(g, j, z, 1.55, 2.64, 4, 5)
    g.part("09 · West hip", "Glaze")
    with g.frame((0, 8.63, 0)):
        hip(g, 8.36, 8.25, 8.05, 1.84, 10.24, 13.82, 1.12)

        # S01-6 shows a dark inset below the short rear ridge. No claim
        # about its purpose or depth. Follow the pitch rather than adding a tower.
        def inset(x, t):
            return (x, -8.25 * t, 10.24 + 3.58 * arch(t) + 0.168)

        for i in range(5):
            a, b = 0.055 + i * 0.108, 0.055 + (i + 1) * 0.108
            g.face([inset(-1.72, a), inset(-1.72, b), inset(1.72, b), inset(1.72, a)], "665449")
            for sign in [-1, 1]:
                g.beam(inset(sign * 1.74, a), inset(sign * 1.74, b), 0.13, RIDGE)
        for t in (0.055, 0.595):
            g.beam(inset(-1.8, t), inset(1.8, t), 0.14, RIDGE)


def hip(g, half, front, back, ridge, eave, peak, lift):
    for depth, angle in ((front, 0), (back, pi)):
        with g.frame((0, 0, 0), angle):
            slope(g, (-ridge, ridge, 0), (-half, half, -depth), peak, eave, (lift, lift), rows=9)
    for side in [-1, 1]:
        with g.frame((0, 0, 0), side * pi / 2):
            lo, hi = sorted([-front * side, back * side])
            slope(
                g,
                (-0.009, 0.009, -ridge),
                (lo, hi, -half),
                peak,
                eave,
                (lift, lift),
                (False, False),
                rows=9,
            )
    crest(g, (-ridge, 0, peak), (ridge, 0, peak), 0.34)


def wing_roof(g):
    high, low = 14.03, WING_EAVE
    half = WING_END - HIP * (1 - BREAK)
    knee = low + (high - low) * arch(BREAK)
    for turn in (-1, 1):
        with g.frame((0, 0, 0), turn * pi / 2):
            slope(
                g,
                (-half, half, 0),
                (-WING_END, WING_END, -HIP),
                high,
                low,
                (1.43, 1.43),
                split=BREAK,
                rows=10,
            )
        with g.frame((0, 0, 0), 0 if turn < 0 else pi):
            span = HIP * BREAK
            slope(
                g,
                (-span, span, -half),
                (-HIP, HIP, -WING_END),
                knee,
                low,
                (1.43, 1.43),
                (False, False),
                end_profile=True,
                rows=6,
            )
            g.panel([(-span, knee - 0.04), (span, knee - 0.04), (0, high)], -half + 0.04, IVORY)
            g.panel(
                [(-span * 0.8, knee + 0.01), (span * 0.8, knee + 0.01), (0, high - 0.53)],
                -half + 0.018,
                JADE,
            )
            g.panel(
                [(-span * 0.63, knee + 0.12), (span * 0.63, knee + 0.12), (0, high - 0.86)],
                -half - 0.004,
                BRICK,
            )
            for side in (-1, 1):
                g.beam(
                    (0, -half - 0.09, high + 0.085),
                    (side * span, -half - 0.09, knee + 0.063),
                    0.234,
                    IVORY,
                )
                g.beam(
                    (0, -half - 0.12, high - 0.15), (side * span, -half - 0.12, knee - 0.16), 0.124, JADE
                )
    crest(g, (0, -half, high), (0, half, high), 0.33)


def wing(g, side):
    ident = "North" if side > 0 else "South"
    g.part("10 · " + ident + " wing")
    g.block(0, 0, 0, 11.93, 27.12, 10.19, CLAY)
    g.block(0, 0, 0, 12.08, 27.31, 0.57, "98816c")
    g.block(0, 0, 9.65, 12.28, 27.53, 0.45, MORTAR)
    for angle, front in [(0, True), (pi, False)]:
        with g.frame((0, 0, 0), angle):
            field(g, 0, -13.574, 0.64, 11.87, 8.98)
            for k in (-1, 0, 1):
                bands(g, k * 1.535, -13.64, 4.03, 1.12, 5.75)
            for k in (-1, 1):
                g.block(k * 4.28, -13.638, 7.87, 0.86, 0.18, 0.834, "f1e4c7")
                g.block(k * 4.28, -13.742, 7.99, 0.64, 0.05, 0.61, PALE)
                g.block(k * 4.28, -13.79, 8.1, 0.32, 0.065, 0.35, "e8dcc4")
            window(g, 0, 0.36, 2.14, 3.19, 4, 5, y=-13.66, door=True)
            balcony(g, 0, -13.743, 3.91, 4.64, 0.97)
            for j in range(3):
                g.block(0, -14.39 - 0.28 * j, 0, 3.51, 1.84, 0.13 * (3 - j), PALE)
            cornice(g, 0, -13.77, 9.78, 12.34, 16)
    g.part("11 · " + ident + " lights", "Glass")
    for sign in (-1, 1):
        with g.frame((sign * 5.989, 0, 0), sign * pi / 2):
            field(g, 0, 0, 0.69, 26.92, 8.93)
            for j in range(-3, 4):
                x = j * 3.49
                if sign != side:
                    if abs(j) <= 1:
                        continue
                    if abs(j) == 3:
                        for z in (2.35, 7.17):
                            oculus(g, x, z, 0.68, -0.03, octagon=True)
                        continue
                if sign == side:
                    g.block(x + 1.49, -0.129, 0.62, 0.46, 0.36, 9.17, LIT)
                for z in (0.96, 5.78):
                    window(g, x, z, 2.14, 3.15, 5, 6, y=-0.04)
                g.block(x, -0.17, 4.4, 2.43, 0.2, 0.26, "b28e70")
            for j in [-1, 1]:
                g.column(j * 12.45, -0.21, 0, 0.073, 9.71, PIPE)
            g.block(0, -0.229, 9.73, 27.02, 0.47, 0.31, OXIDE)
    g.part("12 · " + ident + " broken gable", "Glaze")
    wing_roof(g)


def library(g):
    tower(g)
    bridges(g)
    western_stack(g)
    g.part("13 · Reading room | emerald crown", "Glaze")
    with g.frame((0, -5.66, 0)):
        hip(g, 8.6, 5.25, 8.54, 3.48, CORNICE, 17.83, 1.49)
    for side in (-1, 1):
        with g.frame((WING * side, -0.97, 0)):
            wing(g, side)
