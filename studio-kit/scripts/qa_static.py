# Chowbell Games playbook script: qa_static.py
# Static QA scan of a level.
# Paths are placeholders (<PROJECT_DIR> etc.): edit them for your machine.
"""Static QA audit of the open map -> QA/2026-11-24/static_<map>.json (Claude 2026-11-24)."""
import unreal, json, collections
EA = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
W = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
name = W.get_name()
acts = EA.get_all_level_actors()
rep = {"map": name, "actors": len(acts)}
cls = collections.Counter(a.get_class().get_name() for a in acts)
rep["top_classes"] = cls.most_common(25)
issues = []
pos = collections.defaultdict(list)
tagged = collections.Counter()
inter = []
for a in acts:
    c = a.get_class().get_name(); lab = a.get_actor_label(); l = a.get_actor_location(); s = a.get_actor_scale3d()
    tags = [str(t) for t in a.tags]
    for t in tags:
        if t.startswith("Name:") or t in ("Pull", "Interact", "Talk"): tagged[t] += 1
    if c == "StaticMeshActor":
        comp = a.static_mesh_component
        if comp is None or comp.static_mesh is None: issues.append(("NO_MESH", lab, [round(l.x), round(l.y), round(l.z)]))
        else:
            pos[(comp.static_mesh.get_name(), round(l.x / 5), round(l.y / 5), round(l.z / 5))].append(lab)
            if comp.get_material(0) is None: issues.append(("NO_MATERIAL", lab, comp.static_mesh.get_name()))
    if c == "SkeletalMeshActor":
        comp = a.skeletal_mesh_component
        if comp is None or comp.skeletal_mesh is None: issues.append(("NO_SKMESH", lab, [round(l.x), round(l.y), round(l.z)]))
    if l.z < -3000 or l.z > 30000 or abs(l.x) > 400000 or abs(l.y) > 400000: issues.append(("OUT_OF_BOUNDS", lab, [round(l.x), round(l.y), round(l.z)]))
    if max(abs(s.x), abs(s.y), abs(s.z)) > 60 or min(abs(s.x), abs(s.y), abs(s.z)) < 0.01: issues.append(("ODD_SCALE", lab, [round(v, 3) for v in (s.x, s.y, s.z)]))
    if c.startswith("BP_") or "Interact" in c or "Door" in c or "Trigger" in c: inter.append((c, lab, [round(l.x), round(l.y), round(l.z)], tags[:4]))
for k, v in pos.items():
    if len(v) > 1: issues.append(("STACKED_DUPLICATE", k[0], v[:4]))
rep["issue_counts"] = collections.Counter(i[0] for i in issues)
rep["issues"] = issues[:400]
rep["tags"] = dict(tagged.most_common(60))
rep["player_starts"] = [(a.get_actor_label(), [round(a.get_actor_location().x), round(a.get_actor_location().y), round(a.get_actor_location().z)], str(a.get_editor_property("player_start_tag"))) for a in acts if a.get_class().get_name() == "PlayerStart"]
rep["interactable_like"] = inter[:300]
out = "<PROJECT_DIR>/QA/2026-11-24/static_%s.json" % name
json.dump(rep, open(out, "w"), indent=1, default=str)
print(name, "actors", len(acts), dict(rep["issue_counts"]), "starts", len(rep["player_starts"]), "interactable-like", len(inter))
