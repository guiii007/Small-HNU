"""Equal-pitch hip roofs over orthogonal walls, including open courtyards.

A level set at distance d is the footprint inset by a square of radius d.
Over each wall-aligned cell the distance to a finite edge is a maximum
of at most two planes. Clipping their lower envelope gives straight hips
and valleys without overlapping wings or a dependency on geometry add-ons.
"""

from collections import defaultdict
from itertools import pairwise
from math import ceil, hypot
from random import Random

EPS = 1e-7


def edges(loop):
    return zip(loop, loop[1:] + loop[:1])


def area(loop):
    return sum(x * v - y * u for (x, y), (u, v) in edges(loop)) / 2


def offset(ring, amount):
    """Mitered eave. The outer ring runs CCW, holes CW, looking down from +Z."""
    normals = []
    for (x, y), (u, v) in edges(ring):
        dx, dy = u - x, v - y
        if (dx == 0) == (dy == 0):
            raise ValueError("Expected nonzero orthogonal wall")
        length = hypot(dx, dy)
        normals.append((amount * dy / length, -amount * dx / length))
    return [
        (
            round(x + normals[i - 1][0] + normals[i][0], 7),
            round(y + normals[i - 1][1] + normals[i][1], 7),
        )
        for i, (x, y) in enumerate(ring)
    ]


def value(plane, point):
    a, b, c = plane
    return a * point[0] + b * point[1] + c


def centre(poly):
    xs, ys = zip(*poly)
    return (sum(xs) / len(xs), sum(ys) / len(ys))


def split(poly, a, b):
    """Return convex parts on which a <= b, then a >= b. Ties go to the first."""
    heights = [value(a, p) - value(b, p) for p in poly]
    if max(heights) <= EPS:
        return poly, []
    if min(heights) >= -EPS:
        return [], poly
    left, right = [], []
    for i, (p, q) in enumerate(edges(poly)):
        x, y = heights[i], heights[(i + 1) % len(poly)]
        if x <= EPS:
            left.append(p)
        if x >= -EPS:
            right.append(p)
        if min(x, y) < -EPS and max(x, y) > EPS:
            hit = tuple(u + (v - u) * x / (x - y) for u, v in zip(p, q))
            left.append(hit)
            right.append(hit)
    return left, right


def nearest(poly, segments):
    cx, cy = centre(poly)
    candidates = set()
    for x, y, u, v in segments:
        planes = []
        if cx < x:
            planes.append((-1, 0, x))
        elif cx > u:
            planes.append((1, 0, -u))
        if cy < y:
            planes.append((0, -1, y))
        elif cy > v:
            planes.append((0, 1, -v))
        candidates.add(tuple(planes))

    # Process the nearest segments first to avoid needless subdivisions.
    def key(planes):
        return (max(value(p, (cx, cy)) for p in planes), len(planes), planes)

    pieces = [(poly, (0, 0, 1e8))]
    for option in sorted(candidates, key=key):
        revised = []
        for patch, old in pieces:
            if old in option:
                revised.append((patch, old))
                continue
            rest = patch
            preserved = []
            for p in option:
                prior, rest = split(rest, old, p)
                if not rest:
                    break
                if prior:
                    preserved.append((prior, old))
            if not rest:
                revised.append((patch, old))
                continue
            revised.extend(preserved)
            if len(option) == 1:
                revised.append((rest, option[0]))
            else:
                a, b = option
                lo, hi = split(rest, a, b)
                if lo:
                    revised.append((lo, b))
                if hi:
                    revised.append((hi, a))
        pieces = revised
    return pieces


def facets(rings):
    segments = [
        (min(x, u), min(y, v), max(x, u), max(y, v)) for r in rings for (x, y), (u, v) in edges(r)
    ]
    xs = sorted({x for r in rings for x, y in r})
    ys = sorted({y for r in rings for x, y in r})
    for l, r in pairwise(xs):
        for b, t in pairwise(ys):
            if sum(x >= r and y <= b and v >= t for x, y, u, v in segments if x == u) % 2:
                yield from nearest([(l, b), (r, b), (r, t), (l, t)], segments)


def seams(patches):
    """Pair collinear subintervals, including T-joints at different cell boundaries."""
    runs = defaultdict(list)
    for poly, plane in patches:
        middle = centre(poly)
        for (x, y), (u, v) in edges(poly):
            if hypot(u - x, v - y) < EPS:
                continue
            vertical = abs(x - u) < EPS
            m = None if vertical else round((v - y) / (u - x))
            k = round(x if vertical else y - m * x, 6)
            a, b = sorted([round(y if vertical else x, 6), round(v if vertical else u, 6)])
            if b > a:
                runs[m, k].append((a, b, plane, middle))
    for (m, k), lines in runs.items():

        def point(t, m=m, k=k):
            return (k, t) if m is None else (t, t * m + k)

        cuts = sorted({t for a, b, _, _ in lines for t in [a, b]})
        for a, b in pairwise(cuts):
            touching = [(p, c) for l, r, p, c in lines if l <= a and r >= b]
            if not touching:
                continue
            if len(touching) == 1:
                if abs(value(touching[0][0], point((a + b) / 2))) > 1e-5:
                    raise ValueError("Gap above eave")
                continue
            (p, c), (q, _) = touching
            if p == q:
                continue
            valley = value(p, c) > value(q, c)
            for t in [a, b]:
                if abs(value(p, point(t)) - value(q, point(t))) > 1e-5:
                    raise ValueError("Roof step")
            yield point(a), point(b), p, valley


def strips(patches, spacing, along):
    """Clip tile courses or rolls to the slope plane and merge across cell edges."""
    spans = defaultdict(list)
    for poly, plane in patches:
        axis = int(bool(plane[0]) == along)
        values = [pt[axis] for pt in poly]
        for j in range(ceil(min(values) / spacing - 0.5), ceil(max(values) / spacing - 0.5)):
            k = (j + 0.5) * spacing
            hits = []
            for p, q in edges(poly):
                a, b = p[axis], q[axis]
                if min(a, b) <= k < max(a, b):
                    hits.append(p[1 - axis] + (q[1 - axis] - p[1 - axis]) * (k - a) / (b - a))
            if hits:
                spans[plane, axis, k].append((min(hits), max(hits)))
    for (p, i, k), intervals in sorted(spans.items()):
        joined = []
        for a, b in sorted(intervals):
            if joined and joined[-1][1] + EPS >= a:
                joined[-1][1] = max(joined[-1][1], b)
            else:
                joined.append([a, b])
        for a, b in joined:
            if b - a < 0.042:
                continue
            yield ((a, k) if i else (k, a)), ((b, k) if i else (k, b)), p


def roof(
    g,
    walls,
    eave,
    pitch,
    overhang=0.58,
    color="495663",
    roll="748088",
    trim="673037",
    seed=902,
    step=0.216,
):
    """Closed underside and fascia, raised cap ridges, recessed valleys and roll tiles."""
    from .mesh import tint

    rng = Random(seed)
    rings = [offset(w, overhang) for w in walls]
    faces = list(facets(rings))
    if abs(sum(area(r) for r in rings) - sum(area(v) for v, p in faces)) > 1e-4:
        raise ValueError("Roof footprint did not close")

    def height(v, p, h=0):
        return (*v, eave + value(p, v) * pitch + h)

    g.part("Slate pitches", "Glaze")
    for poly, p in faces:
        g.face([height(v, p) for v in poly], color)
        if not g.motion:
            g.face([height(v, p, -0.16) for v in reversed(poly)], trim)
    g.part("Cornice and fascia")
    for ring in rings:
        for a, b in edges(ring):
            for z, width, h, tone in [
                (-0.222, 0.158, 0.3, trim),
                (-0.106, 0.185, 0.062, "944736"),
                (-0.052, 0.209, 0.125, color),
            ]:
                if not g.motion or tone == trim:
                    g.beam((*a, eave + z), (*b, eave + z), width, tone, h)
            if not g.motion:
                g.column(*a, eave - 0.372, 0.111, 0.382, trim, sides=8)
    g.part("Ridges and valleys", "Glaze")
    for a, b, p, valley in seams(faces):
        if valley:
            g.beam(height(a, p, 0.022), height(b, p, 0.022), 0.264, "384c58", 0.093)
        else:
            g.beam(height(a, p, 0.065), height(b, p, 0.065), 0.302, "53616c", 0.216)
            g.rod(height(a, p, 0.17), height(b, p, 0.17), 0.119, roll, sides=8)
    if g.motion:
        return
    g.part("Barrel tiles", "Glaze")
    for a, b, p in strips(faces, step, True):
        g.rod(height(a, p), height(b, p), 0.066, tint(roll, rng.uniform(0.78, 1.04)), sides=6)
    g.part("Tile courses", "Glaze")
    for a, b, p in strips(faces, 0.337, False):
        g.beam(height(a, p, 0.006), height(b, p, 0.006), 0.023, tint(color, 0.76), 0.018)
