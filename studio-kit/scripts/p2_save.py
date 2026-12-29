# Chowbell Games playbook script: p2_save.py
# Save only the dirty packages you touched.
# Paths are placeholders (<PROJECT_DIR> etc.): edit them for your machine.
import unreal
d = unreal.EditorLoadingAndSavingUtils.get_dirty_content_packages() + unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()
ours = [p for p in d if p.get_name().startswith(("/Game/__ExternalActors__/SlendysTendies/L_LakeviewPark/", "/Game/__ExternalObjects__/SlendysTendies/L_LakeviewPark/")) or p.get_name().startswith("/Game/SlendysTendies/")]
other = [p.get_name() for p in d if p not in ours]
print("OTHER", other)
if not other:
    unreal.EditorLoadingAndSavingUtils.save_packages(ours, True); print("SAVED", len(ours))
d = unreal.EditorLoadingAndSavingUtils.get_dirty_content_packages() + unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()
print("DIRTY_LEFT", [x.get_name() for x in d])
