# Chowbell Games playbook script: tp_only.py
# Teleport the pawn without capturing.
# Paths are placeholders (<PROJECT_DIR> etc.): edit them for your machine.
"""python tp_only.py x y z pitch yaw : teleport the PIE pawn only."""
import sys
src = open("<PROJECT_DIR>/Scripts/claude/mcp_py.py", encoding="utf-8").read().replace("\nmain()", "\n"); ns = {}; exec(compile(src, "m", "exec"), ns); post = ns["post"]
x, y, z, pi, ya = (float(a) for a in sys.argv[1:6])
sid, _ = post({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "tp", "version": "1"}}})
try: post({"jsonrpc": "2.0", "method": "notifications/initialized"}, sid)
except Exception: pass
code = "import unreal\nw=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()\npc=unreal.GameplayStatics.get_player_controller(w,0)\npc.get_controlled_pawn().set_actor_location(unreal.Vector(%f,%f,%f),False,True)\npc.set_control_rotation(unreal.Rotator(0,%f,%f))\nunreal.SystemLibrary.execute_console_command(w,'log LogAudio VeryVerbose')\nprint('tp')" % (x, y, z, pi, ya)
post({"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "execute_python_code", "arguments": {"code": code, "auto_save": False}}}, sid); print("tp done")
