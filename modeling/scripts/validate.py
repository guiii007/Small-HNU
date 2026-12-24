"""Reopen the editable scene files, check geometry without saving anything."""

from pathlib import Path
import bpy
from mathutils.bvhtree import BVHTree

ROOT = Path(__file__).resolve().parents[2]


def check_soffits(collection):
    """The top of each hidden slab must stay under the curved wing and main roof."""
    tiles = collection.objects["Bent tile fields"].data
    field = BVHTree.FromPolygons([v.co for v in tiles.vertices], [p.vertices[:] for p in tiles.polygons])
    margins = []
    for name in ("Wing soffits", "Horizontal soffits"):
        for vertex in collection.objects[name].data.vertices:
            x, y, z = vertex.co
            hit, *_ = field.ray_cast((x, y, 30), (0, 0, -1))
            if hit is None or hit.z - z < 0.025:
                raise ValueError(f"{name} exposed at {x:.3f}, {y:.3f}, {z:.3f}")
            margins.append(hit.z - z)
    print(f"010 roof clearance at {len(margins)} soffit corners, min {min(margins):.3f} m")


def check(name, collections):
    source = ROOT / "modeling" / "blender" / f"{name}.blend"
    bpy.ops.wm.open_mainfile(filepath=str(source), use_scripts=False)
    scene = bpy.context.scene
    if scene.camera is None or scene.camera.data.type != "ORTHO":
        raise ValueError("Missing orthographic camera")
    if bpy.data.libraries or bpy.utils.blend_paths(absolute=True):
        raise ValueError("Unexpected external files")
    checked = 0
    for key in collections:
        collection = bpy.data.collections[key]
        faces = 0
        if not collection.objects:
            raise ValueError(f"Empty {key}")
        for obj in collection.objects:
            if obj.type != "MESH" or not obj.data.vertices:
                raise ValueError(f"Invalid geometry: {obj.name}")
            mesh = obj.data
            if mesh.validate(verbose=True):
                raise ValueError(f"Invalid mesh: {obj.name}")
            if "Pigment" not in mesh.color_attributes:
                raise ValueError(f"Missing vertex colors: {obj.name}")
            if not obj.active_material or not obj.active_material.use_nodes:
                raise ValueError(f"Missing material: {obj.name}")
            mesh.calc_loop_triangles()
            faces += len(mesh.loop_triangles)
            checked += 1
        print(f"{key}: {len(collection.objects)} meshes, {faces} triangles")
    if checked != sum(obj.type == "MESH" for obj in scene.objects):
        raise ValueError(f"Unexpected mesh in {name}")
    if name == "marxism":
        check_soffits(bpy.data.collections["Marxism"])
    print(f"Validated {name}.blend with {checked} editable meshes and no external files")


for basename, pair in [
    ("auditorium", ("Auditorium", "Garden")),
    ("library", ("Library", "Court")),
    ("pavilion", ("Pavilion", "Pond")),
    ("literature", ("Literature", "Quad")),
    ("dormitory", ("Dormitory", "Yard")),
    ("marxism", ("Marxism", "Glen")),
]:
    check(basename, pair)
