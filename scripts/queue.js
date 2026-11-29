// Prints the loop's work queues in priority order. See LOOP.md.
//   node scripts/queue.js        top items per queue
//   node scripts/queue.js 30     longer lists
const load = require("./assemble");
const { THREADS, NODES } = load();
const N = +process.argv[2] || 10;
const BY = Object.fromEntries(NODES.map(n => [n.id, n]));
const now = new Date();
const age = n => { const [y, m] = (n.checked || "0-0").split("-").map(Number); return (now.getFullYear() - y) * 12 + now.getMonth() + 1 - m; };
// Topics where figures go stale fast: re-check after 3 months instead of 6.
const FAST = new Set(["jobs", "career", "bubble", "energy", "water", "copy", "wealth", "capture", "agi", "wall", "slowing", "fakes", "trust", "open", "xrisk"]);
// Debates to deepen first (most-read or most-linked). Others follow in map order.
const FIRST = ["never", "noethics", "meta", "jobs", "copy", "xrisk", "use", "energy", "art", "okay", "bubble", "abundance"];

const tOf = {}, depth = {};
for (const t of THREADS) { const w = (id, d) => { tOf[id] = t.id; depth[id] = d; BY[id].n.forEach(c => w(c, d + 1)); }; w(t.root, 0); }
const words = n => (n.body || []).join(" ").split(/\s+/).filter(Boolean).length;
const rankT = id => { const i = FIRST.indexOf(id); return i < 0 ? FIRST.length + THREADS.findIndex(t => t.id === id) : i; };
const line = n => `  ${tOf[n.id].padEnd(13)} ${n.id.padEnd(10)} ${n.w}${n.s || " "} ${n.t}`;

const stale = NODES.filter(n => age(n) > (FAST.has(tOf[n.id]) ? 3 : 6)).sort((a, b) => age(b) - age(a));
const unsourced = NODES.filter(n => n.s === 3 && !n.lg && !(n.src || []).length); // lg: true marks a strong move that is pure reasoning and needs no source
const noBody = NODES.filter(n => !words(n));
const tier = n => depth[n.id] <= 1 ? 0 : n.s === 3 ? 1 : 2;
const depthQ = noBody.sort((a, b) => tier(a) - tier(b) || rankT(tOf[a.id]) - rankT(tOf[b.id]) || depth[a.id] - depth[b.id]);
const thin = NODES.filter(n => words(n) && words(n) < 80);

function show(title, list, note) {
  console.log(`\n${title} (${list.length})${note ? "  " + note : ""}`);
  list.slice(0, N).forEach(n => console.log(line(n)));
  if (list.length > N) console.log(`  … ${list.length - N} more`);
}
console.log("Work queues. Reader feedback and research/leads.md 'Next' come before all of these.");
show("1. Stale evidence", stale, "checked over 6 months ago (3 for fast topics)");
show("2. Strong moves with no source", unsourced);
show("3. Depth", depthQ, "openings and first replies, then strong moves, then the rest");
show("4. Thin bodies", thin, "under 80 words");
const byT = {}; NODES.forEach(n => { const t = tOf[n.id]; byT[t] = byT[t] || [0, 0]; byT[t][1]++; if (words(n)) byT[t][0]++; });
const part = Object.entries(byT).filter(([, [a, b]]) => a && a < b).map(([t, [a, b]]) => `${t} ${a}/${b}`);
console.log(`\nPartly deepened debates (finish these first when working debate by debate): ${part.join(", ") || "none"}`);
