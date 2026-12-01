// Per-run scorecard: today's numbers against the Nov 28 baseline and the last saved run.
// See LOOP.md (steps 1 and 7) and loop/HANDOFF.md.
//
//   node scripts/scorecard.js                 print the scorecard (Markdown) and periodic passes that are due
//   node scripts/scorecard.js --json          print today's metrics as JSON
//   node scripts/scorecard.js --save "label" --minutes 60 --units 4 --fixes 12 --rejected 0 --agent "name (maker)"
//                                             also append today's row to loop/scorecard.json (do this once, at wrap-up)
//   node scripts/scorecard.js --done listening   mark a periodic pass done today in loop/periodic.json
//   add --stopped "reason" to --save when a stop rule in LOOP.md ended the run
//
// "Better" and "worse" are only shown where the direction is clear. Size (moves, debates, sources) is
// reported without judgement: growth isn't the goal, a fairer and better-sourced map is.
const fs = require("fs"), path = require("path"), { execFileSync } = require("child_process");
const load = require("./assemble");
const { FAST, age } = require("./topics");
const ROOT = path.join(__dirname, "..");
const HIST = path.join(ROOT, "loop/scorecard.json"), PER = path.join(ROOT, "loop/periodic.json");

const args = process.argv.slice(2);
const opt = k => { const i = args.indexOf("--" + k); return i < 0 ? undefined : (args[i + 1] && !args[i + 1].startsWith("--") ? args[i + 1] : true); };
// Dates are in the owner's time zone, so a late-evening run isn't dated tomorrow.
const TZ = process.env.LOOP_TZ || "America/Denver";
const today = new Intl.DateTimeFormat("en-CA", { timeZone: TZ, year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date());

function metrics() {
  const { SRC, PERSPECTIVES, THREADS, NODES } = load();
  const by = Object.fromEntries(NODES.map(n => [n.id, n])), par = {}, home = {};
  NODES.forEach(n => n.n.forEach(c => (par[c] = n.id)));
  THREADS.forEach(t => { const w = id => { home[id] = t.id; by[id].n.forEach(w); }; w(t.root); });
  const words = n => (n.body || []).join(" ").split(/\s+/).filter(Boolean).length;
  const ends = NODES.filter(n => !n.n.length), deep = NODES.filter(n => n.body);
  const firstTwo = NODES.filter(n => !par[n.id] || !par[par[n.id]]);
  const dir = new Set();
  NODES.forEach(n => (n.xr || []).forEach(x => { const a = home[n.id], b = home[x.to]; if (b && a !== b) dir.add(a + ">" + b); }));
  const pairs = [...new Set([...dir].map(k => k.split(">").sort().join("|")))];
  const twoWay = pairs.filter(k => { const [a, b] = k.split("|"); return dir.has(a + ">" + b) && dir.has(b + ">" + a); }).length;
  // Take lines (tk) in the first person, against the "no single-AI voice" rule. The owner approved a third-person
  // rewrite on Dec 1, 2026; what remains should be quotes only (m3a1a). Titles and bodies are left out because they often quote what people say ("I'm just one person").
  const FP = /\b(I|I'm|I'd|I've|I'll|my|me|mine)\b/;
  const firstPerson = NODES.filter(n => typeof n.tk === "string" && FP.test(n.tk)).length;
  let warnings = null, checkOk = null;
  try { const out = execFileSync("node", [path.join(__dirname, "check.js")], { encoding: "utf8" }); checkOk = true; warnings = (out.split("WARNINGS:")[1] || "").split("\n").filter(l => l.startsWith("- ")).length; }
  catch (e) { checkOk = false; warnings = ((e.stdout || "").split("WARNINGS:")[1] || "").split("\n").filter(l => l.startsWith("- ")).length; }
  const c = NODES.filter(n => n.w === "c"), d = NODES.filter(n => n.w === "d");
  return {
    debates: THREADS.length, moves: NODES.length, endPoints: ends.length, sources: Object.keys(SRC).length,
    openAgainst: THREADS.filter(t => t.open === "against").length, openFor: THREADS.filter(t => t.open === "for").length, openQuestion: THREADS.filter(t => t.open === "question").length,
    bodies: deep.length, firstTwoBodies: firstTwo.filter(n => n.body).length, firstTwo: firstTwo.length,
    strongC: c.filter(n => n.s === 3).length, movesC: c.length, strongD: d.filter(n => n.s === 3).length, movesD: d.length,
    lastWordC: ends.filter(n => n.w === "c").length, lastWordD: ends.filter(n => n.w === "d").length,
    stale: NODES.filter(n => age(n) > (FAST.has(home[n.id]) ? 3 : 6)).length,
    unsourcedStrong: NODES.filter(n => n.s === 3 && !n.lg && !(n.src || []).length).length,
    thinBodies: deep.filter(n => words(n) < 80).length,
    linkPairs: pairs.length, linkPairsTwoWay: twoWay,
    firstPerson, perspectivesSignedOff: PERSPECTIVES.filter(p => p.signoff === true).length, perspectives: PERSPECTIVES.length,
    checkWarnings: warnings, checkOk,
  };
}

// Derived figures, each with the direction that counts as better (+1 up, -1 down, 0 no judgement).
const pct = (a, b) => (a == null || !b ? null : Math.round((a / b) * 1000) / 10);
const ROWS = [
  ["Debates", m => m.debates, 0],
  ["Moves", m => m.moves, 0],
  ["Sources", m => m.sources, 0],
  ["In-depth bodies (% of moves)", m => pct(m.bodies, m.moves), +1],
  ["Openings and first replies with a body (%)", m => pct(m.firstTwoBodies, m.firstTwo), +1],
  ["Stale evidence (moves)", m => m.stale, -1],
  ["Strong moves with no source", m => m.unsourcedStrong, -1],
  ["Bodies under 80 words", m => m.thinBodies, -1],
  ["Last word: skeptical share (%)", m => pct(m.lastWordC, m.lastWordC + m.lastWordD), "mid"],
  ["Strong rate, skeptical side (%)", m => pct(m.strongC, m.movesC), 0],
  ["Strong rate, favorable side (%)", m => pct(m.strongD, m.movesD), 0],
  ["Openings: against share of sided (%)", m => pct(m.openAgainst, m.openAgainst + m.openFor), "mid"],
  ["Debate pairs joined by cross-links", m => m.linkPairs, 0],
  ["Take lines (tk) in the first person (quotes only)", m => m.firstPerson, -1],
  ["Perspectives signed off", m => m.perspectivesSignedOff, +1],
  ["check.js warnings", m => m.checkWarnings, -1],
];
function judge(dirn, before, now) {
  if (before == null || now == null || before === now || dirn === 0) return "";
  if (dirn === "mid") return Math.abs(now - 50) < Math.abs(before - 50) ? "better" : "worse"; // closer to an even split
  return (now - before) * dirn > 0 ? "better" : "worse";
}
const fmt = v => (v == null ? "n/a" : String(v));

function periodicDue(hist) {
  if (!fs.existsSync(PER)) return [];
  const list = JSON.parse(fs.readFileSync(PER, "utf8")).passes;
  return list.map(p => {
    let due, why;
    if (!p.last) { due = true; why = "never done"; }
    else if (p.everyRuns) { const runs = hist.filter(r => r.date > p.last && !r.baseline).length; due = runs >= p.everyRuns; why = `${runs} run(s) since ${p.last}, every ${p.everyRuns}`; }
    else { const days = Math.floor((new Date(today) - new Date(p.last)) / 864e5); due = days >= p.everyDays; why = `${days} days since ${p.last}, every ${p.everyDays}`; }
    return { ...p, due, why };
  });
}

const hist = fs.existsSync(HIST) ? JSON.parse(fs.readFileSync(HIST, "utf8")) : [];

if (opt("done") === true || opt("save") === true) { console.error('usage: --done <pass id>, or --save "<label>" (see the top of this file)'); process.exit(1); }
if (opt("done")) {
  const id = opt("done"), data = JSON.parse(fs.readFileSync(PER, "utf8"));
  const p = data.passes.find(x => x.id === id);
  if (!p) { console.error(`unknown pass "${id}"; known: ${data.passes.map(x => x.id).join(", ")}`); process.exit(1); }
  p.last = today;
  fs.writeFileSync(PER, JSON.stringify(data, null, 1) + "\n");
  console.log(`${id}: marked done ${today}`);
  process.exit(0);
}

const m = metrics();
if (opt("json")) { console.log(JSON.stringify(m, null, 1)); process.exit(0); }

const base = hist.find(r => r.baseline), last = [...hist].reverse().find(r => !r.baseline);
const val = (row, r) => (r && r.metrics ? (() => { try { const v = row[1](r.metrics); return Number.isNaN(v) ? null : v; } catch { return null; } })() : null);
console.log(`## Scorecard, ${today}\n`);
console.log(`| Metric | Baseline (${base ? base.date : "none"}) | Last run (${last ? last.date : "none"}) | Now | Since last run |`);
console.log("|---|---|---|---|---|");
for (const row of ROWS) {
  const b = val(row, base), l = val(row, last), n = row[1](m);
  console.log(`| ${row[0]} | ${fmt(b)} | ${fmt(l)} | ${fmt(n)} | ${judge(row[2], l, n)} |`);
}
console.log(`\ncheck.js: ${m.checkOk ? "OK" : "ERRORS (fix before shipping)"}. Strong rates are shown without a verdict: the gap between sides is a known open issue that only an outside re-rating can settle (ROADMAP Phase 1).`);
const due = periodicDue(hist);
if (due.length) {
  console.log("\n## Periodic passes\n");
  for (const p of due) console.log(`- ${p.due ? (p.needsOwner ? "WAITING ON OWNER" : "DUE") : "ok"}: ${p.name} (${p.why}). ${p.due ? p.how : ""}`.trimEnd());
}

if (opt("save")) {
  const num = k => (opt(k) === undefined || opt(k) === true ? null : Number(opt(k)));
  hist.push({ date: today, label: String(opt("save")), agent: opt("agent") === undefined ? null : String(opt("agent")), minutes: num("minutes"), units: num("units"), reviewerFixes: num("fixes"), rejected: num("rejected"), stopped: typeof opt("stopped") === "string" ? opt("stopped") : null, metrics: m });
  fs.writeFileSync(HIST, JSON.stringify(hist, null, 1) + "\n");
  console.log(`\nSaved to loop/scorecard.json (${hist.length} rows).`);
}
