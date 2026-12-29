# Chowbell Games playbook script: pie_cap.py
# Teleport the PIE pawn and capture a frame.
# Paths are placeholders (<PROJECT_DIR> etc.): edit them for your machine.
"""python pie_cap.py x y z pitch yaw out.png [wait_s]: teleport the PIE pawn, aim, wait, capture the game viewport."""
import sys, re, shutil, time
src = open("<PROJECT_DIR>/Scripts/claude/mcp_py.py", encoding="utf-8").read().replace("\nmain()", "\n")
ns = {}; exec(compile(src, "mcp_py", "exec"), ns); post, parse = ns["post"], ns["parse"]
x, y, z, pi, ya = (float(a) for a in sys.argv[1:6]); out = sys.argv[6]; wait = float(sys.argv[7]) if len(sys.argv) > 7 else 1.5
sid, _ = post({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "pc", "version": "1"}}})
try: post({"jsonrpc": "2.0", "method": "notifications/initialized"}, sid)
except Exception: pass
code = "import unreal\nw=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()\npc=unreal.GameplayStatics.get_player_controller(w,0)\np=pc.get_controlled_pawn()\np.set_actor_location(unreal.Vector(%f,%f,%f),False,True)\npc.set_control_rotation(unreal.Rotator(0,%f,%f))\nprint('tp')" % (x, y, z, pi, ya)
post({"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "execute_python_code", "arguments": {"code": code, "auto_save": False}}}, sid)
time.sleep(wait)
_, raw = post({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "capture_image", "arguments": {"source": "game"}}}, sid)
j = parse(raw); txt = "".join(c.get("text", "") for c in j.get("result", {}).get("content", []) if c.get("type") == "text")
m = re.search(r'"file_path"\s*:\s*"([^"]+)"', txt); shutil.copy(m.group(1), out); print("saved", out)
