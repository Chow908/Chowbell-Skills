# Chowbell Games playbook script: pie_end.py
# End play-in-editor.
# Paths are placeholders (<PROJECT_DIR> etc.): edit them for your machine.
import unreal
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
if w: unreal.SystemLibrary.execute_console_command(w,"slomo 1")
unreal.PerformanceService.set_background_throttling(True)
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).editor_request_end_play(); print('end')
