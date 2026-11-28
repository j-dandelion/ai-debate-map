// SUPERSEDED: the reviewed text lives in data/threads/benefits.json and data/sources.json. Do not re-run this script; it would restore the pre-review bodies.
// Depth: finish the benefits debate, and give skeptics the last word on the "start slow" branch (reviewer note).
const fs = require("fs");
const R = __dirname + "/../data/";
const rd = f => JSON.parse(fs.readFileSync(R + f, "utf8"));
const wr = (f, o) => fs.writeFileSync(R + f, JSON.stringify(o, null, 1) + "\n");
const S = rd("sources.json");
Object.assign(S, {
  nrc_meter: { title: "US Nuclear Regulatory Commission: \"Too cheap to meter\", a history of the phrase", url: "https://www.nrc.gov/reading-rm/basic-ref/students/history-101/too-cheap-to-meter.html" },
  ieee_meter: { title: "IEEE Spectrum: \"Too cheap to meter\" nuclear power revisited", url: "https://spectrum.ieee.org/energy/nuclear/too-cheap-to-meter-nuclear-power-revisited" }
});
wr("sources.json", S);
const p = "threads/benefits.json", t = rd(p);
const N = Object.fromEntries(t.nodes.map(n => [n.id, n]));
const B = {
 bn1a: [
  "Big claims about AI in science sometimes collapse when outside experts look closely. In 2023, Google DeepMind announced that its GNoME tool had found 2.2 million new crystal structures, including about 380,000 stable ones, and described it as an order-of-magnitude expansion of known materials.",
  "Two materials chemists at UC Santa Barbara sampled the list and reported that they hadn't found any strikingly novel compounds. Many entries looked like known structures with atoms swapped. A related claim, that a robotic lab had used AI to make dozens of new materials in a few weeks, was also disputed by chemists who found that many weren't new or weren't what was claimed.",
  "None of this means AI can't help science. It means headline numbers from companies deserve the same scrutiny as any other result, and that 'AI discovered X' should be read as a claim to check, not a fact."
 ],
 bn1a1: [
  "Science is built to sort real results from overclaims, and that process is working here. GNoME's numbers were questioned within months, in a peer-reviewed journal, by experts in the field.",
  "The results this debate's case rests on have passed much tougher tests. AlphaFold's predictions have been checked against laboratory structures for years and are used by researchers worldwide. AI weather models are scored against real weather every day, and Europe's main forecasting center made one operational only after it matched or beat the traditional model.",
  "An overstated press release about one tool doesn't undo the tools that work. If anything, the scrutiny is a sign that the real successes have earned their place."
 ],
 bn2a: [
  "For all the promise, no drug discovered by AI had full FDA approval as of October 2026. That matters because most drugs fail in later trials, where the question is no longer whether a drug is safe but whether it works.",
  "The same analysis that found AI-discovered drugs passing early safety trials 80% to 90% of the time found them succeeding about 40% of the time in mid-stage trials, roughly the industry's historical rate. Early trials mostly test whether a molecule is safe and behaves as expected in the body, which AI may be good at predicting. Whether it hits the disease hard enough to help patients is a different, harder question.",
  "The number of AI-discovered drugs that have reached later trials is also small, so even the early numbers could shift. Until approvals arrive, 'AI is transforming medicine' is a hope backed by encouraging signals, not a result."
 ],
 bn2a1: [
  "Drug development is slow by design. It normally takes 10 to 15 years from discovery to approval, and AI-native drug companies have only been bringing candidates to trials for about that long, so the lack of approvals so far isn't surprising.",
  "The pipeline is now reaching the stage where approvals happen. Insilico's rentosertib, found with AI for a fatal lung disease, began its final-stage trial in July 2026. Takeda's zasocitinib beat an approved rival in a final-stage psoriasis trial and is under priority FDA review, though it was designed with physics-based computer modeling rather than AI, so it wouldn't count as a first.",
  "On this view, judging AI drug discovery now is like judging a crop before harvest. The next few years of trial results will show whether the early signals hold."
 ],
 bn3a: [
  "The Nigerian tutoring trial is impressive, but look at how it worked. Students used the AI in pairs, after school, with teachers guiding the sessions, and with prompts designed to make them explain and practice rather than copy answers. The researchers themselves credit that structure.",
  "Most students don't use AI that way. In a 2026 survey of US teens, 59% said classmates regularly use chatbots to cheat. Without a teacher and a careful design, the same tool that tutored Nigerian students can do the homework instead.",
  "There's also the problem of confident errors. Someone who can't afford a lawyer or a doctor is also less able to tell when a chatbot's answer about a lease or a symptom is wrong. Cheap expertise helps most when it's right, and it can hurt most the people least able to check it."
 ],
 bn4a: [
  "Many of AI's safety benefits have a matching risk. A model that finds software flaws so defenders can fix them can find the same flaws for attackers. Tools that write code can write malware, and tools that test systems can probe them for weaknesses.",
  "This is the 'dual use' problem, and it shows up across the benefits list. Models that help design drugs could help design toxins. Systems that describe images for blind users can also identify faces for surveillance.",
  "None of that cancels the benefits, but it changes the accounting. Each benefit has to be weighed against what the same capability makes easier for people who want to cause harm, and who gets access first matters as much as what the tool can do."
 ],
 bn5a: [
  "Big general-purpose technologies usually look disappointing at first. Electric power was commercially available by the early 1880s, yet US productivity didn't leap until the 1920s, four decades later. Economic historian Paul David showed why: factories first swapped a steam engine for an electric one and changed little else. The gains came when factories were redesigned around many small motors.",
  "Computers followed the same pattern. For years, economists noted that computers were everywhere except in the productivity statistics, until the late 1990s, when the gains finally showed up.",
  "On this view, small early estimates for AI are what you'd expect. The tools exist, but businesses haven't yet reorganized work around them, and that reorganization is where most of the payoff comes from."
 ]
};
for (const [id, body] of Object.entries(B)) { if (!N[id]) throw new Error(id); N[id].body = body; }
N.bn2a1.src = [...new Set([...N.bn2a1.src, "drug_timeline"])];
N.bn3a.src = [...new Set([...N.bn3a.src, "wb_nigeria"])];
N.bn5a.src = [...new Set([...N.bn5a.src, "david_dynamo"])];
// Skeptic reply to "Big technologies start slow", which takes over the end point.
const a = N.bn5a;
if (!N.bn5a1) {
  const end = { cx: a.cx, tk: a.tk, kind: a.kind };
  delete a.cx; delete a.tk; delete a.kind; a.n = ["bn5a1"];
  t.nodes.splice(t.nodes.indexOf(a) + 1, 0, {
    id: "bn5a1", w: "c", s: 2, t: "Plenty of 'next electricity' promises fell short",
    x: "In 1954, the head of the US Atomic Energy Commission said our children would have electricity too cheap to meter. In 1971, a successor predicted nuclear plants would make nearly all the world's electricity by 2000. Nuclear power became important, but nowhere near that. Slow starts don't guarantee big finishes.",
    src: ["nrc_meter", "ieee_meter"], n: [], ...end, checked: "2026-11" });
}
wr(p, t);
for (const id of Object.keys(B)) console.log(id, B[id].join(" ").split(/\s+/).length);
