/* Dark Gloom reference generators: procedural hearth towns and dungeons.
 * Copyright (c) 2026 Chowbell Games. Released under the MIT License (see LICENSE next to this file).
 * Pure functions, no dependencies, fully deterministic: the same seed gives the same result on every machine.
 * Works in a browser (global DarkGloomGen) and in Node (module.exports). Port it to C++ using the test vectors.
 *
 * TOWNS    genTown(worldSeed, kingdom, opts)  -> a town footprint with a hearth, gate, roads, a dungeon entrance and exactly
 *          `budget` free building plots. The budget comes from the world seed, so every kingdom in a world gets the same.
 * DUNGEONS genDungeon(seed, opts)             -> a room graph with locked doors, keys, a lever gate, traps, spawners,
 *          resource nodes, treasure and a boss, checked for solvability by validateDungeon().
 */
(function (root) {
  'use strict';

  // ---------------------------------------------------------------- random numbers (mulberry32, 32-bit)
  function mulberry32(a) {
    return function () {
      a |= 0; a = a + 0x6D2B79F5 | 0;
      var t = Math.imul(a ^ a >>> 15, 1 | a);
      t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
      return ((t ^ t >>> 14) >>> 0) / 4294967296;
    };
  }
  function rint(rng, n) { return Math.floor(rng() * n); }
  function key(x, y) { return x + ',' + y; }
  var DIRS = [[1, 0], [0, 1], [-1, 0], [0, -1]];
  function byYX(a, b) { return a[1] - b[1] || a[0] - b[0]; }
  function nbrs(x, y) { return DIRS.map(function (d) { return [x + d[0], y + d[1]]; }); }

  // ---------------------------------------------------------------- towns
  var ENTRANCES = [
    { id: 'square-well', name: 'Well shaft in the square', under: true, blurb: 'The dungeon is right under the town. A shaft opens beside the hearth.' },
    { id: 'cliff-gate', name: 'Gate in the cliff', under: false, blurb: 'A carved gate in the cliff at the edge of town. Cliff tiles cannot be built on.' },
    { id: 'beyond-the-wall', name: 'Cave beyond the wall', under: false, blurb: 'Outside the walls on the far side from the gate. A short walk, and unprotected.' },
    { id: 'graveyard-crypt', name: 'Crypt in the graveyard', under: false, blurb: 'A crypt door at the town edge, ringed by graves that cannot be built on.' },
    { id: 'sinkhole', name: 'Sinkhole in the fields', under: false, blurb: 'The ground collapsed inside the town. Collapsed tiles cannot be built on.' },
    { id: 'riverside-ruin', name: 'Ruin across the river', under: false, blurb: 'A ruin on the far bank. One bridge connects it; river tiles cannot be built on.' }
  ];

  /* Buildings worth having now AND later. `plots` = tiles used. `effects` are the rules the game reads. */
  var BUILDINGS = [
    { id: 'watchtower', name: 'Watchtower', plots: 1, cost: { stone: 20, ore: 5 }, effects: { vision: 3, seesEnemies: true }, note: 'See 3 travel tiles around the town instead of 1, and see enemies that far out.' },
    { id: 'beacon', name: 'Beacon', plots: 1, cost: { stone: 30, coin: 20 }, requires: 'watchtower', effects: { vision: 4, warnsOfArmies: true }, note: 'Upgrade: 4 tiles, plus an early warning when a rival army leaves its border.' },
    { id: 'warding-lanterns', name: 'Warding lanterns', plots: 1, cost: { ore: 10, food: 5 }, effects: { gloomResist: 2 }, note: 'Slows the Gloom around the town and on short trips.' },
    { id: 'road', name: 'Road', plots: 1, cost: { stone: 10 }, effects: { travelSpeed: 1.25 }, note: 'Faster travel out of town toward the nearest tile.' },
    { id: 'granary', name: 'Granary', plots: 2, cost: { stone: 15, food: 10 }, effects: { storage: 60 }, note: 'Protects stored food from raids.' },
    { id: 'mine-house', name: 'Mine house', plots: 2, cost: { stone: 20 }, effects: { dungeonHarvest: 1.5 }, note: 'Villagers harvest cleared dungeons faster.' },
    { id: 'barracks', name: 'Barracks', plots: 2, cost: { stone: 25, food: 15 }, effects: { reinforcements: 2 }, note: 'More troops to send to the fronts.' },
    { id: 'kennel', name: 'Kennel', plots: 2, cost: { stone: 20, food: 10 }, effects: { petSlots: 2 }, note: 'Room for two more pets. Build up to three.' },
    { id: 'market', name: 'Market', plots: 2, cost: { stone: 20, coin: 10 }, effects: { tradeSlots: 1 }, note: 'Lets you run one more trade deal.' }
  ];
  var BASE_VISION = 1;
  function visionRadius(towerCount, beaconCount) { return beaconCount > 0 ? 4 : (towerCount > 0 ? 3 : BASE_VISION); }

  function worldBudget(worldSeed) { return 24 + rint(mulberry32(worldSeed >>> 0), 17); }  // 24..40 plots, identical for every kingdom

  function genTown(worldSeed, kingdom, opts) {
    opts = opts || {};
    var budget = worldBudget(worldSeed);
    var rng = mulberry32((worldSeed * 31 + kingdom * 7919 + 17) >>> 0);
    var type = opts.entrance || ENTRANCES[rint(rng, ENTRANCES.length)].id;
    var W = 22, H = 18, hx = 11, hy = 9;
    var F = new Map(); F.set(key(hx, hy), [hx, hy]);
    function inb(x, y) { return x >= 1 && y >= 1 && x < W - 1 && y < H - 1; }
    function isF(x, y) { return F.has(key(x, y)); }
    function dist(t) { return Math.abs(t[0] - hx) + Math.abs(t[1] - hy); }
    function far(arr) { return arr.slice().sort(function (a, b) { return dist(b) - dist(a) || byYX(a, b); }); }

    function grow() {
      var seen = {}, u = [];
      F.forEach(function (v) {
        nbrs(v[0], v[1]).forEach(function (n) {
          var k = key(n[0], n[1]);
          if (inb(n[0], n[1]) && !F.has(k) && !seen[k]) { seen[k] = 1; u.push(n); }
        });
      });
      u.sort(byYX);
      var good = u.filter(function (n) { var c = 0; nbrs(n[0], n[1]).forEach(function (m) { if (isF(m[0], m[1])) c++; }); return c >= 2; });
      var pool = (good.length && rng() < 0.75) ? good : u;
      var n = pool[rint(rng, pool.length)];
      F.set(key(n[0], n[1]), n);
    }

    function bfs(from, to, passable) {
      var q = [from], prev = {}, seen = {}; seen[key(from[0], from[1])] = 1;
      while (q.length) {
        var c = q.shift();
        if (c[0] === to[0] && c[1] === to[1]) {
          var path = [], k = key(c[0], c[1]);
          while (k !== key(from[0], from[1])) { var p = prev[k]; path.push(p.cur); k = key(p.from[0], p.from[1]); }
          return path;  // excludes `from`, includes `to` unless `to`===from
        }
        for (var i = 0; i < 4; i++) {
          var n = [c[0] + DIRS[i][0], c[1] + DIRS[i][1]], nk = key(n[0], n[1]);
          if (!seen[nk] && isF(n[0], n[1]) && passable(n)) { seen[nk] = 1; prev[nk] = { from: c, cur: n }; q.push(n); }
        }
      }
      return null;
    }

    function layout() {
      var r = mulberry32((worldSeed * 131 + kingdom * 101 + 7) >>> 0);
      var tiles = Array.from(F.values()).sort(byYX);
      var boundary = tiles.filter(function (t) { return nbrs(t[0], t[1]).some(function (n) { return !isF(n[0], n[1]); }); });
      function extreme(dv, exclude) {
        return boundary.filter(function (t) { return !exclude || key(t[0], t[1]) !== exclude; }).sort(function (a, b) {
          var sa = a[0] * dv[0] + a[1] * dv[1], sb = b[0] * dv[0] + b[1] * dv[1];
          if (sa !== sb) return sb - sa;
          var pa = Math.abs(a[0] * dv[1] + a[1] * dv[0] - (hx * dv[1] + hy * dv[0])), pb = Math.abs(b[0] * dv[1] + b[1] * dv[0] - (hx * dv[1] + hy * dv[0]));
          return pa - pb || byYX(a, b);
        })[0];
      }
      var gd = rint(r, 4), G = extreme(DIRS[gd]), gk = key(G[0], G[1]), hk = key(hx, hy);
      var E = null, ext = [], feats = {}, bridge = null, featList = [];
      function setFeats(arr, label, max) {
        arr.filter(function (n) { var k = key(n[0], n[1]); return isF(n[0], n[1]) && k !== gk && k !== hk && (!E || k !== key(E[0], E[1])); }).slice(0, max).forEach(function (n) { feats[key(n[0], n[1])] = label; featList.push(n); });
      }
      if (type === 'square-well') {
        var c = nbrs(hx, hy).filter(function (n) { return isF(n[0], n[1]) && key(n[0], n[1]) !== gk; });
        E = c.length ? c[rint(r, c.length)] : null;
      } else if (type === 'cliff-gate') {
        var cands = boundary.filter(function (t) { return key(t[0], t[1]) !== gk && dist(t) >= 4; });
        if (!cands.length) cands = boundary.filter(function (t) { return key(t[0], t[1]) !== gk && dist(t) >= 2; });
        E = cands.length ? far(cands)[0] : null;
        if (E) setFeats(nbrs(E[0], E[1]).sort(byYX), 'cliff', 2);
      } else if (type === 'graveyard-crypt') {
        var cs = boundary.filter(function (t) { return key(t[0], t[1]) !== gk && dist(t) >= 3; });
        var fc = far(cs).slice(0, 4);
        E = fc.length ? fc[rint(r, fc.length)] : null;
        if (E) setFeats(nbrs(E[0], E[1]).sort(byYX), 'grave', 3);
      } else if (type === 'sinkhole') {
        var inner = tiles.filter(function (t) { return key(t[0], t[1]) !== gk && dist(t) >= 3 && nbrs(t[0], t[1]).every(function (n) { return isF(n[0], n[1]); }); });
        E = inner.length ? inner[rint(r, inner.length)] : (far(boundary.filter(function (t) { return key(t[0], t[1]) !== gk; }))[0] || null);
        if (E) setFeats(nbrs(E[0], E[1]).sort(byYX), 'collapse', 3);
      } else if (type === 'beyond-the-wall') {
        var od = (gd + 2) % 4, G2 = extreme(DIRS[od], gk) || G, dv = DIRS[od];
        ext = [[G2[0] + dv[0], G2[1] + dv[1]]];
        E = [G2[0] + 2 * dv[0], G2[1] + 2 * dv[1]];
        feats['gate2'] = 'gate2';
        feats[key(G2[0], G2[1])] = 'road-exit';
      } else if (type === 'riverside-ruin') {
        var vertical = gd % 2 === 0, off = (r() < 0.5 ? -2 : 2);
        var line = vertical ? hx + off : hy + off;
        var river = tiles.filter(function (t) { return (vertical ? t[0] : t[1]) === line; });
        var axis = function (t) { return Math.abs(vertical ? t[1] - hy : t[0] - hx); };
        river.sort(function (a, b) { return axis(a) - axis(b) || byYX(a, b); });
        bridge = river.length ? river[0] : null;
        var farBank = tiles.filter(function (t) { var d = (vertical ? t[0] : t[1]) - line, h = (vertical ? hx : hy) - line; return d * h < 0; });
        E = farBank.length ? far(farBank)[0] : (far(boundary.filter(function (t) { return key(t[0], t[1]) !== gk; }))[0] || null);
        river.forEach(function (t) { if (!bridge || key(t[0], t[1]) !== key(bridge[0], bridge[1])) { feats[key(t[0], t[1])] = 'river'; featList.push(t); } });
        if (E && feats[key(E[0], E[1])]) { delete feats[key(E[0], E[1])]; }
      }
      // roads override features; every road is a real path inside the footprint
      var roads = {};
      function addPath(p) { if (p) p.forEach(function (n) { var k = key(n[0], n[1]); if (k !== hk) { roads[k] = 1; delete feats[k]; } }); }
      addPath(bfs(G, [hx, hy], function () { return true; }));
      if (E && isF(E[0], E[1])) {
        addPath(bfs([hx, hy], E, function (n) { var k = key(n[0], n[1]); return !feats[k] || roads[k]; }) || bfs([hx, hy], E, function () { return true; }));
      } else if (type === 'beyond-the-wall') {
        var od2 = (gd + 2) % 4, G3 = extreme(DIRS[od2], gk) || G;
        addPath(bfs(G3, [hx, hy], function () { return true; }));
        roads[key(G3[0], G3[1])] = 1;
      }
      if (bridge) { roads[key(bridge[0], bridge[1])] = 1; delete feats[key(bridge[0], bridge[1])]; }
      var reserved = {}; reserved[hk] = 1; Object.keys(roads).forEach(function (k) { reserved[k] = 1; });
      Object.keys(feats).forEach(function (k) { reserved[k] = 1; });
      if (E && isF(E[0], E[1])) reserved[key(E[0], E[1])] = 1;
      reserved[gk] = 1;
      var plots = tiles.filter(function (t) { return !reserved[key(t[0], t[1])]; });
      var cleanFeats = {}; Object.keys(feats).forEach(function (k) { if (k !== 'gate2' && feats[k] !== 'road-exit') cleanFeats[k] = feats[k]; });
      return { tiles: tiles, G: G, E: E, ext: ext, feats: cleanFeats, bridge: bridge, roads: Object.keys(roads).sort(), plots: plots };
    }

    while (F.size < 14) grow();
    var L = layout(), guard = 0;
    while (L.plots.length < budget && guard++ < 600) { grow(); L = layout(); }
    var surplus = L.plots.length - budget, green = [];
    if (surplus > 0) {
      green = far(L.plots).slice(0, surplus);
      var gs = {}; green.forEach(function (t) { gs[key(t[0], t[1])] = 1; });
      L.plots = L.plots.filter(function (t) { return !gs[key(t[0], t[1])]; });
    }
    return {
      worldSeed: worldSeed, kingdom: kingdom, budget: budget, entranceType: type,
      entranceUnderTown: !!ENTRANCES.filter(function (e) { return e.id === type; })[0].under,
      hearth: [hx, hy], gate: L.G, entrance: L.E, external: L.ext, bridge: L.bridge,
      footprint: L.tiles, roads: L.roads, features: L.feats, green: green.sort(byYX), plots: L.plots,
      size: [W, H]
    };
  }

  // ---------------------------------------------------------------- dungeons
  var THEMES = [
    { id: 'mossy-catacomb', name: 'Mossy catacomb', enemies: ['bone crawler', 'spore wolf'], spawner: 'Bone pile', trap: 'Spike floor', boss: 'The Moth King', resource: 'Glow-moss vein', gloomHook: 'Corpses that sit up in the Gloom are only shadows.' },
    { id: 'crystal-warren', name: 'Crystal warren', enemies: ['crystal golem', 'shard bat'], spawner: 'Geode pod', trap: 'Crystal beam', boss: 'The Geode Duke', resource: 'Violet ore', gloomHook: 'Reflections in crystal show doors that are not there.' },
    { id: 'drowned-cellar', name: 'Drowned cellar', enemies: ['eel swarm', 'drowned villager'], spawner: 'Eel nest', trap: 'Rising water', boss: 'The Tide Widow', resource: 'Salt crystal', gloomHook: 'The Gloom hangs low: your lantern light lies about depth.' },
    { id: 'mirror-vault', name: 'Mirror vault', enemies: ['mimic', 'glass hound'], spawner: 'Silvered pod', trap: 'False door', boss: 'The Many-Faced', resource: 'Silver thread', gloomHook: 'Half the treasure is a hallucination. Chests may be phantoms.' },
    { id: 'fungal-cathedral', name: 'Fungal cathedral', enemies: ['spore knight', 'cap crawler'], spawner: 'Mushroom ring', trap: 'Spore burst', boss: 'The Choir Cap', resource: 'Glow-fruit bed', gloomHook: 'Spore storms thicken the Gloom and hide enemy shapes.' },
    { id: 'root-hollow', name: 'Root hollow', enemies: ['root hound', 'bark stalker'], spawner: 'Cocoon', trap: 'Grasping roots', boss: 'The Old Taproot', resource: 'Heartwood knot', gloomHook: 'Walls shift when you look away: the map you remember lies.' }
  ];
  var GW = 7, GH = 5;

  function dEdgeKey(a, b) { return a < b ? a + '|' + b : b + '|' + a; }

  function tryDungeon(seed, rooms, themeId) {
    var rng = mulberry32(seed >>> 0);
    var start = [0, rint(rng, GH)];
    var used = {}; used[key(start[0], start[1])] = 0;
    var path = [start], cur = start;
    var target = Math.max(5, Math.round(rooms * 0.55));
    while (path.length < target) {
      var opts = [[1, 0], [0, 1], [0, -1]].map(function (d) { return [cur[0] + d[0], cur[1] + d[1]]; })
        .filter(function (n) { return n[0] >= 0 && n[1] >= 0 && n[0] < GW && n[1] < GH && used[key(n[0], n[1])] === undefined; });
      if (!opts.length) break;
      var weighted = []; opts.forEach(function (n) { weighted.push(n); if (n[0] > cur[0]) weighted.push(n); });
      var nx = weighted[rint(rng, weighted.length)];
      used[key(nx[0], nx[1])] = path.length; path.push(nx); cur = nx;
    }
    if (path.length < 5) return null;
    var L = path.length;  // the real main-path length (the walk can get boxed in before the target)
    var R = path.map(function (p, i) { return { id: i, x: p[0], y: p[1], type: 'normal', main: true }; });
    var edges = [];
    for (var i = 0; i < path.length - 1; i++) edges.push({ a: i, b: i + 1, door: 'open', main: true });
    function roomAt(x, y) { for (var k = 0; k < R.length; k++) if (R[k].x === x && R[k].y === y) return R[k]; return null; }
    var bossId = R.length - 1;
    while (R.length < rooms) {
      var pairs = [];
      R.forEach(function (r) {
        if (r.id === bossId) return;
        nbrs(r.x, r.y).forEach(function (n) { if (n[0] >= 0 && n[1] >= 0 && n[0] < GW && n[1] < GH && !roomAt(n[0], n[1])) pairs.push([r.id, n]); });
      });
      if (!pairs.length) break;
      pairs.sort(function (a, b) { return a[0] - b[0] || byYX(a[1], b[1]); });
      var pr = pairs[rint(rng, pairs.length)];
      var nr = { id: R.length, x: pr[1][0], y: pr[1][1], type: 'normal', main: false };
      R.push(nr); edges.push({ a: pr[0], b: nr.id, door: 'open', main: false });
    }
    function deg(id) { return edges.filter(function (e) { return e.a === id || e.b === id; }).length; }
    function reach(passable, from) {
      var seen = {}, q = [from]; seen[from] = 1;
      while (q.length) {
        var c = q.shift();
        edges.forEach(function (e) {
          var o = e.a === c ? e.b : (e.b === c ? e.a : -1);
          if (o >= 0 && !seen[o] && passable(e)) { seen[o] = 1; q.push(o); }
        });
      }
      return seen;
    }
    var nLocks = (rooms >= 14 && L >= 7) ? 2 : 1;
    var lockIdx = [Math.floor(L * 0.4)]; if (nLocks === 2) lockIdx.push(Math.floor(L * 0.72));
    lockIdx = lockIdx.filter(function (v, k) { return v < L - 2 && lockIdx.indexOf(v) === k; });
    nLocks = lockIdx.length;
    lockIdx.forEach(function (idx, li) { edges[idx].door = 'key'; edges[idx].lock = li; });
    edges[L - 2].door = 'gate';  // the lever opens the gate into the boss room
    R[0].type = 'start'; R[bossId].type = 'boss';
    if (L - 2 > 0 && R[L - 2].type === 'normal') R[L - 2].type = 'elite';
    var taken = { 0: 1 }; taken[bossId] = 1; taken[L - 2] = 1;
    // keys: in the region before each lock, preferring a far dead end
    for (var li = 0; li < nLocks; li++) {
      var region = reach(function (e) { return e.door === 'open' || (e.door === 'key' && e.lock < li); }, 0);
      var cand = R.filter(function (r) { return region[r.id] && !taken[r.id]; });
      var dead = cand.filter(function (r) { return deg(r.id) === 1; });
      var pool = dead.length ? dead : cand;
      if (!pool.length) return null;
      pool.sort(function (a, b) { return (b.x + b.y) - (a.x + a.y) || a.id - b.id; });
      var kr = pool[rint(rng, Math.min(2, pool.length))];
      kr.type = 'key'; kr.keyIndex = li; taken[kr.id] = 1;
    }
    // lever: a room that is not behind the gate
    var lever = R.filter(function (r) { return !taken[r.id] && r.id !== bossId; });
    if (!lever.length) return null;
    var deadL = lever.filter(function (r) { return deg(r.id) === 1; });
    var lp = deadL.length ? deadL : lever;
    var lr = lp[rint(rng, lp.length)]; lr.type = 'lever'; taken[lr.id] = 1;
    // traps on up to two side corridors
    var sideEdges = edges.filter(function (e) { return !e.main && e.door === 'open'; });
    for (var t = 0; t < 2 && sideEdges.length > 2; t++) {
      var ei = rint(rng, sideEdges.length); sideEdges[ei].door = 'trap'; sideEdges.splice(ei, 1);
    }
    // spawners, resources, treasure
    var free = R.filter(function (r) { return !taken[r.id]; });
    var dead2 = free.filter(function (r) { return deg(r.id) === 1; });
    var nodes = 0;
    dead2.forEach(function (r) { if (nodes < 3 && rng() < 0.7) { r.type = 'resource'; taken[r.id] = 1; nodes++; } });
    dead2.forEach(function (r) { if (!taken[r.id]) { r.type = 'treasure'; taken[r.id] = 1; } });
    var spawnN = 1 + Math.floor(rooms / 6);
    var cands = R.filter(function (r) { return !taken[r.id]; });
    for (var s = 0; s < spawnN && cands.length; s++) {
      var si = rint(rng, cands.length); cands[si].type = 'spawner'; taken[cands[si].id] = 1; cands.splice(si, 1);
    }
    // depth and Gloom level
    var depth = {}, q = [0]; depth[0] = 0;
    while (q.length) { var c = q.shift(); edges.forEach(function (e) { var o = e.a === c ? e.b : (e.b === c ? e.a : -1); if (o >= 0 && depth[o] === undefined) { depth[o] = depth[c] + 1; q.push(o); } }); }
    var maxD = Math.max.apply(null, Object.keys(depth).map(function (k) { return depth[k]; })) || 1;
    R.forEach(function (r) { r.depth = depth[r.id]; r.gloom = Math.min(3, Math.floor(r.depth / maxD * 3.999)); });
    var theme = THEMES.filter(function (t) { return t.id === themeId; })[0] || THEMES[seed % THEMES.length];
    return { seed: seed, theme: theme.id, rooms: R, edges: edges, locks: nLocks, size: [GW, GH], start: 0, boss: bossId };
  }

  function validateDungeon(d) {
    var keysNeeded = d.locks, nodesAll = d.rooms.filter(function (r) { return r.type === 'resource'; }).length;
    var seen = {}, q = [[d.start, 0, 0]];
    var start = d.rooms[d.start]; var m0 = (start.type === 'key') ? (1 << start.keyIndex) : 0;
    q[0][2] = m0; seen[d.start + ':' + m0 + ':' + 0] = 1;
    var visited = {}, allKeys = 0, lever = 0, bossReached = false;
    while (q.length) {
      var s = q.shift(), room = s[0], mask = s[2], lv = s[1];
      visited[room] = 1; if (room === d.boss) bossReached = true;
      for (var i = 0; i < d.edges.length; i++) {
        var e = d.edges[i], o = e.a === room ? e.b : (e.b === room ? e.a : -1);
        if (o < 0) continue;
        if (e.door === 'key' && !(mask & (1 << e.lock))) continue;
        if (e.door === 'gate' && !lv) continue;
        var r2 = d.rooms[o], nm = mask, nl = lv;
        if (r2.type === 'key') nm |= (1 << r2.keyIndex);
        if (r2.type === 'lever') nl = 1;
        var k = o + ':' + nm + ':' + nl;
        if (!seen[k]) { seen[k] = 1; q.push([o, nl, nm]); }
      }
    }
    function bossReachable(noLever, noKeyIdx) {
      var sn = {}, qq = [[d.start, 0, 0]], st = d.rooms[d.start];
      var m = (st.type === 'key' && st.keyIndex !== noKeyIdx) ? (1 << st.keyIndex) : 0; qq[0][2] = m; sn[d.start + ':' + m + ':0'] = 1;
      while (qq.length) {
        var s2 = qq.shift(), rm = s2[0], lv2 = s2[1], mk = s2[2];
        if (rm === d.boss) return true;
        for (var j = 0; j < d.edges.length; j++) {
          var ed = d.edges[j], o2 = ed.a === rm ? ed.b : (ed.b === rm ? ed.a : -1);
          if (o2 < 0) continue;
          if (ed.door === 'key' && !(mk & (1 << ed.lock))) continue;
          if (ed.door === 'gate' && !lv2) continue;
          var rr = d.rooms[o2], nm2 = mk, nl2 = lv2;
          if (rr.type === 'key' && rr.keyIndex !== noKeyIdx) nm2 |= (1 << rr.keyIndex);
          if (rr.type === 'lever' && !noLever) nl2 = 1;
          var kk = o2 + ':' + nm2 + ':' + nl2;
          if (!sn[kk]) { sn[kk] = 1; qq.push([o2, nl2, nm2]); }
        }
      }
      return false;
    }
    var needsLever = !bossReachable(true, -1), needsAllKeys = true;
    for (var ki = 0; ki < d.locks; ki++) if (bossReachable(false, ki)) needsAllKeys = false;
    var allRooms = d.rooms.every(function (r) { return visited[r.id]; });
    var nodesOk = d.rooms.filter(function (r) { return r.type === 'resource' && visited[r.id]; }).length === nodesAll;
    return { solvable: bossReached, allRoomsReachable: allRooms, resourcesReachable: nodesOk, keys: keysNeeded, needsLever: needsLever, needsAllKeys: needsAllKeys };
  }

  /* Returns the shortest list of steps that clears the dungeon: [{room, event}] where event is 'key', 'lever' or ''.
   * Useful as an automated test player: if it returns null the dungeon is unsolvable. */
  function solveDungeon(d) {
    var start = d.rooms[d.start], m0 = start.type === 'key' ? (1 << start.keyIndex) : 0, l0 = start.type === 'lever' ? 1 : 0;
    var k0 = d.start + ':' + m0 + ':' + l0, prev = {}, seen = {}, q = [[d.start, m0, l0]];
    seen[k0] = 1; prev[k0] = null;
    var goalKey = null;
    while (q.length) {
      var s = q.shift(), room = s[0], mask = s[1], lv = s[2], cur = room + ':' + mask + ':' + lv;
      if (room === d.boss) { goalKey = cur; break; }
      for (var i = 0; i < d.edges.length; i++) {
        var e = d.edges[i], o = e.a === room ? e.b : (e.b === room ? e.a : -1);
        if (o < 0) continue;
        if (e.door === 'key' && !(mask & (1 << e.lock))) continue;
        if (e.door === 'gate' && !lv) continue;
        var r2 = d.rooms[o], nm = mask, nl = lv;
        if (r2.type === 'key') nm |= (1 << r2.keyIndex);
        if (r2.type === 'lever') nl = 1;
        var nk = o + ':' + nm + ':' + nl;
        if (!seen[nk]) { seen[nk] = 1; prev[nk] = cur; q.push([o, nm, nl]); }
      }
    }
    if (!goalKey) return null;
    var steps = [], k = goalKey;
    while (k) {
      var p = k.split(':'), rm = d.rooms[+p[0]];
      steps.push({ room: rm.id, event: rm.type === 'key' ? 'key' : (rm.type === 'lever' ? 'lever' : '') });
      k = prev[k];
    }
    return steps.reverse();
  }

  function genDungeon(seed, opts) {
    opts = opts || {};
    var rooms = Math.max(8, Math.min(20, opts.rooms || 12));
    for (var a = 0; a < 60; a++) {
      var d = tryDungeon((seed + a * 7777) >>> 0, rooms, opts.theme);
      if (d) {
        var v = validateDungeon(d);
        if (v.solvable && v.allRoomsReachable && v.resourcesReachable && v.needsLever && v.needsAllKeys) { d.attempts = a + 1; d.seed = seed; return d; }
      }
    }
    return null;
  }

  // ---------------------------------------------------------------- pets and companions
  /* Four domains a pet can help with: dungeon (real-time crawl), map (the road and the world map), town, battle (turn-based).
   * A pet may help in one domain or several (mixed). Effects are small numbers the game reads and caps (see petBonuses).
   * Sources: wild (found while exploring), market (bought), gift (from a friendly kingdom), egg (hatched from a relic). */
  var PET_DOMAINS = ['dungeon', 'map', 'town', 'battle'];
  var PETS = [
    { id: 'ember-newt', name: 'Ember newt', rarity: 'common', sources: ['wild', 'market'], price: 30, effects: { dungeon: { damagePct: 8 } }, note: 'Adds a small fire burst to your hero\'s attacks.' },
    { id: 'lantern-gnats', name: 'Lantern gnats', rarity: 'common', sources: ['wild'], price: 0, effects: { dungeon: { trapSense: 1 } }, note: 'A swarm that glows over hidden traps.' },
    { id: 'bone-terrier', name: 'Bone terrier', rarity: 'uncommon', sources: ['wild', 'market'], price: 70, effects: { dungeon: { lootPct: 15 } }, note: 'Sniffs out chests and buried loot.' },
    { id: 'spore-pup', name: 'Spore pup', rarity: 'uncommon', sources: ['wild'], price: 0, effects: { dungeon: { spawnerDamagePct: 25 } }, note: 'Chews through spawners faster.' },
    { id: 'fog-heron', name: 'Fog heron', rarity: 'uncommon', sources: ['wild', 'market'], price: 80, effects: { map: { vision: 1, seesThroughLies: 1 } }, note: 'Sees one tile further and is not fooled by the Gloom\'s false road signs.' },
    { id: 'moth-courier', name: 'Moth courier', rarity: 'common', sources: ['market', 'gift'], price: 40, effects: { map: { relationshipPerTurn: 1 } }, note: 'Carries kind words between kingdoms.' },
    { id: 'burr-mule', name: 'Burr mule', rarity: 'common', sources: ['market'], price: 35, effects: { map: { packCapacityPct: 25 } }, note: 'Carries more loot before the burden slows you.' },
    { id: 'mist-fox', name: 'Mist fox', rarity: 'rare', sources: ['wild'], price: 0, effects: { map: { gloomGainPct: -20 } }, note: 'Walks in the mist as if it were home. The Gloom clings to you less.' },
    { id: 'hearth-cat', name: 'Hearth cat', rarity: 'common', sources: ['market', 'wild'], price: 30, effects: { town: { gloomResist: 1, morale: 1 } }, note: 'Sleeps by the fire and keeps the mist back.' },
    { id: 'mole-pup', name: 'Mole pup', rarity: 'uncommon', sources: ['market', 'gift'], price: 60, effects: { town: { ore: 2 } }, note: 'Digs a little ore every day.' },
    { id: 'bee-lamp', name: 'Bee lamp', rarity: 'uncommon', sources: ['wild', 'market'], price: 60, effects: { town: { food: 2 } }, note: 'A glowing hive that pollinates the fields.' },
    { id: 'guard-goose', name: 'Guard goose', rarity: 'rare', sources: ['market'], price: 120, effects: { town: { raidDefence: 4 } }, note: 'Honks before a raid arrives and bites anything that crosses the gate.' },
    { id: 'thorn-hare', name: 'Thorn hare', rarity: 'uncommon', sources: ['wild', 'gift', 'market'], price: 70, effects: { battle: { initiative: 1 } }, note: 'Your party acts first.' },
    { id: 'bell-beetle', name: 'Bell beetle', rarity: 'common', sources: ['market'], price: 40, effects: { battle: { block: 3 } }, note: 'Rings a shield around the party at the start of each turn.' },
    { id: 'ash-owl', name: 'Ash owl', rarity: 'rare', sources: ['wild'], price: 0, effects: { battle: { seesFalseIntents: 1 } }, note: 'Spots enemy intents that the Gloom has made false.' },
    { id: 'crystal-toad', name: 'Crystal toad', rarity: 'uncommon', sources: ['market', 'egg'], price: 80, effects: { battle: { healPerTurn: 2 } }, note: 'Hums a little healing every turn.' },
    { id: 'wisp-stag', name: 'Wisp stag', rarity: 'rare', sources: ['wild', 'egg'], price: 0, effects: { map: { vision: 1 }, battle: { initiative: 1 } }, note: 'Sees ahead on the road and strikes first in a fight.' },
    { id: 'lantern-fox', name: 'Lantern fox', rarity: 'rare', sources: ['wild', 'market'], price: 160, effects: { dungeon: { trapSense: 1 }, map: { gloomGainPct: -10 }, town: { gloomResist: 1 } }, note: 'A clever little light that helps in the dungeon, on the road and at home.' },
    { id: 'moss-dragonling', name: 'Moss dragonling', rarity: 'mythic', sources: ['egg'], price: 0, effects: { dungeon: { damagePct: 12 }, map: { vision: 1, packCapacityPct: 15 }, town: { food: 2, ore: 1 }, battle: { block: 2, healPerTurn: 1 } }, note: 'Hatches from a relic egg. Helps in all four places.' }
  ];
  var RARITY_ORDER = ['common', 'uncommon', 'rare', 'mythic'];
  var PET_CAPS = { vision: 1, gloomGainPct: -35, damagePct: 30, lootPct: 30, packCapacityPct: 50, block: 8, initiative: 1, healPerTurn: 4, gloomResist: 3, raidDefence: 8 };
  /* How many pets you can keep: 1 to start, +2 per kennel built (you can build up to 3). */
  function petSlots(kennels) { return 1 + 2 * Math.min(3, kennels || 0); }
  /* The Animal Translator: an NPC who arrives at your gate once you own a pet. Paying them translates a pet: its hidden bonuses
   * switch on, and it gets a voice. Hidden bonuses are small and use the same caps. */
  var PET_HIDDEN = {
    'ember-newt': { dungeon: { damagePct: 4 } }, 'lantern-gnats': { dungeon: { lootPct: 8 } }, 'bone-terrier': { dungeon: { secretRooms: 1 } },
    'spore-pup': { town: { food: 1 } }, 'fog-heron': { map: { gloomGainPct: -10 } }, 'moth-courier': { map: { tradePricePct: -5 } },
    'burr-mule': { town: { storage: 15 } }, 'mist-fox': { dungeon: { hallucinationWarn: 1 } }, 'hearth-cat': { battle: { healPerTurn: 1 } },
    'mole-pup': { dungeon: { resourceMarkBonusPct: 20 } }, 'bee-lamp': { town: { morale: 1 } }, 'guard-goose': { battle: { block: 2 } },
    'thorn-hare': { map: { travelSpeedPct: 10 } }, 'bell-beetle': { town: { raidDefence: 2 } }, 'ash-owl': { map: { seesThroughLies: 1 } },
    'crystal-toad': { town: { gloomResist: 1 } }, 'wisp-stag': { dungeon: { damagePct: 6 } }, 'lantern-fox': { battle: { block: 2 } },
    'moss-dragonling': { dungeon: { lootPct: 10 }, town: { ore: 1 }, map: { gloomGainPct: -10 } }
  };
  PETS.forEach(function (p) { p.hidden = PET_HIDDEN[p.id] || {}; });
  PET_CAPS.seesThroughLies = 1; PET_CAPS.seesFalseIntents = 1; PET_CAPS.trapSense = 2; PET_CAPS.spawnerDamagePct = 50; PET_CAPS.relationshipPerTurn = 3;
  PET_CAPS.secretRooms = 1; PET_CAPS.tradePricePct = -15; PET_CAPS.storage = 60; PET_CAPS.travelSpeedPct = 25; PET_CAPS.resourceMarkBonusPct = 40; PET_CAPS.hallucinationWarn = 1;
  function translatorAppears(ownedCount) { return ownedCount >= 1; }
  function translateCost(rarity) { return { common: 20, uncommon: 40, rare: 80, mythic: 150 }[rarity]; }

  /* Sum the effects of the chosen pets in each domain, respecting caps. `translated` is an optional list of pet ids whose hidden
   * bonuses are switched on. Returns {dungeon:{...}, map:{...}, town:{...}, battle:{...}}. */
  function petBonuses(ids, translated) {
    var out = { dungeon: {}, map: {}, town: {}, battle: {} };
    translated = translated || [];
    ids.forEach(function (id) {
      var p = PETS.filter(function (x) { return x.id === id; })[0];
      if (!p) return;
      var layers = [p.effects]; if (translated.indexOf(id) > -1) layers.push(p.hidden);
      layers.forEach(function (eff) {
        PET_DOMAINS.forEach(function (d) {
          var e = eff[d];
          if (!e) return;
          Object.keys(e).forEach(function (k) { out[d][k] = (out[d][k] || 0) + e[k]; });
        });
      });
    });
    PET_DOMAINS.forEach(function (d) {
      Object.keys(out[d]).forEach(function (k) {
        var cap = PET_CAPS[k];
        if (cap !== undefined) out[d][k] = cap < 0 ? Math.max(cap, out[d][k]) : Math.min(cap, out[d][k]);
      });
    });
    return out;
  }

  // Pet voices: obscure, random and sometimes funny, but deterministic: the same pet in the same world always sounds like itself.
  function hash32(s) { var h = 2166136261; for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; }
  var VOICE_EVENTS = ['dungeon', 'map', 'town', 'battle', 'gloom', 'idle'];
  var OPENERS = {
    dungeon: ['Down here,', 'I smell stairs.', 'Careful:'], map: ['Out on the road,', 'The horizon says', 'Listen:'], town: ['At home,', 'By the fire,', 'Between you and me,'],
    battle: ['Before you hit it:', 'Hot take:', 'Quick,'], gloom: ['The blue is humming:', 'Do not look, but', 'Your shadow has opinions:'], idle: ['Unrelated:', 'I forgot what I was saying.', 'Fun fact:']
  };
  var OBSCURE = ['moth ledgers', 'left-handed lanterns', 'wet candles', 'the third moon', 'a polite fog', 'forgotten staircases', 'tin saints', 'thimble kings', 'spiral mud', 'borrowed teeth',
    'glass moss', 'upside-down bells', 'lost Tuesdays', 'salt ghosts', 'knitted thunder', 'velvet knives', 'pocket weather', 'small doors', 'hollow noodles', 'haunted pudding', 'sad geometry',
    'hat spirits', 'mothproof prayers', 'mirror pigeons', 'apologetic stones', 'quiet buttons', 'turnip oracles', 'ghost mittens', 'singing rust', 'second-hand dreams'];
  var VOICE_STYLES = [
    { id: 'tiny-king', name: 'Tiny king', lines: ['I decree that {obj} now belong to me.', 'Bow. I have counted {num} of {obj} and I approve of {num2}.', 'My kingdom is this pocket. It contains {obj}. Taxes are due.', 'Kneel to {obj}. It outranks you.'] },
    { id: 'gloom-poet', name: 'Gloom poet', lines: ['the mist is only {obj} that gave up.', 'everything glows a little when {obj} remembers us.', 'I wrote {num} sad verses about {obj}. Nobody read them. Good.', 'light, light, and then {obj}.'] },
    { id: 'hungry', name: 'Hungry one', lines: ['Is that {obj}? Asking for a friend. The friend is me.', 'I would die for {obj}, but first, a snack.', '{num} of {obj}? Not enough. I counted twice. I was hungry twice.', 'If we find {obj}, we do not tell the others.'] },
    { id: 'conspiracist', name: 'Conspiracist', lines: ['{obj} are not real. Also they are watching.', 'Who benefits from {obj}? The moon. Always the moon.', 'I keep a map of {num} places with {obj}. Do not ask how.', 'They want you to look at {obj}. So I am looking away.'] },
    { id: 'sleepy-prophet', name: 'Sleepy prophet', lines: ['I dreamed {num} of {obj}. One of them was you.', 'Soon, {obj}. Later, more {obj}. Then a nap.', 'The omens say {obj}. The omens are tired.', 'Wake me when {obj} arrives. Or leaves.'] },
    { id: 'old-sailor', name: 'Old sailor', lines: ['Ah, {obj} on the port side. Unlucky.', 'In my day we had {num} of {obj} and we were grateful.', 'Red sky at night, {obj} in sight.', 'Never trust a captain who owns {obj}.'] },
    { id: 'pedant', name: 'Pedant', lines: ['Technically it is {num} of {obj}, not {num2}.', 'Correction: {obj} is not a thing. It is {obj2}.', 'I have filed a complaint about {obj} with the committee of {obj2}.', 'Well, actually, {obj} predates the moon.'] },
    { id: 'cheerful-menace', name: 'Cheerful menace', lines: ['Let us befriend {obj} and then borrow its things.', 'I love {obj}! I love it so much I might bite it.', 'Everything is fine. Probably. Look: {obj}!', 'If {obj} falls over, I was never here.'] }
  ];
  function petVoice(petId, worldSeed) { var s = VOICE_STYLES[hash32(petId + ':' + worldSeed) % VOICE_STYLES.length]; return { style: s.id, name: s.name }; }
  function petSays(petId, worldSeed, event, counter) {
    var ev = OPENERS[event] ? event : 'idle', r = mulberry32(hash32(petId + ':' + worldSeed + ':' + ev + ':' + counter));
    var st = VOICE_STYLES.filter(function (s) { return s.id === petVoice(petId, worldSeed).style; })[0];
    var o1 = OBSCURE[rint(r, OBSCURE.length)], o2 = OBSCURE[(OBSCURE.indexOf(o1) + 1 + rint(r, OBSCURE.length - 1)) % OBSCURE.length];
    var body = st.lines[rint(r, st.lines.length)].replace(/\{obj2\}/g, o2).replace(/\{obj\}/g, o1).replace(/\{num2\}/g, String(3 + rint(r, 60))).replace(/\{num\}/g, String(2 + rint(r, 40)));
    return OPENERS[ev][rint(r, OPENERS[ev].length)] + ' ' + body;
  }
  function petDomains(p) { return PET_DOMAINS.filter(function (d) { return p.effects[d]; }); }

  var api = { mulberry32: mulberry32, ENTRANCES: ENTRANCES, BUILDINGS: BUILDINGS, THEMES: THEMES, BASE_VISION: BASE_VISION,
    visionRadius: visionRadius, worldBudget: worldBudget, genTown: genTown, genDungeon: genDungeon, validateDungeon: validateDungeon, solveDungeon: solveDungeon,
    PETS: PETS, PET_HIDDEN: PET_HIDDEN, VOICE_STYLES: VOICE_STYLES, VOICE_EVENTS: VOICE_EVENTS, translatorAppears: translatorAppears, translateCost: translateCost, petVoice: petVoice, petSays: petSays, PET_DOMAINS: PET_DOMAINS, PET_CAPS: PET_CAPS, RARITY_ORDER: RARITY_ORDER, petSlots: petSlots, petBonuses: petBonuses, petDomains: petDomains };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.DarkGloomGen = api;
})(typeof self !== 'undefined' ? self : this);
