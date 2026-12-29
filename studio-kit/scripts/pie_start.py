# Chowbell Games playbook script: pie_start.py
# Start play-in-editor.
# Paths are placeholders (<PROJECT_DIR> etc.): edit them for your machine.
import unreal
unreal.PerformanceService.set_background_throttling(False)
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).editor_request_begin_play(); print('begin')
