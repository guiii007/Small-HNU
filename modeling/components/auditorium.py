"""Hunan University auditorium. Local -Y is the west entrance.
The annotated sources are in references/buildings/auditorium.
"""

from math import cos, pi, sin
from .walls import ashlar, bracket, frieze, oculus, rail, stairs, window
from .roofs import roofs
from .paint import (
    BASE,
    BRICK,
    CARVE,
    EDGE,
    GOLD,
    IVORY,
    JADE,
    JOINT,
    OXIDE,
    PIPE,
    RED,
    STONE,
    WALL,
    WOOD,
)

END_W = 28.32
END_Y = 23.12
SIDE_X = 11.76
BAY = 3.22
DECK = 0.93


def masses(g):
    g.part("01 · Buff masonry")
    g.block(0, 0, 0, SIDE_X * 2, 29.44, 11.14, WALL)
    for sign in [-1, 1]:
        g.block(0, sign * (END_Y - 4.24), 0, END_W, 8.48, 11.16, JOINT)
        g.block(0, sign * (END_Y - 4.24), 0, END_W + 0.19, 8.58, 0.58, BASE)
        g.block(0, sign * (END_Y - 4.24), 0.58, END_W + 0.24, 8.68, 0.125, CARVE)
        with g.frame((0, sign * END_Y, 0), 0 if sign < 0 else pi):
            ashlar(g, END_W, 0.715, 10.49, 11)
            for s in [-1, 1]:
                with g.frame((s * END_W / 2, 4.24, 0), s * pi / 2):
                    ashlar(g, 8.48, 0.715, 10.49, 11)
                    for x in (-3.15, -1.06, 1.06, 3.15):
                        window(g, x, 9.32, 1.26, 0.57, 3, 1, vent=True)
                    g.rod((0, -0.02, 5.15), (0, -0.13, 5.15), 1.69, STONE, sides=32)
                    g.rod((0, -0.13, 5.15), (0, -0.15, 5.15), 1.54, WALL, sides=32)
                    oculus(g, 0, 5.15, 0.89, -0.14)
                    for x in (-4.02, 4.02):
                        g.block(x, -0.05, 0.7, 0.42, 0.16, 9.4, STONE)
                    g.block(0, -0.12, 10.27, 8.5, 0.28, 0.39, JADE)
                    for i in [-1, 0, 1]:
                        frieze(g, i * 2.8, -0.19, 10.14, 2.8)
                    for x in (-3.99, -1.4, 1.4, 3.99):
                        bracket(g, x, -0.34, 10.37)
                with g.frame((s * 13, 8.48, 0), pi):
                    ashlar(g, 2.32, 0.71, 10.5, 11)
    g.part("02 · Clerestory")
    g.block(0, 0, 11.07, 18.02, 39.06, 5.07, IVORY)
    g.block(0, 0, 11.01, 23.88, 29.48, 0.23, OXIDE)
    for sign in [-1, 1]:
        g.block(0, sign * 18.91, 11.01, 28.6, 8.74, 0.2, OXIDE)
        g.block(0, sign * 18.86, 11.16, 25.6, 5.36, 0.74, WOOD)
    for side in [-1, 1]:
        with g.frame((side * 9.01, 0, 0), side * pi / 2):
            for i in range(-5, 6):
                oculus(g, 2.96 * i, 14.03, 0.737, half=True)
            for i in range(-6, 6):
                x = 2.96 * (i + 0.5)
                g.block(x, -0.05, 13.8, 0.23, 0.16, 1.75, OXIDE)
                bracket(g, x, -0.27, 14.82, 0.88)
                frieze(g, x, -0.16, 15.3, 2.96)
        with g.frame((0, side * 19.53, 0), 0 if side < 0 else pi):
            for i in range(-2, 3):
                oculus(g, i * 3.12, 14.04, 0.76, half=True)
            for i in range(-3, 3):
                bracket(g, (i + 0.5) * 3.12, -0.27, 14.84)
            g.block(0, -0.08, 15.42, 18.22, 0.26, 0.28, OXIDE)
            for x in (-7.8, -4.68, -1.56, 1.56, 4.68, 7.8):
                g.beam((x, -0.31, 15.08), (x, -2.42, 15.59), 0.2, BRICK, 0.24)


def portal(g):
    g.part("07 · West | stone steps")
    with g.frame((0, -END_Y, 0)):
        g.block(0, -1.98, 0, 18.72, 4.05, DECK, BASE)
        g.block(0, -2, DECK - 0.11, 18.8, 4.11, 0.12, CARVE)
        stairs(g, 18.3, -4, DECK, 6, 2.22)
        for i in [-1, 1]:
            g.block(9.24 * i, -2, DECK, 0.26, 3.92, 0.38, CARVE)
            for j in range(2):
                oculus(g, i * 11.65, 3.17 + j * 3.6, 0.975, octagon=True)
            for k in range(4):
                window(g, i * (3.91 + k * 2.55), 9.41, 1.31, 0.54, 3, 1, vent=True)
            g.block(i * 13.86, -0.04, 0.71, 0.38, 0.17, 9.74, STONE)
            g.block(i * 2.13, -0.09, 8.53, 0.19, 0.24, 4.9, STONE)
            for k in range(3):
                frieze(g, i * (4.46 + 3.72 * k), -0.19, 10.29, 3.72)
            for x in (2.85, 6.32, 10.16, 13.7):
                bracket(g, i * x, -0.34, 10.42)
            g.block(i * 8.02, -0.22, 7.69, 0.12, 0.15, 2.78, PIPE)
        g.part("08 · West | roundel & arches")
        g.block(0, 1.63, 10.83, 4.75, 3.84, 2.87, STONE)
        g.block(0, -0.215, 9.01, 4.67, 0.31, 4.55, STONE)
        oculus(g, 0, 10.64, 1.08, -0.37)
        window(g, 0, 2.17, 1.98, 2.01, 5, 4)
        for side in (-1, 1):
            u = 5.7 * side
            # Shaded architrave around the inner wooden doors.
            arc = [(u + 1.72 * cos(i * pi / 16), 3.5 + 1.72 * sin(i * pi / 16)) for i in range(17)]
            g.panel([(u - 1.72, DECK), (u + 1.72, DECK), *arc], -0.067, EDGE)
            g.path(
                [(u + 1.72, -0.14, DECK)] + [(x, -0.14, z) for x, z in arc] + [(u - 1.72, -0.14, DECK)],
                0.205,
                STONE,
            )
            window(g, u, DECK + 0.025, 2.03, 3.29, 2, 1, -0.08, door=True)
            g.block(u, -0.24, 4.65, 0.69, 0.12, 0.285, JADE)
            for j in (-1, 0, 1):
                g.block(u + 0.15 * j, -0.312, 4.73, 0.075, 0.035, 0.089, GOLD)
        g.part("09 · West | vermilion portico")
        g.block(0, -1.66, 6.28, 17.35, 3.45, 0.17, WOOD)
        for i in range(-15, 16):
            g.block(0.55 * i, -1.69, 6.2, 0.092, 3.25, 0.105, BRICK)
        for sign in [-1, 1]:
            g.block(sign * 8.57, -1.69, 5.85, 0.42, 3.34, 0.36, OXIDE)
            g.block(sign * 8.57, -1.69, 5.93, 0.44, 3.35, 0.048, GOLD)
            for x in [2.62, 6.3, 9.61, 13.33]:
                g.beam((sign * x, -0.21, 10.71), (sign * x, -1.37, 11.16), 0.146, OXIDE)
            for x in [11.65, 13.62]:
                g.block(sign * x, -0.082, 8.26, 1.17, 0.091, 0.079, STONE)
        for i in [-1.5, -0.5, 0.5, 1.5]:
            x = 5.72 * i
            y = -3.18
            g.column(x, y, DECK, 0.5, 0.12, BASE, sides=16)
            g.column(x, y, DECK + 0.12, 0.433, 0.13, CARVE, 0.37, 16)
            g.column(x, y, DECK + 0.25, 0.362, 4.58, RED, 0.31, 20)
            for z, radius, height, color in [
                (1.18, 0.37, 0.093, OXIDE),
                (5.46, 0.35, 0.085, GOLD),
                (5.545, 0.39, 0.158, OXIDE),
                (5.7, 0.43, 0.07, GOLD),
            ]:
                g.column(x, y, z, radius, height, color, sides=16)
            g.block(x, y + 1.34, 5.68, 0.36, 3.45, 0.37, OXIDE)
            bracket(g, x, y, 5.56, 1.22)
            for sign in [-1, 1]:
                g.beam((x + sign * 0.13, y, 5.08), (x + sign * 1.12, y, 5.75), 0.16, BRICK, 0.19)
                g.beam((x + sign * 0.19, y - 0.09, 5.11), (x + sign * 1.12, y - 0.09, 5.785), 0.07, GOLD)
        for x in (-5.72, 0, 5.72):
            frieze(g, x, -3.18, 5.68, 5.72, OXIDE)
            g.block(x, -3.14, 6.2, 5.76, 0.45, 0.14, BRICK)
        for side in [-1, 1]:
            g.block(side * 2.35, -0.388, 9.1, 0.14, 0.132, 4.29, IVORY)
            g.block(side * 1.99, -0.43, 12.26, 0.19, 0.14, 0.8, OXIDE)
            g.beam((side * 1.91, -0.43, 12.27), (side * 2.43, -0.47, 13.12), 0.11, GOLD)
        for x in (-2, 0, 2):
            bracket(g, x, -0.49, 12.96)
        frieze(g, 0, -0.51, 13.41, 4.78)


def east(g):
    g.part("10 · East | raised terrace")
    with g.frame((0, END_Y, 0), pi):
        g.block(0, -1.48, 0, 18.85, 3.14, 6.39, WALL)
        with g.frame((0, -3.05, 0)):
            g.block(0, -1.56, 0, 19.18, 3.26, 1.24, BASE)
            g.block(0, -1.62, 1.21, 19.35, 3.3, 0.12, CARVE)
            ashlar(g, 18.85, 1.33, 4.9, 5)
            for i in range(-2, 3):
                window(g, i * 1.44, 2.22, 0.82, 2.84, 2, 5)
            for k in (-1, 1):
                oculus(g, k * 6.84, 3.78, 0.96, octagon=True)
                stairs(g, 3.32, -3.19, 1.33, 8, 2.62, k * 6.88)
                rail(g, k * 9.02, -3, 1.33, 0.96, 1)
            rail(g, 0, -3, 1.33, 9.5, 6)
            frieze(g, 0, -0.14, 5.57, 18.93)
        for k in (-1, 1):
            for z in (3.2, 6.8):
                oculus(g, 12.51 * k, z, 0.78, octagon=True)
            window(g, k * 10.65, 0.14, 1.51, 2.75, 2, 1, door=True)
        for i in range(-4, 5):
            window(g, i * 2.96, 9.34, 1.29, 0.56, 3, 1, vent=True)
            frieze(g, i * 2.96, -0.16, 10.23, 2.96)
            bracket(g, i * 2.96, -0.31, 10.52)


def sides(g):
    for s in [-1, 1]:
        g.part("11 · Long walls | nine bays")
        with g.frame((s * SIDE_X, 0, 0), s * pi / 2):
            g.block(0, -0.185, 0, 29.07, 0.44, 0.66, BASE)
            g.block(0, -0.213, 0.62, 29.1, 0.53, 0.13, CARVE)
            for i in range(-4, 5):
                x = BAY * i
                g.part("11 · Long walls | nine bays")
                g.block(x, -0.132, 4.34, BAY, 0.28, 0.96, STONE)
                window(g, x, 5.43, 2.15, 2.45, 6, 5)
                window(g, x, 9.06, 1.05, 0.55, 3, 1, vent=True)
                frieze(g, x, -0.28, 10.08, BAY)
                if abs(i) == 2:
                    g.part("12 · Side entries | canopies")
                    window(g, x, 0.66, 1.85, 3.68, 2, 1, -0.14, door=True)
                    g.block(x, -0.92, 4.32, 2.54, 1.88, 0.78, CARVE)
                    g.block(x, -0.97, 5.04, 2.65, 1.97, 0.15, IVORY)
                    g.block(x, -0.97, 4.42, 2.6, 1.94, 0.11, BASE)
                    g.rod((x, -1.79, 4.8), (x, -1.9, 4.8), 0.17, GOLD)
                    for side in [-1, 1]:
                        g.block(x + 0.89 * side, -1.895, 4.6, 0.43, 0.095, 0.37, STONE)
                        g.block(x + 0.89 * side, -1.971, 4.66, 0.29, 0.08, 0.21, BASE)
                    g.block(x, -0.98, 0, 3.08, 1.96, 0.67, CARVE)
                    stairs(g, 2.98, -1.88, 0.67, 4, 1.41, x)
                else:
                    window(g, x, 1.55, 2.15, 2.55, 6, 5)
            g.part("13 · Pilasters & drainage")
            for i in range(-5, 5):
                x = BAY * (i + 0.5)
                g.column(x, -0.19, 0.63, 0.42, 9.72, STONE, 0.356, 14)
                g.column(x, -0.19, 10.14, 0.47, 0.22, CARVE)
                bracket(g, x, -0.59, 10.24, 1.18)
                if i in [-5, -3, 0, 2, 4]:
                    g.column(x, -0.68, 0.15, 0.071, 10.52, PIPE, sides=7)
                    g.beam((x, -0.68, 10.67), (x, -1.41, 11.34), 0.136, PIPE)
                    for h in [1.05, 5.26, 9.52]:
                        g.column(x, -0.68, h, 0.092, 0.12, JADE)
            g.part("14 · Side balustrades")
            rail(g, 0, -1.02, 0.65, 8.64, 7)
            for k in (-1, 1):
                rail(g, k * 11.22, -1.02, 0.18, 5.83, 4)


def auditorium(g):
    g.select("Auditorium", "01 · Buff masonry")
    masses(g)
    portal(g)
    east(g)
    sides(g)
    roofs(g)
