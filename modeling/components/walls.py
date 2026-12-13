"""Reusable façade details. Every wall faces -Y in its local frame."""

from math import cos, pi, sin
from random import Random
from .mesh import tint
from .paint import (
    BASE,
    BLUE,
    BRICK,
    CARVE,
    EDGE,
    GLASS,
    GOLD,
    IVORY,
    JADE,
    JOINT,
    MINT,
    OXIDE,
    STONE,
    WALL,
    WOOD,
)


def ashlar(g, width, base, height, rows, seed=358):
    if g.motion:
        g.panel(
            [
                (-width / 2, base),
                (width / 2, base),
                (width / 2, base + height),
                (-width / 2, base + height),
            ],
            -0.02,
            WALL,
        )
        return
    rng = Random(seed)
    dz = height / rows
    for i in range(rows):
        x = -width / 2
        while x < width / 2 - 0.01:
            w = min(width / 2 - x, (1.16 if i % 2 and x == -width / 2 else 2.32))
            g.block(
                x + w / 2,
                -0.008,
                base + i * dz + 0.016,
                w - 0.023,
                0.024,
                dz - 0.024,
                tint(WALL, rng.uniform(0.963, 1.035)),
            )
            x += w


def window(g, x, z, w, h, nx=4, nz=4, y=0, door=False, vent=False):
    """Recess shadow, masonry reveal, stained wooden lights and leadwork."""
    if g.motion:
        g.panel(
            [(x - w / 2, z), (x + w / 2, z), (x + w / 2, z + h), (x - w / 2, z + h)],
            y - 0.1,
            WOOD if door else GLASS,
        )
        if not vent:
            g.block(x, y - 0.13, z, 0.08, 0.065, h, WOOD)
            g.block(x, y - 0.13, z + h * 0.75, w, 0.065, 0.08, WOOD)
        return
    g.block(x, y - 0.027, z - 0.06, w + 0.15, 0.105, h + 0.12, JOINT)
    g.block(x, y - 0.08, z, w, 0.048, h, EDGE)
    g.block(x, y - 0.112, z + 0.055, w - 0.12, 0.025, h - 0.11, GLASS if not door else WOOD)
    if door:
        g.block(x, y - 0.135, z + h * 0.76, w - 0.12, 0.025, h * 0.22, GLASS)
        for side in (-1, 1):
            for t in (0.095, 0.435):
                g.block(x + side * w * 0.24, y - 0.154, z + t * h, w * 0.38, 0.022, 0.27 * h, OXIDE)
                g.block(
                    x + side * w * 0.24,
                    y - 0.17,
                    z + t * h + 0.065,
                    w * 0.38 - 0.12,
                    0.022,
                    0.27 * h - 0.13,
                    WOOD,
                )
            g.block(x + side * 0.13, y - 0.218, z + h * 0.38, 0.052, 0.08, 0.37, GOLD)
    for i in range(nx + 1):
        g.block(x + (i / nx - 0.5) * w, y - 0.14, z, 0.074 if i % 2 == 0 else 0.039, 0.071, h, WOOD)
    for j in range(nz + 1):
        g.block(
            x, y - 0.139, z + h * j / nz - 0.023, w, 0.067, 0.072 if j in (0, nz, nz - 1) else 0.04, WOOD
        )
    if not vent:
        g.block(x, y - 0.087, z - 0.115, w + 0.26, 0.24, 0.11, STONE)
        if not door:
            g.block(x - w * 0.375, y - 0.131, z + h * 0.77, w * 0.21, 0.012, h * 0.18, "66757a")


def oculus(g, x, z, r, y=0, octagon=False, half=False):
    n = 8 if octagon else (14 if half else 28)
    phi = pi / 8 if octagon else 0

    def path(rad, offset):
        return [
            (
                x + r * rad * cos(phi + i * pi * (1 if half else 2) / n),
                y - offset,
                z + r * rad * sin(phi + i * pi * (1 if half else 2) / n),
            )
            for i in range(n + 1)
        ]

    g.face(path(0.985, 0.065)[: n + int(half)], GLASS)
    if g.motion:
        return
    for rad, offset, width, col in [
        (1.115, 0.06, 0.17, STONE),
        (1, 0.1, 0.105, EDGE),
        (0.945, 0.123, 0.053, WOOD),
        (0.36, 0.125, 0.07, EDGE),
    ]:
        g.path(path(rad, offset), width * r, col)
    for i in range(5 if half else 8):
        t = pi * i / 4
        g.beam(
            (x + 0.36 * r * cos(t), y - 0.125, z + 0.36 * r * sin(t)),
            (x + 0.96 * r * cos(t), y - 0.125, z + 0.96 * r * sin(t)),
            0.048 * r,
            WOOD,
        )
    if half:
        g.block(x, y - 0.132, z - 0.06, r * 2.2, 0.15, 0.12, WOOD)
    else:
        g.block(x, y - 0.148, z - 0.35 * r, 0.075, 0.07, 0.7 * r, EDGE)


def bracket(g, x, y, z, scale=1):
    """Stacked corbels under a projecting red beam."""
    if g.motion:
        g.block(x, y - 0.16, z, 0.7, 0.68, 0.58, OXIDE)
        return
    s = scale
    for i in range(3):
        w = (0.34 + 0.23 * i) * s
        g.block(x, y - i * 0.075 * s, z + i * 0.178 * s, w, (0.39 + i * 0.12) * s, 0.16 * s, BRICK)
        g.block(
            x,
            y - i * 0.075 * s,
            z + (0.126 + i * 0.178) * s,
            w + 0.025,
            (0.405 + i * 0.12) * s,
            0.038 * s,
            IVORY,
        )
        g.block(x, y - (0.203 + i * 0.135) * s, z + i * 0.178 * s, w * 0.57, 0.035, 0.115 * s, OXIDE)
    g.block(x, y - 0.18 * s, z + 0.523 * s, 1.16 * s, 0.82 * s, 0.12 * s, OXIDE)


def frieze(g, x, y, z, span, color=JADE):
    g.block(x, y, z, span, 0.28, 0.55, color)
    if g.motion:
        return
    for h in (0, 0.51):
        g.block(x, y - 0.16, z + h, span, 0.095, 0.045, GOLD)
    g.block(x, y - 0.155, z + 0.114, span * 0.65, 0.05, 0.31, BLUE)
    g.block(x, y - 0.19, z + 0.173, span * 0.54, 0.045, 0.18, MINT)
    for t in [-1, 1]:
        g.rod(
            (x + t * span * 0.38, y - 0.15, z + 0.27),
            (x + t * span * 0.38, y - 0.22, z + 0.27),
            0.108,
            GOLD,
            sides=4,
        )


def stairs(g, width, y, height, steps, length, x=0):
    for j in range(steps):
        z = height * (j + 1) / steps
        d = length * (steps - j) / steps
        g.block(x, y - d / 2, 0, width, d, z, BASE)
        g.block(x, y - d + 0.085, z - 0.052, width + 0.04, 0.225, 0.055, CARVE)
    for side in [-1, 1]:
        u = x + side * (width / 2 + 0.115)
        g.beam((u, y - length, 0.112), (u, y, height + 0.55), 0.29, CARVE, 0.29)
        g.block(u, y, height, 0.35, 0.35, 0.79, CARVE)
        g.block(u, y, height + 0.7, 0.42, 0.42, 0.135, IVORY)
        for j in range(1, steps):
            h = (height + 0.5) * j / steps
            g.block(u, y - length + (j + 0.5) * length / steps, 0, 0.24, length / steps + 0.01, h, CARVE)


def rail(g, x, y, z, width, count):
    if g.motion:
        g.block(x, y, z, width, 0.16, 0.76, CARVE)
        return
    for j in range(count + 1):
        u = x - width / 2 + j * width / count
        g.block(u, y, z, 0.19, 0.23, 0.97, CARVE)
        g.block(u, y, z + 0.91, 0.23, 0.28, 0.12, IVORY)
        if j == count:
            continue
        w = width / count
        g.block(u + w / 2, y, z, w, 0.15, 0.23, BASE)
        g.block(u + w / 2, y, z + 0.7, w, 0.205, 0.13, CARVE)
        g.block(u + w / 2, y, z + 0.805, w, 0.21, 0.045, IVORY)
        for sign in (-1, 1):
            g.beam(
                (u + 0.16, y, z + (0.47 + 0.24 * sign)),
                (u + w - 0.16, y, z + (0.47 - 0.24 * sign)),
                0.087,
                CARVE,
            )
