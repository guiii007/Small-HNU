"""Low-cost motion mesh, generated from exactly the same placements and cameras."""

from .mesh import Batch, Studio


class MotionStudio(Studio):
    motion = True

    def select(self, collection, name, material="Lime"):
        self.group = collection
        self.assembly = name
        self.batch = self.batches.setdefault(("Motion", collection, "Lime"), Batch())

    def rod(self, a, b, radius, color, end=None, sides=8, caps=True):
        if self.assembly == "Tree trunks" and a[:2] != b[:2]:
            return
        if radius < 0.103:
            return
        super().rod(a, b, radius, color, end, min(sides, 6), caps)

    def mesh(self, points, faces, color):
        if self.assembly in ("Grass and fallen leaves", "Bikes"):
            return
        if (
            self.group in ("Garden", "Court", "Precinct", "Quad", "Yard", "Glen")
            and len(faces) == 1
            and len(points) <= 4
        ):
            return
        super().mesh(points, faces, color)
