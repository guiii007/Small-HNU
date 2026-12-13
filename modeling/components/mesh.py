"""Small, flat-shaded building blocks. +Z up, façades look toward -Y."""

from contextlib import contextmanager
from functools import lru_cache
from math import cos, pi, sin
from mathutils import Matrix, Vector
import bpy
import numpy as np


@lru_cache(None)
def rgb(color):
    if not isinstance(color, str):
        return color
    return tuple(int(color[i : i + 2], 16) for i in (0, 2, 4))


def tint(color, amount):
    return tuple(min(255, max(0, round(v * amount))) for v in rgb(color))


def mix(a, b, t):
    return tuple(round(x * (1 - t) + y * t) for x, y in zip(rgb(a), rgb(b)))


@lru_cache(None)
def paint(finish):
    mat = bpy.data.materials.new(finish)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    shader = nodes.get("Principled BSDF")
    attr = nodes.new("ShaderNodeVertexColor")
    attr.layer_name = "Pigment"
    attr.location = -480, 300
    mat.node_tree.links.new(attr.outputs[0], shader.inputs["Base Color"])
    shader.inputs["Roughness"].default_value = {"Glaze": 0.49, "Glass": 0.32, "Foliage": 0.93}.get(
        finish, 0.82
    )
    shader.inputs["Specular IOR Level"].default_value = 0.25 if finish == "Glaze" else 0.12
    return mat


class Batch:
    """One mesh per editable assembly, not one object per roof tile."""

    def __init__(self):
        self.verts, self.faces, self.colors = [], [], []

    def finish(self, name, collection, material):
        data = bpy.data.meshes.new(name)
        data.from_pydata(self.verts, [], self.faces)
        attr = data.color_attributes.new(name="Pigment", type="BYTE_COLOR", domain="CORNER")
        sizes = np.fromiter(map(len, self.faces), dtype=np.int32)
        rgba = np.ones((sizes.sum(), 4), dtype=np.float32)
        rgba[:, :3] = np.repeat(np.array(self.colors, dtype=np.float32) / 255, sizes, axis=0)
        attr.data.foreach_set("color_srgb", rgba.ravel())
        data.color_attributes.active_color_index = 0
        data.materials.append(paint(material))
        data.update()
        obj = bpy.data.objects.new(name, data)
        collection.objects.link(obj)
        return obj


class Studio:
    motion = False

    def __init__(self):
        self.batches = {}
        self.matrix = Matrix.Identity(4)
        self.select("Auditorium", "Plinth")

    def select(self, collection, name, material="Lime"):
        self.group = collection
        self.batch = self.batches.setdefault((collection, name, material), Batch())

    def part(self, name, material="Lime"):
        self.select(self.group, name, material)

    @contextmanager
    def frame(self, position, angle=0):
        before = self.matrix
        self.matrix = before @ Matrix.Translation(position) @ Matrix.Rotation(angle, 4, "Z")
        try:
            yield
        finally:
            self.matrix = before

    def finish(self):
        collections = {}
        for (group, name, material), batch in self.batches.items():
            if not batch.faces:
                continue
            if group not in collections:
                col = bpy.data.collections.new(group)
                bpy.context.scene.collection.children.link(col)
                collections[group] = col
            batch.finish(name, collections[group], material)
        self.batches.clear()
        return collections

    def mesh(self, points, faces, color):
        b = self.batch
        n = len(b.verts)
        b.verts.extend(tuple(self.matrix @ Vector(p)) for p in points)
        b.faces.extend(tuple(n + j for j in f) for f in faces)
        if isinstance(color, list):
            b.colors.extend(rgb(c) for c in color)
        else:
            b.colors.extend([rgb(color)] * len(faces))

    def face(self, points, color):
        self.mesh(points, [tuple(range(len(points)))], color)

    def block(self, x, y, z, w, d, h, color):
        """Centre x/y, bottom z."""
        a, b = w / 2, d / 2
        ring = [(x - a, y - b), (x + a, y - b), (x + a, y + b), (x - a, y + b)]
        self.mesh([(u, v, t) for t in (z, z + h) for u, v in ring], BOX, color)

    def beam(self, a, b, width, color, height=None):
        axis = Vector(b) - Vector(a)
        u = Vector((-axis.y, axis.x, 0)).normalized() if axis.xy.length > 1e-6 else Vector((1, 0, 0))
        v = axis.cross(u).normalized() * ((height or width) / 2)
        u *= width / 2
        self.mesh(
            [Vector(p) + offset for p in (a, b) for offset in (-u - v, u - v, u + v, -u + v)], BOX, color
        )

    def rod(self, a, b, radius, color, end=None, sides=8, caps=True):
        axis = Vector(b) - Vector(a)
        u = Vector((-axis.y, axis.x, 0)).normalized() if axis.xy.length > 1e-6 else Vector((1, 0, 0))
        v = axis.cross(u).normalized()
        ring = [u * cos(t) + v * sin(t) for t in angles(sides)]
        faces = walls(sides)
        if caps:
            faces = faces + [tuple(reversed(range(sides))), tuple(range(sides, 2 * sides))]
        self.mesh(
            [
                Vector(p) + r * t
                for p, r in [(a, radius), (b, radius if end is None else end)]
                for t in ring
            ],
            faces,
            color,
        )

    def column(self, x, y, z, r, h, color, top=None, sides=12):
        self.rod((x, y, z), (x, y, z + h), r, color, top, sides)

    def path(self, points, width, color, height=None):
        for a, b in zip(points, points[1:]):
            self.beam(a, b, width, color, height)

    def panel(self, polygon, y, color):
        """Polygon in x,z, counter-clockwise as seen from outside."""
        self.face([(x, y, z) for x, z in polygon], color)


BOX = [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]


@lru_cache(None)
def angles(n):
    return tuple(i * 2 * pi / n for i in range(n))


@lru_cache(None)
def walls(n):
    return [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
