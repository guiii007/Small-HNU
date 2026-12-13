"""Stylised, deterministic canopy silhouettes; no textures or external assets."""

from math import cos, pi, sin
from mathutils import Vector
from .mesh import mix, tint

# Shade, midtone, sunlit leaf.
GROVES = {
    "laurel": ("235242", "528448", "9cbb53"),
    "camphor": ("164a40", "39794e", "7faa58"),
    "lime": ("426b3b", "739c38", "b9d052"),
    "maple": ("892f25", "e9691b", "ffaf35"),
    "copper": ("8d4c24", "d67f26", "ffd34b"),
    "ginkgo": ("8e6428", "e9ad23", "ffed58"),
    "cedar": ("12463b", "246755", "65a560"),
}
BARK = "644331"


def blob(g, rng, center, size, tone, rough=0.12, n=6):
    """A faceted tuft with two staggered rings and a lighter top."""
    x, y, z = center
    a, b, h = size
    phase = rng.uniform(0, pi)
    points = [(x, y, z - h)]
    for k in (0, 1):
        for i in range(n):
            t = (i + 0.42 * k) * 2 * pi / n + phase
            r = (0.93 - 0.12 * k) * rng.uniform(1 - rough, 1 + rough)
            points.append(
                (
                    x + a * r * cos(t),
                    y + b * r * sin(t),
                    z + h * (-0.31 + 0.76 * k + rng.uniform(-rough, rough)),
                )
            )
    points.append((x + a * rng.uniform(-0.2, 0.2), y, z + h))
    faces, colors = [], []
    for i in range(n):
        j = (i + 1) % n
        faces.extend(
            [
                (0, 1 + j, 1 + i),
                (1 + i, 1 + j, 1 + n + i),
                (1 + n + i, 1 + j, 1 + n + j),
                (1 + n + i, 1 + n + j, 2 * n + 1),
            ]
        )
        for light in (0.74, 0.94, 1.01, 1.1):
            colors.append(tint(tone, light * rng.uniform(0.93, 1.05)))
    if g.motion:
        # Consume the normal RNG sequence before omitting detail, so later trees stay put.
        if g.assembly == "Garden shrubs" and n == 5:
            return
        ring = [(x + a * cos(i * pi / 2 + phase), y + b * sin(i * pi / 2 + phase), z) for i in range(4)]
        tris = [(0, 1 + (i + 1) % 4, 1 + i) for i in range(4)] + [
            (1 + i, 1 + (i + 1) % 4, 5) for i in range(4)
        ]
        g.mesh([points[0], *ring, points[-1]], tris, [colors[0]] * 4 + [colors[2]] * 4)
    else:
        g.mesh(points, faces, colors)


def tuft(g, rng, x, y, z, r, tone, count=6):
    for _ in range(count):
        t = rng.random() * 2 * pi
        w = r * rng.uniform(0.44, 0.91)
        u, v = cos(t) * w, sin(t) * w
        g.face(
            [
                (x + 0.16 * v, y - 0.16 * u, z),
                (x - 0.16 * v, y + 0.16 * u, z),
                (x + u, y + v, z + rng.uniform(0.35, 1.2) * r),
            ],
            tint(tone, rng.uniform(0.86, 1.18)),
        )


def leaves(g, rng, origin, size, palette, light, details):
    shade, mid, top = palette
    tone = mix(shade, mid, light * 1.9) if light < 0.52 else mix(mid, top, (light - 0.52) * 1.76)
    blob(g, rng, origin, size, tone, 0.24)
    if not details:
        return
    a, b, h = size
    # A broken fringe catches sunlight along the outside of a crown.
    for i in range(9):
        t = i * 2.39996
        r = rng.uniform(0.48, 1.05)
        x, y, z = origin + Vector(
            (a * cos(t) * r, b * sin(t) * r, h * (1 - r * 0.89 + rng.uniform(-0.51, 0.26)))
        )
        length = rng.uniform(0.09, 0.21) * a
        u, v = cos(t) * length, sin(t) * length
        g.face(
            [
                (x - u, y - v, z - 0.55 * length),
                (x - v, y + u, z + 0.1 * length),
                (x + u, y + v, z + 0.56 * length),
                (x + v, y - u, z),
            ],
            mix(tone, top, rng.uniform(0.15, 0.82)),
        )


def tree(g, rng, x, y, h, kind="laurel", detail=True):
    """The trunk forks below the foliage. Golden crowns are taller and narrower."""
    palette = GROVES[kind]
    narrow = kind in ("ginkgo", "cedar")
    width = h * (0.245 if narrow else 0.394)
    g.part("Tree trunks", "Wood")
    g.column(x, y, 0, 0.038 * h, 0.17 * h, BARK, 0.022 * h, 7)
    g.column(x, y, 0.16 * h, 0.022 * h, 0.6 * h, BARK, 0.007 * h, 7)
    if detail:
        for i in range(4):
            angle = i * pi * 0.5 + 0.49
            g.rod(
                (x, y, 0.083 * h),
                (x + cos(angle) * 0.073 * h, y + sin(angle) * 0.073 * h, 0.06),
                h * 0.025,
                BARK,
                0.05,
                5,
            )
    with g.frame((x, y, 0)):
        phase = rng.uniform(0, pi)
        layers = [
            (6, 0.535, 0.69, 0.38),
            (5, 0.707, 0.54, 0.44),
            (3, 0.839, 0.28, 0.415),
            (1, 0.92, 0, 0.37),
        ]
        if narrow:
            layers = [
                (5, 0.45, 0.62, 0.48),
                (5, 0.611, 0.51, 0.44),
                (4, 0.737, 0.4, 0.43),
                (3, 0.85, 0.26, 0.37),
                (1, 0.943, 0, 0.338),
            ]
        for count, level, offset, rad in layers:
            for i in range(count):
                phase += 2.39996
                t = i * 2 * pi / count + level * 19 + rng.uniform(-0.21, 0.21)
                reach = width * offset * rng.uniform(0.75, 1.13)
                tip = Vector((reach * cos(t), reach * sin(t), h * (level + rng.uniform(-0.072, 0.042))))
                if level < 0.78:
                    g.part("Tree trunks", "Wood")
                    fork = Vector((tip.x * 0.44, tip.y * 0.44, tip.z - h * 0.13))
                    g.rod((0, 0, (0.29 + level * 0.13) * h), fork, 0.014 * h, BARK, h * 0.008, 5)
                    g.rod(fork, tip, 0.008 * h, BARK, h * 0.003, 5)
                g.part("Canopy · " + kind, "Foliage")
                r = rad * width * rng.uniform(0.75, 1.19)
                light = max(0.12, min(1, (level - 0.2) * 1.02 + rng.uniform(-0.13, 0.16)))
                leaves(
                    g, rng, tip, (r, r * 1.02, r * (1.34 if narrow else 0.93)), palette, light, detail
                )
                if detail:
                    shift = Vector(
                        (0.82 * r * cos(phase), 0.82 * r * sin(phase), r * rng.uniform(-0.68, 0.18))
                    )
                    leaves(
                        g, rng, tip + shift, (r * 0.53, r * 0.63, r * 0.53), palette, light * 0.91, True
                    )
        if detail:
            for _ in range(9):
                a = rng.uniform(0, 2 * pi)
                tuft(g, rng, 0.45 * cos(a), 0.45 * sin(a), 0.11, rng.uniform(0.14, 0.41), "81a549")


def shrub(g, rng, x, y, r, green="laurel", z=0.13):
    g.part("Garden shrubs", "Foliage")
    _, mid, light = GROVES[green]
    blob(g, rng, (x, y, z + 0.39 * r), (r, r * 0.88, r * 0.86), mid)
    for i in range(4):
        t = i * 1.57 + 0.23
        center = (x + cos(t) * r * 0.61, y + sin(t) * r * 0.61, z + r * rng.uniform(0.38, 0.7))
        blob(
            g, rng, center, (r * 0.51, r * 0.56, r * 0.53), mix(mid, light, rng.random() * 0.75), 0.23, 5
        )


def hedgerow(g, rng, x, y, length, angle=0):
    g.part("Clipped hedges", "Foliage")
    with g.frame((x, y, 0.1), angle):
        g.block(0, 0, 0.03, length, 0.82, 0.58, "4a7837")
        n = round(length / 0.59)
        for j in range(n):
            tone = tint("80a944", rng.uniform(0.77, 1.09))
            blob(
                g,
                rng,
                ((j + 0.5 - n / 2) * length / n, 0, 0.55),
                (0.5, 0.56, rng.uniform(0.35, 0.48)),
                tone,
                0.15,
                5,
            )
