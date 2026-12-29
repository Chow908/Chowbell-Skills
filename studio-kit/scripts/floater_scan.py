# Chowbell Games playbook script: floater_scan.py
# Find props floating above the landscape.
# Paths are placeholders (<PROJECT_DIR> etc.): edit them for your machine.
import unreal, math
FS = unreal.FoliageService
w = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
EA = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
ign = [a for a in EA.get_all_level_actors() if a.get_class().get_name() in ("StaticMeshActor", "InstancedFoliageActor", "SkeletalMeshActor", "LocalFogVolume")]
def gz(x, y):
    res = unreal.SystemLibrary.line_trace_multi(w, unreal.Vector(x, y, 9000), unreal.Vector(x, y, -3000), unreal.TraceTypeQuery.ECC_VISIBILITY, False, ign, unreal.DrawDebugTrace.NONE, True)
    res = (res[1] if isinstance(res, tuple) else res) or []
    for h in res:
        t = h.to_tuple()
        if t[9] and "Landscape" in t[9].get_class().get_name():
            return t[4].z
CX, CY, R = 2650.0, 2850.0, 1800.0
rows = []
for ti in FS.list_foliage_types():
    n = ti.foliage_type_name
    if not any(k in n for k in ("Boulder", "Rock", "Stone", "Beach", "Moss")) or ti.instance_count == 0:
        continue
    for cy in (CY, -CY):
        r = FS.get_foliage_in_radius(ti.foliage_type_path, CX, cy, R, 200)
        for i in r.instances:
            if rows == [] and False: pass
            rows.append((n, cy, i))
print("n", len(rows))
seen=set(); out=[]
for n, cy, i in rows:
    l=i.location; k=(round(l.x),round(l.y))
    if k in seen: continue
    seen.add(k)
    g=gz(l.x,l.y)
    if g is None: continue
    d=l.z-g
    if d>12: out.append((round(d),n,round(l.x),round(l.y),round(l.z),round(i.scale.x,2)))
out.sort(reverse=True)
print("floaters",len(out),"of",len(seen))
for o in out[:25]: print(o)
