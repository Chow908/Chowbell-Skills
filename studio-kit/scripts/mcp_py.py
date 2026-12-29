# Chowbell Games playbook script: mcp_py.py
# Run a Python file inside the open Unreal editor over the MCP HTTP endpoint (works when MCP tools detach).
# Paths are placeholders (<PROJECT_DIR> etc.): edit them for your machine.
"""Run a Python file inside the open Unreal editor through its MCP HTTP endpoint (Claude, 2026-11-22).
Used when the editor tools are not attached to the Claude session (after an editor restart).
    python mcp_py.py script.py            # runs the file's code with auto_save=false and prints the tool output
"""
import sys, json, urllib.request

URL = "http://<your-editor-host>:<port>/mcp"
HDR = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}


def post(body, sid=None, timeout=600):
    h = dict(HDR)
    if sid:
        h["Mcp-Session-Id"] = sid
    req = urllib.request.Request(URL, data=json.dumps(body).encode(), headers=h, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read().decode("utf-8", "replace")
        return r.headers.get("Mcp-Session-Id"), raw


def parse(raw):
    raw = raw.strip()
    if raw.startswith("event:") or raw.startswith("data:"):
        lines = [l[5:].strip() for l in raw.splitlines() if l.startswith("data:")]
        raw = lines[-1] if lines else "{}"
    return json.loads(raw)


def main():
    code = open(sys.argv[1], encoding="utf-8").read()
    sid, _ = post({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "claude-py", "version": "1"}}})
    try:
        post({"jsonrpc": "2.0", "method": "notifications/initialized"}, sid)
    except Exception:
        pass
    _, raw = post({"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "execute_python_code", "arguments": {"code": code, "auto_save": False}}}, sid)
    j = parse(raw)
    if "error" in j:
        print("RPCERR", json.dumps(j["error"])[:2000]); return
    txt = "".join(c.get("text", "") for c in j["result"].get("content", []))
    try:
        t = json.loads(txt)
        print(t.get("output", "") if t.get("success", True) else "FAILED: " + str(t.get("error_message", txt))[:3000])
    except Exception:
        print(txt[:4000])


main()
