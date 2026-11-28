// Adds the "Refusing AI is like refusing a tractor" argument to the "never" debate (listening lead, Nov 28 2026).
const fs = require("fs");
const R = __dirname + "/../data/";
const rd = f => JSON.parse(fs.readFileSync(R + f, "utf8"));
const wr = (f, o) => fs.writeFileSync(R + f, JSON.stringify(o, null, 1) + "\n");
const C = "2026-11";
const S = rd("sources.json");
Object.assign(S, {
  tractor_sf: { title: "Startup Fortune: The anti-AI backlash is starting to sound like a farmer refusing a tractor (Jun 2026)", url: "https://startupfortune.com/the-anti-ai-backlash-is-starting-to-sound-like-a-farmer-refusing-a-tractor-and-everyone-is-noticing/" },
  ers_transform: { title: "USDA ERS: The 20th century transformation of U.S. agriculture and farm policy (2005)", url: "https://www.ers.usda.gov/publications/44198" },
  sb_farmjobs: { title: "strategy+business: U.S. farms still feed the world, but farm jobs dwindle", url: "https://strategy-business.com/blog/US-Farms-Still-Feed-the-World-But-Farm-Jobs-Dwindle" }
});
wr("sources.json", S);
const t = rd("threads/never.json");
const root = t.nodes[0];
if (!root.n.includes("n6")) root.n.push("n6");
t.nodes.push(
 { id: "n6", w: "d", s: 2, t: "Refusing AI is like refusing a tractor",
   x: "Nobody remembers the farmers who refused tractors as heroes. Machines let a small share of the old workforce feed everyone. Calling a new labor-saving tool unethical puts critics on the wrong side of a pattern that has played out many times.",
   by: "Tech workers, investors and many everyday users, especially on X and Reddit",
   src: ["tractor_sf", "ers_transform"], n: ["n6a"], checked: C },
 { id: "n6a", w: "c", s: 2, t: "The farmer owned the tractor",
   x: "A tractor extended what a farmer could do, and the farmer kept farming and kept the gains. Much generative AI replaces a worker's output instead: a writer whose client switches to AI drafts gets no tractor. The analogy fits the business buying the tool, not the person it replaces.",
   src: ["tractor_sf"], n: ["n6a1"], xr: [{ to: "wr1", note: "Who gets the gains: the wealth debate" }], checked: C },
 { id: "n6a1", w: "d", s: 2, t: "Farm jobs vanished, and people found better ones",
   x: "Farms employed close to half of US workers around 1900 and about 2% today, and living standards rose for nearly everyone. Displacement was real, but the long-run record of mechanization is strongly positive.",
   src: ["ers_transform", "sb_farmjobs"], n: [], xr: [{ to: "j1", note: "The same argument in the jobs debate" }],
   cx: "Whether AI's displacement will be absorbed the way farm mechanization's was, and who pays in the meantime.",
   tk: "The tractor comparison is better than critics allow and worse than its fans think. Society gained enormously from it, and many farm families paid for that over decades. That's the honest version of the analogy.",
   kind: "prediction", checked: C }
);
wr("threads/never.json", t);
console.log("ok");
