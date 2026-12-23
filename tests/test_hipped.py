"""Run with python -m unittest discover -s tests, no Blender installation needed."""

import unittest
from math import isclose
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "modeling"))

from components.hipped import area, centre, edges, facets, offset, seams, strips, value


def reference_distance(rings, x, y):
    return min(
        max(min(a, b) - x, x - max(a, b), min(c, d) - y, y - max(c, d), 0)
        for ring in rings
        for (a, c), (b, d) in edges(ring)
    )


class Hips(unittest.TestCase):
    def verify(self, rings):
        patches = list(facets(rings))
        self.assertTrue(all(area(poly) > 0 for poly, p in patches))
        self.assertAlmostEqual(sum(area(poly) for poly, p in patches), sum(map(area, rings)), places=5)
        for poly, p in patches:
            for point in [*poly, centre(poly)]:
                self.assertAlmostEqual(reference_distance(rings, *point), value(p, point))
        for along in (True, False):
            for a, b, p in strips(patches, 0.273, along):
                for t in [0, 0.5, 1]:
                    pt = tuple(u + (v - u) * t for u, v in zip(a, b))
                    self.assertAlmostEqual(value(p, pt), reference_distance(rings, *pt))
        return list(seams(patches))

    def test_box(self):
        lines = self.verify([[(0, 0), (22, 0), (22, 6), (0, 6)]])
        self.assertTrue(any(isclose(value(p, a), 3) and isclose(value(p, b), 3) for a, b, p, _ in lines))
        self.assertFalse(any(valley for *_, valley in lines))

    def test_open_wells_and_stair(self):
        outer = [
            (0, 0),
            (43, 0),
            (43, 9),
            (45, 9),
            (45, 14),
            (49, 14),
            (49, 18),
            (45, 18),
            (45, 23),
            (43, 23),
            (43, 32),
            (0, 32),
        ]
        wells = [[(x, 12), (x, 20), (x + 14, 20), (x + 14, 12)] for x in (5, 24)]
        lines = self.verify([offset(r, 0.55) for r in [outer, *wells]])
        self.assertGreaterEqual(sum(valley for *_, valley in lines), 8)

    def test_non_orthogonal_edge(self):
        with self.assertRaisesRegex(ValueError, "orthogonal"):
            offset([(0, 0), (4, 0), (4, 4), (0, 1)], 0.64)


if __name__ == "__main__":
    unittest.main()
