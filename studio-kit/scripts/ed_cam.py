# Chowbell Games playbook script: ed_cam.py
# Move the editor camera and capture a screenshot.
# Paths are placeholders (<PROJECT_DIR> etc.): edit them for your machine.
"""python ed_cam.py x y z pitch yaw out.png : move the editor viewport camera and save a capture (works when the mcp__unreal tools are not attached)."""
import sys, re, shutil
src = open("<PROJECT_DIR>/Scripts/claude/mcp_py.py", encoding="utf-8").read().replace("\nmain()", "\n")
ns = {}; exec(compile(src, "mcp_py", "exec"), ns); post, parse = ns["post"], ns["parse"]
x, y, z, pi, ya = (float(a) for a in sys.argv[1:6]); out = sys.argv[6]; src_kind = sys.argv[7] if len(sys.argv) > 7 else "editor"
sid, _ = post({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "cam", "version": "1"}}})
try: post({"jsonrpc": "2.0", "method": "notifications/initialized"}, sid)
except Exception: pass
if src_kind == "editor":
    code = "import unreal\nunreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).set_level_viewport_camera_info(unreal.Vector(%f,%f,%f),unreal.Rotator(0,%f,%f))\nprint('ok')" % (x, y, z, pi, ya)
    post({"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "execute_python_code", "arguments": {"code": code, "auto_save": False}}}, sid)
    import time; time.sleep(2.5)
_, raw = post({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "capture_image", "arguments": {"source": src_kind}}}, sid)
j = parse(raw); txt = "".join(c.get("text", "") for c in j.get("result", {}).get("content", []) if c.get("type") == "text")
m = re.search(r'"file_path"\s*:\s*"([^"]+)"', txt); shutil.copy(m.group(1), out); print("saved", out)
