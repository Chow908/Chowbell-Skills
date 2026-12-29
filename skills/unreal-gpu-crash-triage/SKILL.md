---
name: unreal-gpu-crash-triage
description: "[Any Unreal 5] Use when an Unreal game or editor crashes (GPU crashed, D3D device removed, or any crash) and you need the cause from the crash folder and logs."
---
Example: these steps were written while making Slendy's Tendies and Dark Gloom.

# GPU / crash triage

1. Find the newest folder: `Saved/Crashes/UECC-Windows-*` (sort by LastWriteTime; there are many old ones). It holds `<Log>.log` (copy of the session log), `CrashContext.runtime-xml`, `UEMinidump.dmp`, `Breadcrumbs_RHIThread_0.txt`, and for GPU crashes `D3D12.0.<date>.nv-gpudmp`.
2. In the copied log grep: `GPU crash detected|Device 0 Removed|Active GPU breadcrumbs|Aftermath|Page Fault|Active Shaders|Function =`.
   - `DXGI_ERROR_DEVICE_HUNG` + Aftermath `Status: Timeout` = a shader ran longer than the Windows TDR limit (about 2 s by default), not a code bug in the project.
   - `Active Shaders ... Function = X` names the shader; the breadcrumb tree shows which render pass was active (e.g. VirtualShadowMapProjection under RenderDeferredLighting/Lights).
   - A page fault with an address points at bad resources/driver; "No information on faulting address" does not.
3. Look at what the game did just before (last ~40 log lines) and at warnings such as `[VSM] Non-Nanite Marking Job Queue overflow`.
4. Check the session start time vs the crash time and the map to see whether it was the standalone game (PlayGame.bat) or the editor.
5. Mitigations, cheapest first: remove wasted shadow casters (lights with `cast_shadows` on but negligible intensity), cut shadow-casting rect/spot lights, check Lumen/VSM cvars, update the NVIDIA driver, raise Windows TDR (`HKLM\SYSTEM\CurrentControlSet\Control\GraphicsDrivers` `TdrDelay`, admin + reboot: the project lead's decision only).
6. Record it in the vault (a playtest-feedback to-do note) with the crash folder name.

Past case: 2026-11-22 tutorial garage, VirtualShadowMapProjection hang; fixed by disabling shadows on the intensity-2 `sky-fill-exterior` directional light in L_Tutorial. Not proven; watch for recurrence.
