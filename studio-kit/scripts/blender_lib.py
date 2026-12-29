# Chowbell Games playbook script: blender_lib.py
# Blender helpers: reset, scale, UV, collision, sockets, FBX export.
# Paths are placeholders (<PROJECT_DIR> etc.): edit them for your machine.
"""Shared ld-ready export helpers. Authored in metres, export *100, scale_length 0.01."""
import bpy, bmesh, os, math
from mathutils import Vector
from pathlib import Path

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.unit_settings.system = "METRIC"
    sc.unit_settings.scale_length = 1.0
    try:
        sc.render.engine = "BLENDER_EEVEE_NEXT"
    except Exception:
        sc.render.engine = "BLENDER_EEVEE"

def link(obj, col=None):
    if col is None:
        col = bpy.context.scene.collection
    if obj.name not in col.objects:
        col.objects.link(obj)
    return obj

def new_obj(name, mesh):
    ob = bpy.data.objects.new(name, mesh)
    return link(ob)

def to_mesh_object(name, bm):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    me.update()
    return new_obj(name, me)

def set_origin_world(ob, world_pt):
    mw = ob.matrix_world
    inv = mw.inverted()
    local = inv @ Vector(world_pt)
    ob.data.transform(mathutils_translation(-local) if False else _trans(-local))
    ob.location = Vector(world_pt)
    bpy.context.view_layer.update()

def _trans(v):
    from mathutils import Matrix
    return Matrix.Translation(v)

def origin_to_world(ob, world_pt):
    """Keep mesh in world, move origin to world_pt."""
    from mathutils import Matrix
    mw = ob.matrix_world.copy()
    ob.location = Vector(world_pt)
    bpy.context.view_layer.update()
    # compensate mesh so vertices stay put in world
    delta = mw.inverted() @ Vector(world_pt)
    ob.data.transform(Matrix.Translation(-delta))
    ob.data.update()

def bbox_world(ob):
    mw = ob.matrix_world
    corners = [mw @ Vector(c) for c in ob.bound_box]
    xs, ys, zs = zip(*[(c.x, c.y, c.z) for c in corners])
    return (min(xs), max(xs), min(ys), max(ys), min(zs), max(zs))

def size_cm(ob):
    # authoring in metres
    return [round(ob.dimensions[i] * 100.0, 2) for i in range(3)]

def add_empty(name, loc, parent=None, size=0.02):
    e = bpy.data.objects.new(name, None)
    e.empty_display_type = "PLAIN_AXES"
    e.empty_display_size = size
    e.location = Vector(loc)
    link(e)
    if parent is not None:
        e.parent = parent
        # loc is world; convert to parent local
        e.matrix_parent_inverse = parent.matrix_world.inverted()
        # actually if we set parent after location, we should use parent-local
        # redo: set as parent-local directly
        e.parent = parent
        e.matrix_parent_inverse.identity()
        e.location = Vector(loc)
    return e

def add_socket(parent, name, local_loc):
    # remove existing same-name children
    for c in list(parent.children):
        if c.name == name or c.name.startswith(name + "."):
            if c.name != name:
                pass
    e = bpy.data.objects.new(name, None)
    e.empty_display_type = "PLAIN_AXES"
    e.empty_display_size = 0.02
    link(e)
    e.parent = parent
    e.location = Vector(local_loc)
    return e

def load_img(path):
    path = str(path)
    img = bpy.data.images.get(os.path.basename(path))
    if img:
        return img
    return bpy.data.images.load(path)

def make_mat(name, bc_path, n_path=None, orm_path=None, translucent=False, alpha=1.0):
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = load_img(bc_path)
    if translucent:
        tex.image.colorspace_settings.name = "sRGB"
        nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
        nt.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
        mat.blend_method = "BLEND"
        try:
            mat.surface_render_method = "BLENDED"
        except Exception:
            pass
        bsdf.inputs["Roughness"].default_value = 0.08
        bsdf.inputs["Transmission Weight"].default_value = 0.85
        bsdf.inputs["IOR"].default_value = 1.45
    else:
        nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
        mat.blend_method = "OPAQUE"
    if n_path and Path(n_path).exists():
        ntex = nt.nodes.new("ShaderNodeTexImage")
        ntex.image = load_img(n_path)
        ntex.image.colorspace_settings.name = "Non-Color"
        nrm = nt.nodes.new("ShaderNodeNormalMap")
        nt.links.new(ntex.outputs["Color"], nrm.inputs["Color"])
        nt.links.new(nrm.outputs["Normal"], bsdf.inputs["Normal"])
    if orm_path and Path(orm_path).exists():
        otex = nt.nodes.new("ShaderNodeTexImage")
        otex.image = load_img(orm_path)
        otex.image.colorspace_settings.name = "Non-Color"
        sep = nt.nodes.new("ShaderNodeSeparateColor")
        nt.links.new(otex.outputs["Color"], sep.inputs["Color"])
        nt.links.new(sep.outputs["Green"], bsdf.inputs["Roughness"])
        nt.links.new(sep.outputs["Blue"], bsdf.inputs["Metallic"])
    return mat

def assign(ob, *mats):
    ob.data.materials.clear()
    for m in mats:
        if m:
            ob.data.materials.append(m)

def triangulate(ob):
    bpy.context.view_layer.objects.active = ob
    ob.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.quads_convert_to_tris(quad_method="BEAUTY", ngon_method="BEAUTY")
    bpy.ops.object.mode_set(mode="OBJECT")
    ob.select_set(False)

def smart_uv(ob):
    bpy.context.view_layer.objects.active = ob
    ob.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0.02)
    bpy.ops.object.mode_set(mode="OBJECT")
    ob.select_set(False)

def decimate_copy(ob, name, ratio):
    cp = ob.copy()
    cp.data = ob.data.copy()
    cp.name = name
    link(cp)
    # keep same world
    md = cp.modifiers.new("LOD", "DECIMATE")
    md.ratio = ratio
    bpy.context.view_layer.objects.active = cp
    cp.select_set(True)
    bpy.ops.object.modifier_apply(modifier="LOD")
    cp.select_set(False)
    return cp

def ucx_from_object(ob, name=None):
    name = name or ("UCX_" + ob.name.split(".")[0] + "_00")
    bb = ob.bound_box
    xs = [v[0] for v in bb]; ys = [v[1] for v in bb]; zs = [v[2] for v in bb]
    sx, sy, sz = (max(xs)-min(xs)), (max(ys)-min(ys)), (max(zs)-min(zs))
    bpy.ops.mesh.primitive_cube_add(size=1)
    ucx = bpy.context.active_object
    ucx.name = name
    ucx.scale = (sx or 0.01, sy or 0.01, sz or 0.01)
    # center in object space of ob, then match world
    cx = (max(xs)+min(xs))/2; cy = (max(ys)+min(ys))/2; cz = (max(zs)+min(zs))/2
    ucx.parent = None
    ucx.matrix_world = ob.matrix_world @ _trans(Vector((cx, cy, cz)))
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    # parent to same origin: bake world, then match ob origin
    bpy.context.view_layer.update()
    # move ucx to be a sibling with same origin as ob
    # convert so ucx.location == ob.location and mesh is in ob-local
    world = ucx.matrix_world.copy()
    ucx.location = ob.location.copy()
    ucx.rotation_euler = ob.rotation_euler.copy()
    ucx.scale = ob.scale.copy()
    bpy.context.view_layer.update()
    # transform mesh into this new space
    from mathutils import Matrix
    inv = ucx.matrix_world.inverted()
    ucx.data.transform(inv @ world)
    ucx.data.update()
    # display as wire
    ucx.display_type = "WIRE"
    return ucx

def export_fbx(path, objects):
    bpy.ops.object.select_all(action="DESELECT")
    roots = []
    for o in objects:
        if o is None:
            continue
        o.hide_set(False); o.hide_viewport = False; o.hide_render = False
        o.select_set(True)
        roots.append(o)
        for c in o.children:
            if c.type == "EMPTY":
                c.hide_set(False); c.hide_viewport = False
                c.select_set(True)
    if not roots:
        print("EXPORT skip empty", path)
        return
    for o in list(bpy.context.selected_objects):
        if o.data and o.type == "MESH" and o.data.users > 1:
            o.data = o.data.copy()
        o.scale = Vector((o.scale.x * 100.0, o.scale.y * 100.0, o.scale.z * 100.0))
    bpy.context.view_layer.update()
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    sc = bpy.context.scene
    sc.unit_settings.system = "METRIC"
    sc.unit_settings.scale_length = 0.01
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.export_scene.fbx(
        filepath=str(path), use_selection=True, use_visible=False,
        global_scale=1.0, apply_unit_scale=True, apply_scale_options="FBX_SCALE_NONE",
        use_space_transform=True, bake_space_transform=True,
        object_types={"MESH", "EMPTY"},
        use_mesh_modifiers=True, mesh_smooth_type="FACE", use_tspace=True,
        add_leaf_bones=False, bake_anim=False,
        axis_forward="-Z", axis_up="Y",
    )
    print("WROTE", path, os.path.getsize(path))

def pack_export(blend_path, fbx_dir, jobs):
    for fn, names in jobs:
        bpy.ops.wm.open_mainfile(filepath=str(blend_path))
        sc = bpy.context.scene
        sc.unit_settings.system = "METRIC"
        sc.unit_settings.scale_length = 1.0
        objs = []
        for n in names:
            o = bpy.data.objects.get(n)
            if not o:
                print("MISSING", n)
                continue
            # zero object location so bake_space doesn't offset the asset
            if o.location.length > 1e-8:
                # keep children local; just move parent to origin
                o.location = Vector((0, 0, 0))
            objs.append(o)
        export_fbx(Path(fbx_dir) / fn, objs)
