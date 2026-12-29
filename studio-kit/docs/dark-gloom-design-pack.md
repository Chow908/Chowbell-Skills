# Design pack for an Unreal game

Example: names of games, maps and characters in this note are from one project. Use the method on your own Unreal game. Do not treat that project as yours.

The rules below are one game's design, kept as a worked example of a deterministic town, dungeon and pet generator. They are not your game. Replace the numbers, names and seeds. The playable example site is https://darkgloom.chowbellgames.com/.

## What you get
- `playbook/reference/generators.js`: one dependency-free file with the town, dungeon, pet and building rules (MIT).
- `playbook/reference/test_generators.js`: the tests (`node test_generators.js`). They check, over thousands of seeds, that towns give every kingdom equal plots, that dungeons are solvable with the lever and every key required, and that pet data is consistent.
- `playbook/reference/testvectors.json`: results to reproduce when you port the code to C++ or Blueprints.

## The rules in one page
**Towns.** `genTown(worldSeed, kingdom)`. The world seed fixes a budget of 24 to 40 free plots, the same for every kingdom. Each kingdom gets its own footprint grown from the hearth, a gate on the edge, roads joining gate, hearth and entrance, features that block building, and one of six dungeon entrances (well in the square, cliff gate, cave beyond the wall, graveyard crypt, sinkhole, ruin across a river). Surplus ground becomes open green space so the plot count is exact.

**Sight.** 1 tile alone, 3 with a watchtower (and enemies are visible), 4 with a beacon.

**Dungeons.** `genDungeon(seed, {rooms, theme})`. A main path from start to boss, side branches, one or two key doors on the main path, a lever gate into the boss room, trap corridors on side routes, spawner rooms, resource nodes and treasure. The generator rejects any dungeon where the boss is unreachable, a room is unreachable, or the lever or any key is not actually required. `solveDungeon(d)` returns a shortest solution, which doubles as an automated test player.

**Pets.** Nineteen pets that help in the dungeon, on the map, in the town, in battle, or in a mix. Slots: 1 plus 2 per kennel (three kennels at most). `petBonuses(ids)` sums the effects and applies caps.

## Unreal implementation notes
- **Use your own random generator, not `FRandomStream`.** Cross-platform and cross-version determinism matters for seeds and saves. The generator uses mulberry32. In Unreal it is a few lines of unsigned 32-bit maths:

```cpp
struct FDGRandom
{
    uint32 A;
    explicit FDGRandom(uint32 Seed) : A(Seed) {}
    double Next()
    {
        A += 0x6D2B79F5u;
        uint32 T = (A ^ (A >> 15)) * (1u | A);
        T = (T + ((T ^ (T >> 7)) * (61u | T))) ^ T;
        return double(T ^ (T >> 14)) / 4294967296.0;
    }
    int32 Int(int32 N) { return int32(FMath::FloorToDouble(Next() * N)); }
};
```

  We verified the same formula in Unreal's Python (5.9) against the JavaScript reference: all 12 published values matched exactly. Check your C++ against `testvectors.json` the same way.
- **Data-driven design.** Put buildings, pets, themes and room templates in data assets, not code. Make a concrete subclass of `UPrimaryDataAsset` (for example `UDGBuildingDef`). Do not create a bare `PrimaryDataAsset`: it is abstract and raises an engine ensure.
- **Where the generators live.** A `UGameInstanceSubsystem` that owns the world seed and exposes `GenerateTown` and `GenerateDungeon`. Keep them pure functions of a seed so saves only store the seed and the player's changes.
- **Dressing the output.** Feed the plot list into a PCG graph to place props and foliage, and use level instances or room templates for dungeon rooms. Keep gameplay rules in data, and dressing in PCG.
- **Run the tests in Unreal.** Write an automation test that loads `testvectors.json` and replays each seed.
- **Mass entities, Gameplay Ability System, StateTree and PCG** are all present in UE 5.9 Preview 2 (see the spike findings document). Hordes at runtime are not yet proven.
- **MCP:** if you run two editors, change the Model Context Protocol port, or the second one cannot start its server.

## Licence
MIT for the code (see `playbook/LICENSE`). The design text is free to use and adapt.
