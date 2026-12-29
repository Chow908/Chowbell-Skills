# What a headless editor test proved

Example: names of games, maps and characters in this note are from one project. Use the method on your own Unreal game. Do not treat that project as yours.

On 2026-11-29 we ran a small, throwaway technical spike on **Unreal Engine 5.9.0 (Preview 2 build, `++UE5+Release-5.9`)** before committing to build Dark Gloom on it. It ran headless (`UnrealEditor-Cmd`, no rendering) in a disposable content-only project, at low priority, while another editor was open on the same machine.

## Proven
| Check | Result |
|---|---|
| Engine starts a new content-only project with 13 plugins enabled | Yes: PCG, MassGameplay, StateTree, GameplayStateTree, SmartObjects, GameplayAbilities, EnhancedInput, CommonUI, PythonScriptPlugin, EditorScriptingUtilities, ModelContextProtocol, ToolsetRegistry, EditorToolset |
| Python scripting | Python 3.11.8 runs through the commandlet (`-ExecutePythonScript`) |
| Gameplay systems exposed to Python | PCG graph and component, StateTree, Mass entity config, input assets, Gameplay Effects, Niagara, Level Sequence, Data Tables: all present |
| Epic's MCP and toolsets | The Model Context Protocol classes and dozens of `*Toolset` classes (actors, assets, behaviour trees, blueprints, ability system and more) are loaded |
| Creating assets from script | A PCG graph was created. Data assets can be created (see the warning below) |
| Spawning actors in bulk | 500 static-mesh actors spawned in the editor world in 1.35 seconds |
| **Deterministic generation across engines** | The mulberry32 random-number generator written in Python inside Unreal matches the JavaScript reference **exactly** on all 12 published test vectors, so the generators in our playbook can be ported with identical results |

## Found (things to know)
- **The MCP server starts by itself** when the Model Context Protocol plugin is enabled, and it uses port **8000** by default. If another editor already owns that port, the second one logs `HttpListener unable to bind to <your-editor-host>:<port>` and its MCP server does not start. Set a different port in *Editor Preferences, Plugins, Model Context Protocol* if you run two editors.
- **Do not create a bare `PrimaryDataAsset`.** It is abstract, and creating one raises an engine ensure ("Class which was marked abstract was trying to be loaded"). Make a concrete subclass (C++ or Blueprint) for your data assets.
- Running a second engine version in parallel works, but plan for memory: the machine here had about 8 GB free with a 6 GB editor already open.
- A harmless warning appears when the project's `Content` folder does not exist yet.

## Not proven yet
- **Horde performance at runtime.** The test had no rendering and no game loop. We still need a runtime test of hundreds to thousands of enemies on screen, which needs the machine free.
- **VibeUE on 5.9.** It was built for 5.8, and we did not test a 5.9 build.
- **A live Claude session driving the 5.9 editor over MCP.** The server could not start here because of the port clash above.
- **A C++ build.** The spike was content-only.

## Reading
Confidence for Unreal feasibility moved from 3 to 5 out of 10. 
