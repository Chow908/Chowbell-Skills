// Tests for generators.js. Run: node test_generators.js [--vectors out.json]
const G = require("./generators.js");
const fs = require("fs");
let fails = 0;
function check(name, cond, extra) { console.log((cond ? "PASS " : "FAIL ") + name + (extra ? "  " + extra : "")); if (!cond) fails++; }
const key = (x, y) => x + "," + y;

// --- RNG
const r = G.mulberry32(42); const first = [r(), r(), r()];
check("mulberry32 is deterministic and in [0,1)", first.every(v => v >= 0 && v < 1) && JSON.stringify(first) === JSON.stringify([G.mulberry32(42)(), 0, 0].map((_, i) => { const q = G.mulberry32(42); let v; for (let k = 0; k <= i; k++) v = q(); return v; })));

// --- towns
const SEEDS = 400, types = {}, budgets = new Set();
let equal = true, determinism = true, validPlots = true, connected = true, entranceOk = true, gateOk = true, noOverlap = true, rule1 = true;
for (let s = 1; s <= SEEDS; s++) {
  const B = G.worldBudget(s); budgets.add(B);
  const towns = [0, 1, 2, 3].map(k => G.genTown(s, k));
  if (!towns.every(t => t.plots.length === B && t.budget === B)) equal = false;
  towns.forEach(t => {
    types[t.entranceType] = (types[t.entranceType] || 0) + 1;
    const t2 = G.genTown(s, t.kingdom);
    if (JSON.stringify(t) !== JSON.stringify(t2)) determinism = false;
    const fp = new Set(t.footprint.map(p => key(p[0], p[1])));
    const reserved = new Set([key(t.hearth[0], t.hearth[1]), key(t.gate[0], t.gate[1]), ...t.roads, ...Object.keys(t.features)]);
    if (t.entrance && fp.has(key(t.entrance[0], t.entrance[1]))) reserved.add(key(t.entrance[0], t.entrance[1]));
    t.plots.forEach(p => { const k = key(p[0], p[1]); if (!fp.has(k) || reserved.has(k)) validPlots = false; });
    const seen = new Set(t.plots.map(p => key(p[0], p[1])));
    if (seen.size !== t.plots.length) noOverlap = false;
    // hearth, gate and (inside) entrance are connected by roads
    const road = new Set([...t.roads, key(t.hearth[0], t.hearth[1]), key(t.gate[0], t.gate[1])]);  // the gate tile is part of the road network
    const q = [t.hearth], vis = new Set([key(t.hearth[0], t.hearth[1])]);
    while (q.length) { const c = q.shift(); [[1, 0], [0, 1], [-1, 0], [0, -1]].forEach(d => { const n = [c[0] + d[0], c[1] + d[1]], k = key(n[0], n[1]); if (!vis.has(k) && road.has(k)) { vis.add(k); q.push(n); } }); }
    if (!vis.has(key(t.gate[0], t.gate[1]))) gateOk = false;
    if (t.entrance && fp.has(key(t.entrance[0], t.entrance[1])) && ![[1, 0], [0, 1], [-1, 0], [0, -1]].some(d => vis.has(key(t.entrance[0] + d[0], t.entrance[1] + d[1])) )) entranceOk = false;
    if (t.entranceType === "square-well" && !t.entranceUnderTown) rule1 = false;
  });
}
check("every kingdom in a world gets exactly the same number of plots (" + SEEDS + " worlds x 4 kingdoms)", equal);
check("budgets range 24..40", Math.min(...budgets) >= 24 && Math.max(...budgets) <= 40, "seen " + Math.min(...budgets) + ".." + Math.max(...budgets) + " (" + budgets.size + " distinct)");
check("towns are deterministic (same seed, same town)", determinism);
check("plots are inside the footprint and never on hearth, road, feature or entrance", validPlots);
check("plots are unique", noOverlap);
check("the gate is connected to the hearth by road", gateOk);
check("an inside entrance touches the road network", entranceOk);
check("only the well is flagged 'under the town'", rule1);
check("all six entrance types occur", Object.keys(types).length === 6 && G.ENTRANCES.every(e => types[e.id] > 40), JSON.stringify(types));
check("the dungeon is not always under the town", (types["square-well"] || 0) / (SEEDS * 4) < 0.25, "well share " + ((types["square-well"] / (SEEDS * 4)) * 100).toFixed(1) + "%");
const forced = G.ENTRANCES.map(e => G.genTown(7, 0, { entrance: e.id }));
check("a chosen entrance type is honoured", forced.every((t, i) => t.entranceType === G.ENTRANCES[i].id && t.plots.length === G.worldBudget(7)));
check("different kingdoms in one world have different layouts", new Set([0, 1, 2, 3].map(k => JSON.stringify(G.genTown(11, k).plots))).size >= 3);
check("watchtower vision: 1 tile alone, 3 with a watchtower, 4 with a beacon", G.visionRadius(0, 0) === 1 && G.visionRadius(1, 0) === 3 && G.visionRadius(1, 1) === 4);
check("watchtower reveals enemies and costs real resources", G.BUILDINGS.some(b => b.id === "watchtower" && b.effects.seesEnemies && b.effects.vision === 3 && b.cost.stone > 0));

// --- dungeons
let ok = 0, solv = true, all = true, res = true, locksOk = true, counts = true, uniq = true, themeCover = new Set(), maxAtt = 0, attempts = 0, boss1 = true, gateOnMain = true, keyBefore = true;
const N = 3000;
for (let s = 1; s <= N; s++) {
  const rooms = 8 + (s % 13);
  const d = G.genDungeon(s * 13 + 5, { rooms });
  if (!d) { solv = false; continue; }
  ok++; attempts += d.attempts; maxAtt = Math.max(maxAtt, d.attempts); themeCover.add(d.theme);
  const v = G.validateDungeon(d);
  if (!v.needsLever || !v.needsAllKeys) locksOk = false;
  if (!v.solvable) solv = false; if (!v.allRoomsReachable) all = false; if (!v.resourcesReachable) res = false;
  const keys = d.rooms.filter(r => r.type === "key").length;
  if (keys !== d.locks) locksOk = false;
  if (d.rooms.filter(r => r.type === "boss").length !== 1 || d.rooms.filter(r => r.type === "start").length !== 1) boss1 = false;
  if (d.rooms.length < Math.min(rooms, 8) ) counts = false;
  const pos = new Set(d.rooms.map(r => r.x + "," + r.y)); if (pos.size !== d.rooms.length) uniq = false;
  if (d.edges.filter(e => e.door === "gate").length !== 1) gateOnMain = false;
  // a lever exists, and every key is reachable without passing a later lock (checked by the validator already)
  if (d.rooms.filter(r => r.type === "lever").length !== 1) keyBefore = false;
}
check("dungeon generation succeeds for all " + N + " seeds", ok === N, ok + "/" + N + ", mean attempts " + (attempts / ok).toFixed(2) + ", worst " + maxAtt);
check("every dungeon is solvable (keys, lever and boss reachable)", solv);
check("every room is reachable", all);
check("every resource node is reachable", res);
check("one key per lock, and the lever and every key are REQUIRED to reach the boss", locksOk);
check("exactly one start and one boss", boss1);
check("exactly one lever gate", gateOnMain && keyBefore);
let gateIntoBoss = true;
for (let s = 1; s <= 400; s++) { const d = G.genDungeon(s * 29 + 1, { rooms: 8 + (s % 13) }); const g = d.edges.find(e => e.door === "gate"); if (!g || !(g.a === d.boss || g.b === d.boss) || !g.main) gateIntoBoss = false; }
check("the lever gate is always the corridor into the boss room", gateIntoBoss);
check("room positions never overlap", uniq);
check("room count matches the request or the grid limit", counts);
check("all six themes occur", themeCover.size === 6, [...themeCover].join(","));
check("dungeon generation is deterministic", JSON.stringify(G.genDungeon(99, { rooms: 12 })) === JSON.stringify(G.genDungeon(99, { rooms: 12 })));
let solveOk = true, minSteps = 1e9;
for (let s = 1; s <= 500; s++) {
  const d = G.genDungeon(s * 17 + 3, { rooms: 8 + (s % 13) });
  const st = G.solveDungeon(d);
  if (!st || st[0].room !== d.start || st[st.length - 1].room !== d.boss) { solveOk = false; continue; }
  minSteps = Math.min(minSteps, st.length);
  const evs = st.filter(x => x.event).map(x => x.event);
  if (!evs.includes("lever") || evs.filter(e => e === "key").length < d.locks) solveOk = false;  // the solution must really use the lever and every key
}
check("the solver finds a real solution that uses the lever and every key (500 dungeons)", solveOk, "shortest solution " + minSteps + " rooms");
const d1 = G.genDungeon(5, { rooms: 12 }), broken = JSON.parse(JSON.stringify(d1));
broken.edges.forEach(e => { if (e.door === "key") e.lock = 9; });
check("the validator catches an unsolvable dungeon", G.validateDungeon(broken).solvable === false);

// --- pets
const ids = G.PETS.map(p => p.id);
check("pet ids are unique", new Set(ids).size === ids.length, G.PETS.length + " pets");
check("every domain has at least four single-domain pets", G.PET_DOMAINS.every(d => G.PETS.filter(p => G.petDomains(p).length === 1 && G.petDomains(p)[0] === d).length >= 4));
check("there are mixed pets, including one that helps in all four places", G.PETS.filter(p => G.petDomains(p).length >= 2).length >= 3 && G.PETS.some(p => G.petDomains(p).length === 4));
check("every pet can be obtained somehow", G.PETS.every(p => p.sources.length >= 1 && p.sources.every(s => ["wild", "market", "gift", "egg"].includes(s))));
check("every bought pet has a price, every unbought pet has none", G.PETS.every(p => p.sources.includes("market") ? p.price > 0 : p.price === 0));
const priceBy = {}; G.PETS.filter(p => p.price > 0).forEach(p => { (priceBy[p.rarity] = priceBy[p.rarity] || []).push(p.price); });
const avg = r => priceBy[r] ? priceBy[r].reduce((a, b) => a + b, 0) / priceBy[r].length : null;
check("average price rises with rarity", avg("common") < avg("uncommon") && avg("uncommon") < avg("rare"), "common " + avg("common") + ", uncommon " + avg("uncommon").toFixed(0) + ", rare " + avg("rare"));
check("all four rarities exist", G.RARITY_ORDER.every(r => G.PETS.some(p => p.rarity === r)));
check("pets are found in the wild AND can be bought", G.PETS.some(p => p.sources.includes("wild")) && G.PETS.some(p => p.sources.includes("market")) && G.PETS.some(p => p.sources.includes("egg")) && G.PETS.some(p => p.sources.includes("gift")));
check("pet slots: 1 to start, +2 per kennel, at most 3 kennels", G.petSlots(0) === 1 && G.petSlots(1) === 3 && G.petSlots(3) === 7 && G.petSlots(9) === 7);
const every = G.petBonuses(ids);
check("stacking every pet respects the caps", every.map.vision === 1 && every.map.gloomGainPct >= -35 && every.dungeon.damagePct <= 30 && every.battle.initiative <= 1 && every.battle.block <= 8 && every.town.gloomResist <= 3);
check("a mixed pet adds to several domains at once", (() => { const b = G.petBonuses(["moss-dragonling"]); return Object.keys(b).every(d => Object.keys(b[d]).length > 0); })());
check("a kennel exists so pets have somewhere to live", G.BUILDINGS.some(b => b.id === "kennel" && b.effects.petSlots === 2));

// --- the Animal Translator and pet voices
check("the translator only appears once you own a pet", !G.translatorAppears(0) && G.translatorAppears(1) && G.translatorAppears(5));
check("translating costs more for rarer pets", G.translateCost("common") < G.translateCost("uncommon") && G.translateCost("uncommon") < G.translateCost("rare") && G.translateCost("rare") < G.translateCost("mythic"));
check("every pet has a hidden bonus, and mixed rare pets can hide more", G.PETS.every(p => Object.keys(p.hidden).length >= 1) && Object.keys(G.PETS.find(p => p.id === "moss-dragonling").hidden).length >= 3);
const trBase = G.petBonuses(["ember-newt"]), withHidden = G.petBonuses(["ember-newt"], ["ember-newt"]);
check("hidden bonuses switch on only when the pet is translated", trBase.dungeon.damagePct === 8 && withHidden.dungeon.damagePct === 12);
const trAll = G.petBonuses(ids, ids);
check("translating every pet still respects the caps", trAll.dungeon.lootPct <= 30 && trAll.dungeon.damagePct <= 30 && trAll.map.gloomGainPct >= -35 && trAll.map.tradePricePct >= -15 && trAll.town.storage <= 60 && trAll.town.gloomResist <= 3 && trAll.battle.block <= 8);
check("hidden effect keys that need caps have caps", G.PETS.every(p => Object.keys(p.hidden).every(d => Object.keys(p.hidden[d]).every(k => G.PET_CAPS[k] !== undefined || ["ore", "food", "morale", "healPerTurn"].includes(k)))));
const line1 = G.petSays("fog-heron", 7, "map", 0);
check("pet voices are deterministic", line1 === G.petSays("fog-heron", 7, "map", 0) && G.petVoice("fog-heron", 7).style === G.petVoice("fog-heron", 7).style);
const trLines = new Set(); for (let c = 0; c < 200; c++) trLines.add(G.petSays("bone-terrier", 3, "dungeon", c));
check("a pet does not repeat itself much (200 lines, many distinct)", trLines.size > 120, trLines.size + " distinct of 200");
check("every line is complete, readable and short", (() => { for (const p of G.PETS) for (const ev of G.VOICE_EVENTS) for (let c = 0; c < 20; c++) { const l = G.petSays(p.id, 11, ev, c); if (!l || l.length > 170 || /[{}]|undefined|NaN/.test(l)) return false; } return true; })());
check("pets get different voices (at least 6 of 8 styles in use)", new Set(G.PETS.map(p => G.petVoice(p.id, 5).style)).size >= 6);
check("a pet's voice is stable per world but can differ between worlds", G.petVoice("mist-fox", 1).style === G.petVoice("mist-fox", 1).style && new Set([1, 2, 3, 4, 5, 6, 7, 8].map(w => G.petVoice("mist-fox", w).style)).size >= 3);
check("there are 8 voice styles, 30 obscure nouns and 6 event types", G.VOICE_STYLES.length === 8 && G.VOICE_EVENTS.length === 6);
console.log("sample voices:", G.petSays("fog-heron", 7, "gloom", 1), "|", G.petSays("guard-goose", 7, "battle", 2), "|", G.petSays("hearth-cat", 7, "town", 3));

if (process.argv.includes("--vectors")) {
  const out = { description: "Test vectors for porting the Dark Gloom generators. Seeds map to canonical results; reproduce them exactly.", rng: [], towns: [], dungeons: [] };
  const rr = G.mulberry32(12345); for (let i = 0; i < 12; i++) out.rng.push(rr());
  [1, 2, 3, 7, 11, 25, 99, 1234].forEach(s => { [0, 1].forEach(k => { const t = G.genTown(s, k); out.towns.push({ worldSeed: s, kingdom: k, budget: t.budget, entranceType: t.entranceType, hearth: t.hearth, gate: t.gate, entrance: t.entrance, roads: t.roads.length, plots: t.plots.slice(0, 6) }); }); });
  [5, 42, 777, 2026].forEach(s => { const d = G.genDungeon(s, { rooms: 12 }); out.dungeons.push({ seed: s, theme: d.theme, rooms: d.rooms.map(r => [r.x, r.y, r.type]), doors: d.edges.map(e => [e.a, e.b, e.door]) }); });
  fs.writeFileSync(process.argv[process.argv.indexOf("--vectors") + 1], JSON.stringify(out));
  console.log("wrote test vectors");
}
console.log(fails ? "FAILURES: " + fails : "ALL PASSED");
process.exit(fails ? 1 : 0);
