"""Compose registered buildings without introducing duplicate meshes into the website."""

import argparse
import json
from pathlib import Path
import sys
from math import radians

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build import ROOT, Studio, MotionStudio, auditorium, library, configure, pose, export_glb
from components.grounds import precinct, site_border
import bpy

VIEWS = {
    "island": (58, 34, 194, 3, 1.55),
    "plan": (90, 90, 161, 0, 1.5),
    "plate": (58, 38, 158, 5.2, 1.5),
    "portrait": (20, 47, 108, 6, 2 / 3),
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--export", action="store_true")
    parser.add_argument("--views", nargs="+", choices=VIEWS, default=[])
    parser.add_argument("--width", type=int, default=1500)
    parser.add_argument("--samples", type=int, default=12)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else [])
    plots = json.loads((ROOT / "src/data/placements.json").read_text())
    loc = plots["002"]
    out = ROOT / "build"
    out.mkdir(exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    configure(scene)
    scene.cycles.samples = args.samples
    ground = Studio()
    precinct(ground, loc)
    terrain = ground.finish()["Precinct"]
    if args.export:
        export_glb(terrain, out)
    if args.views:
        g = Studio()
        for code, part in [("001", auditorium), ("002", library)]:
            p = plots[code]
            with g.frame((p["x"], p["y"], p["z"]), radians(p["yaw"])):
                part(g)
        g.finish()
        illustration = {"plate", "portrait"}
        if illustration.intersection(args.views):
            site_border(g)
            woods = g.finish()["Backdrop"]
        else:
            woods = None
        bpy.ops.mesh.primitive_plane_add(size=400, location=(0, 0, -2.58))
        mat = bpy.data.materials.new("Table")
        mat.diffuse_color = (0.79, 0.74, 0.49, 1)
        bpy.context.object.data.materials.append(mat)
        for view in args.views:
            if woods:
                woods.hide_render = view not in illustration
            pose(scene, view, args.width, VIEWS)
            scene.camera.location.y += 23
            scene.render.filepath = str(out / ("precinct-" + view + ".png"))
            bpy.ops.render.render(write_still=True)
    if args.export:
        quick = MotionStudio()
        precinct(quick, loc)
        proxy = quick.finish()["Motion"]
        proxy.name = "Precinct-motion"
        export_glb(proxy, out)


if __name__ == "__main__":
    main()
