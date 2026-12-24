"""Run with Blender in background mode. See README for supported commands."""

import argparse
import math
from pathlib import Path
import sys

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "modeling"))
from components.mesh import Studio
from components.motion import MotionStudio
from components.auditorium import auditorium
from components.garden import garden, backdrop
from components.library import library
from components.grounds import court
from components.pavilion import pavilion
from components.lotus import pond
from components.literature import literature
from components.quad import quad
from components.dormitory import dormitory
from components.yard import yard
from components.marxism import marxism
from components.glen import glen


def configure(scene):
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.use_denoising = False
    scene.cycles.max_bounces = 3
    scene.cycles.diffuse_bounces = 2
    scene.cycles.glossy_bounces = 1
    scene.cycles.sample_clamp_indirect = 3.0
    scene.render.use_persistent_data = True
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.resolution_percentage = 100
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"
    world = bpy.data.worlds.new("Lushan · skylight")
    world.use_nodes = True
    scene.world = world
    bg = world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (0.61, 0.76, 1, 1)
    bg.inputs["Strength"].default_value = 0.88
    lamp = bpy.data.lights.new("Afternoon", type="SUN")
    lamp.color = (1, 0.83, 0.61)
    lamp.energy = 4.25
    lamp.angle = math.radians(6)
    sun = bpy.data.objects.new("Afternoon", lamp)
    scene.collection.objects.link(sun)
    sun.rotation_euler = Vector((-0.36, 1, -1.03)).to_track_quat("-Z", "Y").to_euler()
    data = bpy.data.cameras.new("Orthographic")
    data.type = "ORTHO"
    cam = bpy.data.objects.new("Orthographic", data)
    scene.collection.objects.link(cam)
    scene.camera = cam


# Azimuth from the main entrance, elevation, horizontal span, target Z, aspect.
VIEWS = {
    "west": (0, 0.05, 48, 10.6, 1.5),
    "south": (90, 1.2, 73, 10, 1.96),
    "east": (180, 16, 55, 8, 1.24),
    "plan": (0, 90, 45, 0, 0.67),
    "plate": (32, 27, 105, 5.85, 1.52),
    "island": (34, 29, 128, 5, 1.46),
    "study": (34, 25, 79, 7, 1.45),
}


LIBRARY_VIEWS = {
    "east": (0, 0.08, 74, 8.94, 2.1),
    "south": (-90, 3, 44, 8.48, 1.4),
    "west": (180, 12, 77, 7.38, 1.9),
    "study": (-27, 23, 85, 6.5, 1.62),
    "plan": (0, 90, 70, 0, 1.63),
    "island": (-24, 28, 125, 2.7, 1.56),
    "plate": (-22, 27, 93, 4.1, 1.5),
}


PAVILION_VIEWS = {
    "front": (0, 2, 11.6, 3.75, 1.31),
    "side": (90, 9, 12, 3.54, 1.32),
    "rear": (180, 4, 12, 3.66, 1.35),
    "plan": (0, 90, 8.94, 0, 1.1),
    "study": (29, 21, 11.51, 3.4, 1.29),
    "bridge": (81, 8, 17.9, 2.87, 1.7),
    "island": (32, 32, 47, 1.08, 1.42),
    "plate": (29, 25, 17.9, 3.06, 1.5),
}
LITERATURE_VIEWS = {
    "front": (0, 1, 78, 6.5, 3.46),
    "side": (-90, 5, 34, 6.3, 1.51),
    "rear": (180, 7, 78, 6, 3.1),
    "plan": (0, 90, 81, 0, 2.72),
    "study": (32, 21, 83, 5.4, 1.93),
    "portal": (0, 4, 22, 5.62, 1.25),
    "island": (28, 32, 134, 1.7, 1.51),
    "plate": (27, 26, 92, 3.15, 1.5),
}
DORMITORY_VIEWS = {
    "front": (0, 0.45, 60.5, 5.51, 3.18),
    "side": (90, 2.65, 39.5, 5.41, 2.28),
    "rear": (180, 6, 60.5, 5.53, 2.81),
    "plan": (0, 90, 65.8, 0, 1.48),
    "study": (41, 26, 68, 4.24, 1.59),
    "portal": (0, 1.5, 14, 3.057, 1.56),
    "balcony": (54, 11, 22.6, 4.8, 1.36),
    "island": (32, 34, 119, 2.18, 1.51),
    "plate": (34, 28, 77, 3.44, 1.5),
}
MARXISM_VIEWS = {
    "front": (0, 1, 77, 8.56, 3.46),
    "side": (90, 3, 36, 8.2, 1.56),
    "rear": (180, 8, 78, 7.76, 2.91),
    "plan": (0, 90, 77.5, 0, 2.32),
    "study": (-33, 24, 87, 6.53, 1.77),
    "portal": (0, 2, 18.7, 6.42, 1.28),
    "valley": (137, 29, 39, 10.15, 1.42),
    "island": (-32, 31, 144, 2.16, 1.53),
    "plate": (-27, 27, 99, 5.11, 1.5),
}
ASSETS = {
    "010": ("marxism", marxism, glen, "Glen", MARXISM_VIEWS),
    "009": ("dormitory", dormitory, yard, "Yard", DORMITORY_VIEWS),
    "007": ("literature", literature, quad, "Quad", LITERATURE_VIEWS),
    "001": ("auditorium", auditorium, garden, "Garden", VIEWS),
    "002": ("library", library, court, "Court", LIBRARY_VIEWS),
    "005": ("pavilion", pavilion, pond, "Pond", PAVILION_VIEWS),
}


def pose(scene, view, width, views=VIEWS):
    a, e, span, z, ratio = views[view]
    a, e = math.radians(a), math.radians(e)
    target = Vector((0, 0, z))
    offset = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))
    if view not in ("plate", "island", "portrait"):
        bpy.data.objects["Afternoon"].rotation_euler = (
            Vector((-0.36, 1, -1.03)).to_track_quat("-Z", "Y").to_euler()
        )
        bpy.data.lights["Afternoon"].energy = 4.25
        bpy.data.lights["Afternoon"].color = (1, 0.83, 0.61)
        scene.world.node_tree.nodes.get("Background").inputs["Strength"].default_value = 0.88
    else:
        bpy.data.objects["Afternoon"].rotation_euler = (
            Vector((0.37, 1, -0.94)).to_track_quat("-Z", "Y").to_euler()
        )
        bpy.data.lights["Afternoon"].energy = 5.15
        bpy.data.lights["Afternoon"].color = (1, 0.776, 0.49)
        scene.world.node_tree.nodes.get("Background").inputs["Strength"].default_value = 0.8
    cam = scene.camera
    cam.location = target + offset * 180
    cam.rotation_euler = (math.pi / 2 - e, 0, a)
    cam.data.ortho_scale = span / min(1, ratio)
    scene.render.resolution_x = width
    scene.render.resolution_y = int(round(width / ratio))


def export_glb(col, out):
    bpy.ops.object.select_all(action="DESELECT")
    for obj in col.objects:
        obj.select_set(True)
    bpy.ops.export_scene.gltf(
        filepath=str(out / (col.name.lower() + ".glb")),
        use_selection=True,
        export_format="GLB",
        export_vertex_color="ACTIVE",
        export_animations=False,
        export_yup=True,
    )


def build():
    parser = argparse.ArgumentParser()
    parser.add_argument("--building", choices=ASSETS, default="001")
    parser.add_argument("--views", nargs="+", default=[])
    parser.add_argument("--width", type=int, default=1240)
    parser.add_argument("--samples", type=int, default=10)
    parser.add_argument("--out", type=Path, default=ROOT / "build")
    parser.add_argument("--save", action="store_true")
    parser.add_argument("--export", action="store_true")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else [])
    args.out.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    configure(scene)
    scene.cycles.samples = args.samples
    name, piece, landscape, ground_name, views = ASSETS[args.building]
    for v in args.views:
        if v not in views:
            parser.error(f"Unknown view {v}, choose from {list(views)}")
    g = Studio()
    piece(g)
    landscape(g)
    collections = g.finish()
    print("Mesh triangles", sum(len(o.data.loop_triangles) for o in scene.objects if o.type == "MESH"))
    pose(scene, "island", args.width, views)
    if args.save:
        for screen in bpy.data.screens:
            for area in screen.areas:
                if area.type == "VIEW_3D":
                    space = area.spaces.active
                    space.shading.color_type = "VERTEX"
                    space.region_3d.view_perspective = "CAMERA"
                    space.overlay.show_overlays = False
        bpy.context.preferences.filepaths.save_version = 0
        bpy.ops.wm.save_as_mainfile(
            filepath=str(ROOT / "modeling/blender" / (name + ".blend")), compress=True
        )
    if args.export:
        for col in collections.values():
            export_glb(col, args.out)
    if "plate" in args.views and args.building != "005":
        if args.building == "010":
            backdrop(g, 52, 41)
            g.part("Extended walk")
            g.block(0, -42.12, -0.146, 6.99, 7.12, 0.085, "bd8861")
        elif args.building == "009":
            backdrop(g, 43, 34)
            g.part("Forecourt walk")
            g.block(0, -41.01, -0.148, 5.13, 10.74, 0.066, "d0aa7b")
        elif args.building == "007":
            backdrop(g, 48, 34)
        else:
            backdrop(g, 45 if args.building == "002" else 34)
        collections.update(g.finish())
    bpy.ops.mesh.primitive_plane_add(size=300, location=(0, 0, -0.015))
    mat = bpy.data.materials.new("Study floor")
    mat.diffuse_color = (0.74, 0.63, 0.46, 1)
    bpy.context.object.data.materials.append(mat)
    for view in args.views:
        collections[ground_name].hide_render = view not in ("plate", "island", "bridge")
        if "Backdrop" in collections:
            collections["Backdrop"].hide_render = view != "plate"
        bpy.context.object.location.z = -2.57 if view in ("plate", "island", "bridge") else -0.015
        pose(scene, view, args.width, views)
        if args.building == "009" and view in ("front", "rear", "plan"):
            scene.camera.location.x += 4.35
        if args.building == "009" and view == "balcony":
            scene.camera.location.x += 24.4
            scene.camera.location.y -= 7.5
        if args.building == "010" and view == "valley":
            scene.camera.location.x += 18.42
            scene.camera.location.y += 7.04
        if view == "bridge":
            scene.camera.location.y -= 3.65
        if args.building == "005":
            for obj in collections[ground_name].objects:
                if obj.name.startswith(("Canopy", "Tree trunks", "Garden shrubs")):
                    obj.hide_render = view == "bridge"
        scene.render.filepath = str(
            (args.out / ((name + "-" if args.building != "001" else "") + view + ".png")).resolve()
        )
        bpy.ops.render.render(write_still=True)

    if args.export:
        motion = MotionStudio()
        piece(motion)
        landscape(motion)
        proxy = motion.finish()["Motion"]
        if args.building != "001":
            proxy.name = name.title() + "-motion"
        export_glb(proxy, args.out)


if __name__ == "__main__":
    build()
