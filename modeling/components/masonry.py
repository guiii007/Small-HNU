"""Shared recessed masonry, wooden joinery and short raised inscriptions."""

from functools import lru_cache
from itertools import pairwise
from math import cos, sin
from pathlib import Path
from random import Random

import bpy

from .mesh import BOX, angles, mix, tint, walls
from .paint import GLASS


@lru_cache(None)
def glyphs(text):
    # Load only while baking: saved scenes contain editable coloured meshes.
    font = bpy.data.fonts.load(str(Path(__file__).resolve().parents[1] / "fonts" / "signs.otf"))
    curve = bpy.data.curves.new("Lettering", type="FONT")
    curve.font = font
    curve.body = text
    curve.align_x = curve.align_y = "CENTER"
    curve.resolution_u = 3
    obj = bpy.data.objects.new("Typeset", curve)
    bpy.context.scene.collection.objects.link(obj)
    bpy.context.view_layer.update()
    mesh = obj.to_mesh()
    mesh.calc_loop_triangles()
    xs = [v.co.x for v in mesh.vertices]
    ys = [v.co.y for v in mesh.vertices]
    x0, y0 = min(xs), min(ys)
    dx, dy = max(xs) - x0, max(ys) - y0
    points = [((x - x0) / dx - 0.5, (y - y0) / dy - 0.5) for x, y in zip(xs, ys)]
    faces = [tuple(tri.vertices) for tri in mesh.loop_triangles]
    obj.to_mesh_clear()
    bpy.data.objects.remove(obj, do_unlink=True)
    bpy.data.curves.remove(curve)
    bpy.data.fonts.remove(font)
    if len(faces) < 22 * len(text):
        raise ValueError("Missing sign character: " + text)
    return points, faces


def letters(g, text, x, y, z, w, h, color):
    if g.motion:
        return
    points, faces = glyphs(text)
    g.mesh([(x + u * w, y, z + v * h) for u, v in points], faces, color)


def wall(g, width, bottom, top, holes, color, seed, depth=0.32, grain=True):
    """The origin is the middle of the outer face. Openings are (x, sill, w, h)."""
    rng = Random(seed)
    levels = sorted({bottom, top, *(z for _, b, _, h in holes for z in [b, b + h])})
    if levels[0] < bottom - 1e-5 or levels[-1] > top + 1e-5:
        raise ValueError("Opening exceeds wall height")
    g.part("Brick piers and spandrels")
    for z, t in pairwise(levels):
        if t - z < 0.001:
            continue
        windows = sorted((x - w / 2, x + w / 2) for x, b, w, h in holes if b < (t + z) / 2 < b + h)
        start = -width / 2
        for end, following in [*windows, (width / 2, width / 2)]:
            if end - start < -0.001:
                raise ValueError("Overlapping openings")
            if end - start > 0.002:
                # Return faces at the perimeter would be coplanar with the adjacent
                # wall. Only form the reveals beside actual openings.
                sides = list(BOX[:3]) + [BOX[4]]
                if end < width / 2 - 0.001:
                    sides.append(BOX[3])
                if start > -width / 2 + 0.001:
                    sides.append(BOX[5])
                g.mesh(
                    [
                        (x, y, v)
                        for v in [z, t]
                        for x, y in [(start, 0), (end, 0), (end, depth), (start, depth)]
                    ],
                    sides,
                    color,
                )
                if grain and not g.motion:
                    courses(g, rng, start, end, z, t, color)
            start = following


def courses(g, rng, a, b, z, t, col):
    """Coarse mortar joints, headers and alternating stretches of cooler fired brick."""
    rows = max(1, round((t - z) / 0.121))

    def mark(u, v, w, h, tone, offset):
        g.panel([(u, v), (u + w, v), (u + w, v + h), (u, v + h)], offset, tone)

    for i in range(rows):
        y = z + (t - z) * i / rows
        h = (t - z) / rows
        if h < 0.045:
            continue
        mark(a, y, b - a, 0.009, tint(col, 0.79), -0.003)
        x = a + (0.149 if i % 2 else 0)
        while x + 0.12 < b:
            p = rng.random()
            w = min(0.283, b - x - 0.003)
            if p < 0.225:
                base = mix(col, "d3986a", 0.22) if p < 0.025 else col
                mark(x, y + 0.011, w, h - 0.019, tint(base, rng.uniform(0.78, 1.18)), -0.005)
            elif p < 0.3:
                mark(x, y + 0.011, 0.009, h - 0.011, tint(col, 0.8), -0.004)
            x += 0.296


def casement(
    g, x, z, w, h, color, divisions=3, rows=4, light=0.26, opened=False, trim=None, glazing=GLASS
):
    """Several wooden lights inset into a single deep reveal."""
    g.part("Red casements")
    frame = trim or tint(color, 1.31)
    g.block(x, 0.182, z, w + 0.016, 0.076, h, tint(color, 0.61))
    g.block(x, 0.123, z + 0.05, w - 0.1, 0.048, h - 0.1, glazing)
    pitch = w / divisions
    cross = z + h * (1 - light)
    for j in range(divisions + 1):
        if g.motion and (j == 0 or j == divisions):
            continue
        g.block(x - w / 2 + j * pitch, 0.078, z, 0.085, 0.09, h, color)
    if light:
        g.block(x, 0.071, cross - 0.044, w, 0.088, 0.11, color)
    if g.motion:
        return
    for v in [z, z + h - 0.073]:
        g.block(x, 0.065, v, w, 0.115, 0.073, color)
    g.part("Muntins and hinges")
    for j in range(divisions):
        centre = x - w / 2 + (j + 0.5) * pitch
        g.block(centre, 0.079, z + 0.025, 0.029, 0.055, h - 0.05, frame)
        if divisions > 1:
            g.block(centre - pitch / 2, 0.022, z + 0.053, 0.028, 0.029, h - 0.106, frame)
    if light > 0.18:
        g.block(x, 0.072, cross + 0.5 * light * h, w - 0.056, 0.046, 0.034, frame)
    for j in range(1, rows):
        g.block(x, 0.074, z + (cross - z) * j / rows, w - 0.071, 0.056, 0.029, frame)
    if opened:
        with g.frame((x - w / 2 + 0.021, 0.028, z + 0.044), -0.98):
            for u in [0, pitch / 2, pitch]:
                g.block(u, 0, 0, 0.043, 0.058, cross - z - 0.085, color)
            for j in range(rows + 1):
                g.block(pitch / 2, 0, j * (cross - z - 0.111) / rows, pitch, 0.061, 0.038, frame)


def ring(g, x, y, z, outer, inner, d, color, n=32):
    """An annular masonry or timber moulding in a vertical plane, facing -Y."""
    if g.motion:
        n = 16
    ts = angles(n)
    points = [
        (x + r * cos(t), p, z + r * sin(t))
        for p, r in [(y, outer), (y, inner), (y + d, inner), (y + d, outer)]
        for t in ts
    ]
    faces = []
    for k in range(4):
        for i in range(n):
            j = (i + 1) % n
            a, b = k * n, ((k + 1) % 4) * n
            faces.append((a + i, a + j, b + j, b + i))
    g.mesh(points, faces, color)


def panel_door(g, z, w, h, color):
    g.part("Double leaf doors")
    g.block(0, 0.156, z, w + 0.018, 0.133, h, tint(color, 0.58))
    for s in [-1, 1]:
        x = w * s * 0.244
        g.block(x, 0.054, z + 0.01, w * 0.474, 0.116, h - 0.028, color)
        if not g.motion:
            for i in range(3):
                v = z + 0.108 + i * (h - 0.095) / 3
                g.block(x, -0.015, v, w * 0.398, 0.051, (h - 0.095) / 3 - 0.135, tint(color, 0.69))
                g.block(x, -0.047, v + 0.04, w * 0.366, 0.04, (h - 0.095) / 3 - 0.212, tint(color, 1.12))
            g.rod((s * 0.094, -0.093, z + 0.933), (s * 0.094, -0.093, z + 1.093), 0.028, "cb9950")
            g.block(s * (w * 0.491), 0.013, z, 0.054, 0.155, h, tint(color, 0.83))
    g.block(0, -0.005, z + h - 0.04, w + 0.044, 0.184, 0.066, tint(color, 0.74))


def lathe(g, x, y, profile, color, n=16):
    """Stack radii from bottom to top for low-poly turned stone or lantern bodies."""
    if g.motion:
        n = min(n, 8)
    pts = [(x + r * cos(t), y + r * sin(t), z) for z, r in profile for t in angles(n)]
    faces = [tuple(i + j * n for i in f) for j in range(len(profile) - 1) for f in walls(n)]
    faces.extend([tuple(reversed(range(n))), tuple(range(len(pts) - n, len(pts)))])
    g.mesh(pts, faces, color)
