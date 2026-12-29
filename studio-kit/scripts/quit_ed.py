# Chowbell Games playbook script: quit_ed.py
# Quit the editor gracefully when nothing is dirty.
# Paths are placeholders (<PROJECT_DIR> etc.): edit them for your machine.
import unreal
d=list(unreal.EditorLoadingAndSavingUtils.get_dirty_content_packages())+list(unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages())
print('dirty',[p.get_name() for p in d], unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world())
if not d and unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world() is None:
    unreal.SystemLibrary.execute_console_command(unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world(),"QUIT_EDITOR"); print('quit sent')
