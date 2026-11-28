// Validates src/data.js: ids, links, sources, end points, reachability. Prints balance stats.
const fs = require("fs"), path = require("path");
eval(fs.readFileSync(path.join(__dirname, "../src/data.js"), "utf8") + ";global.D={SRC,THREADS,NODES,EXPOSED,WEAK}");
const { SRC, THREADS, NODES, EXPOSED, WEAK } = D;
const by = {}, par = {}, err = [];
for (const n of NODES) { if (by[n.id]) err.push("duplicate id " + n.id); by[n.id] = n; }
for (const n of NODES) {
  for (const c of n.n) { if (!by[c]) err.push(`missing child ${c} of ${n.id}`); if (par[c]) err.push("two parents: " + c); par[c] = n.id; }
  for (const s of n.src) if (!SRC[s]) err.push(`unknown source ${s} in ${n.id}`);
  if (![1, 2, 3].includes(n.s)) err.push("bad strength " + n.id);
  if (!["c", "d"].includes(n.w)) err.push("bad speaker " + n.id);
  const end = n.n.length === 0;
  if (end && !(n.cx && n.tk)) err.push("end point missing cx/tk: " + n.id);
  if (!end && (n.cx || n.tk)) err.push("non-end has cx/tk: " + n.id);
}
const seen = new Set(), walk = id => { seen.add(id); by[id].n.forEach(walk); };
THREADS.forEach(t => by[t.root] ? walk(t.root) : err.push("bad root " + t.id));
NODES.forEach(n => { if (!seen.has(n.id)) err.push("unreachable " + n.id); });
[...EXPOSED, ...WEAK].forEach(e => { if (!by[e[2]]) err.push("summary points to missing " + e[2]); });
const side = w => NODES.filter(n => n.w === w), ends = NODES.filter(n => !n.n.length);
console.log(`${NODES.length} moves, ${THREADS.length} threads, ${ends.length} end points, ${Object.keys(SRC).length} sources`);
console.log(`strong: critic ${side("c").filter(n => n.s === 3).length}/${side("c").length}, defender ${side("d").filter(n => n.s === 3).length}/${side("d").length}`);
console.log(`last word: critic ${ends.filter(n => n.w === "c").length}, defender ${ends.filter(n => n.w === "d").length}`);
if (err.length) { console.error("ERRORS:\n" + err.join("\n")); process.exit(1); }
console.log("OK");
