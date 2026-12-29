---
name: unreal-editor-python-over-http
description: "[Any Unreal 5] Use to run Python inside an open Unreal editor from the shell when the MCP tools are not attached, plus the Python API gotchas we hit. On 5.9 the built-in MCP's execute_python usually covers this."
---

# Python in the editor over HTTP

Example: these calls were checked on Unreal 5.8 while making Slendy's Tendies.

Use this when the editor is open and the usual tool channel is not attached. On an editor that already runs Python through its built-in tools, use that channel instead.

## Always
1. Confirm which editor and which project are open before you send code.
2. Run a read first. A write goes in one script, then you save on purpose.
3. Read the return value and the editor log. A call that returns nothing may have failed quietly.
4. Do not assume a function's argument order matches a blog post. Check it on this editor version once, then write the call with keywords where the API allows it.

## API habits that travel
- Editor-world actors and play-world actors are different lists. A script that edits the open map must say which world it means.
- Asset work waits until Play In Editor has stopped. Creating an asset during play often returns nothing.
- Save dirty packages and check that the package file's time changed. A transform on some map types does not mark the actor dirty by itself.

