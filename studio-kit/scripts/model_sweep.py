# Chowbell Games playbook script: model_sweep.py
# Sweep imported meshes for null material slots and bad bounds.
# Paths are placeholders (<PROJECT_DIR> etc.): edit them for your machine.
import unreal, collections, json
eas=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
bad=collections.defaultdict(list); cnt=0
for a in eas.get_all_level_actors():
    l=a.get_actor_label()
    for c in a.get_components_by_class(unreal.StaticMeshComponent):
        m=c.static_mesh
        if a.is_hidden_ed() or not c.is_visible(): continue
        if not m: bad['NO_MESH'].append(l); continue
        cnt+=1
        n=len(m.static_materials)
        for i in range(n):
            mat=c.get_material(i)
            if mat is None: bad['NULL_MATERIAL'].append((l,m.get_name(),i)); continue
            mn=mat.get_name()
            if mn in('WorldGridMaterial','DefaultMaterial') : bad['DEFAULT_MAT'].append((l,m.get_name(),mn))
        s=a.get_actor_scale3d()
        if min(s.x,s.y,s.z)<=0: bad['BAD_SCALE'].append((l,[s.x,s.y,s.z]))
        if m.get_bounds().box_extent.length()<0.5: bad['TINY_MESH'].append((l,m.get_name()))
for k,v in bad.items():
    print(k,len(v)); 
    for x in v[:14]: print('   ',str(x)[:170])
print('checked components',cnt)
