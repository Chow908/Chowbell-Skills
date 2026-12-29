# blender -b -P title.py -- "TITLE" out_dir "#rrggbb" frames
import math, os, sys
import bpy

text, out, color, frames = sys.argv[sys.argv.index("--") + 1:][:4]
frames = int(frames)
rgb = tuple((int(color.lstrip("#")[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
cu = bpy.data.curves.new("t", "FONT")
cu.body, cu.align_x, cu.align_y, cu.size, cu.extrude, cu.bevel_depth = text, "CENTER", "CENTER", 1.0, 0.22, 0.02
ob = bpy.data.objects.new("t", cu)
sc.collection.objects.link(ob)
ob.rotation_euler = (math.pi / 2, 0, 0)
mat = bpy.data.materials.new("m")
mat.use_nodes = True
b = mat.node_tree.nodes["Principled BSDF"]
b.inputs["Base Color"].default_value = rgb + (1,)
b.inputs["Metallic"].default_value = 0.6
b.inputs["Roughness"].default_value = 0.35
b.inputs["Emission Color"].default_value = rgb + (1,)
b.inputs["Emission Strength"].default_value = 0.25
cu.materials.append(mat)
world = bpy.data.worlds.new("w")
sc.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.004, 0.004, 0.008, 1)
for loc, energy, col in (((-4, -3, 3), 250, (1, 1, 1)), ((4, -2, -1), 160, rgb)):
    l = bpy.data.lights.new("l", "AREA")
    l.energy, l.color, l.size = energy, col, 3
    lo = bpy.data.objects.new("l", l)
    lo.location = loc
    lo.rotation_euler = (math.pi / 2 - math.atan2(loc[2], -loc[1]), 0, math.atan2(loc[0], -loc[1]))
    sc.collection.objects.link(lo)
cam = bpy.data.cameras.new("c")
cam.lens = 55
co = bpy.data.objects.new("c", cam)
sc.collection.objects.link(co)
sc.camera = co
bpy.context.view_layer.update()
dist = max(4.0, ob.dimensions.x * 55 / 36 * 1.3)
co.rotation_euler = (math.pi / 2, 0, 0)
sc.render.resolution_x, sc.render.resolution_y = 1280, 720
sc.render.image_settings.file_format = "PNG"
try:
    sc.render.engine = "BLENDER_EEVEE"
except TypeError:
    sc.render.engine = "BLENDER_EEVEE_NEXT"
os.makedirs(out, exist_ok=True)
for f in range(frames):
    p = f / max(1, frames - 1)
    e = 1 - (1 - min(1, p * 2.2)) ** 3
    co.location = (0, -dist * (1.18 - 0.18 * p), 0)
    ob.rotation_euler = (math.pi / 2, 0, (1 - e) * 0.7 + 0.28 - 0.2 * p)
    b.inputs["Emission Strength"].default_value = 0.02 + 0.25 * e
    sc.render.filepath = os.path.join(os.path.abspath(out), "%04d.png" % (f + 1))
    bpy.ops.render.render(write_still=True)
