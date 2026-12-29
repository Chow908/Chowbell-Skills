# Chowbell Games playbook script: preview_fbx.py
# Preview and contact-sheet a re-imported FBX.
# Paths are placeholders (<PROJECT_DIR> etc.): edit them for your machine.
import sys, bpy
from mathutils import Vector
a = sys.argv[sys.argv.index("--") + 1:]; out = a[0]; fbx = a[1:]
for f in fbx:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=f)
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"; sc.render.resolution_x = 700; sc.render.resolution_y = 450
    sc.display.shading.light = "STUDIO"; sc.display.shading.color_type = "MATERIAL"
    cols = [(0.6, 0.45, 0.3, 1), (0.35, 0.5, 0.3, 1), (0.8, 0.8, 0.85, 1)]
    obs = [o for o in bpy.data.objects if o.type == "MESH"]
    for ob in obs:
        for i, m in enumerate(ob.data.materials): m.diffuse_color = cols[i % 3]
    bb = [o.matrix_world @ Vector(c) for o in obs for c in o.bound_box]; ctr = sum(bb, Vector()) / len(bb)
    size = max((max(p[i] for p in bb) - min(p[i] for p in bb)) for i in range(3))
    cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam
    cam.data.clip_end = 100000
    for k, d in (("a", (1, 1.1, 0.5)), ("b", (-1, -1.2, 0.6))):
        cam.location = ctr + Vector(d).normalized() * size * 1.5
        cam.rotation_euler = (ctr - cam.location).to_track_quat("-Z", "Y").to_euler()
        n = f.replace("\\", "/").split("/")[-1][:-4]
        sc.render.filepath = f"{out}/{n}_{k}.png"; bpy.ops.render.render(write_still=True)
