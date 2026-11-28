// In-depth bodies for the remaining moves of "AI is completely fine, there are no real ethical concerns".
const fs = require("fs");
const p = __dirname + "/../data/threads/noethics.json";
const t = JSON.parse(fs.readFileSync(p, "utf8"));
const N = Object.fromEntries(t.nodes.map(n => [n.id, n]));
const B = {
 ne1a: [
  "This reply accepts that the harms are real and disputes who they belong to. A deepfake made with an image generator is a wrong committed by the person who made it. Pirated books in a training set are a wrong committed by the company that copied them. Neither is committed by a nurse who asks a chatbot to tidy up a shift handover note.",
  "On this view, ethics is about what you do and what you could reasonably prevent. Ordinary users can't stop deepfake abuse by abstaining, and they don't control how companies gather training data. The people who can act on those harms are the abusers, the companies, the courts and the lawmakers, and that's where pressure belongs.",
  "It's the same logic people apply to most tools. Cars are used in robberies and phones in scams, and we don't usually ask drivers or phone owners to justify themselves. We ask for laws against the misuse."
 ],
 ne1a1: [
  "Moving the big harms to builders and lawmakers doesn't leave ordinary use with nothing to think about. It leaves it with ordinary questions, the kind people already ask about other tools and services.",
  "Some are about where the tool came from: whose writing, art or code trained it, and whether those people agreed. Some are about what you put into it: client files, medical details or a friend's message pasted into a service that may store it. And some are about honesty: whether a teacher, editor or employer expects to know that a piece of work was written with AI.",
  "None of these make using AI wrong. They're the same kind of judgment calls people make about which shops to buy from or what to post online. But a judgment call is still an ethical question. 'Usually fine, with some real questions' is a defensible position. 'No concerns at all' skips the questions entirely."
 ],
 ne2a: [
  "This is the most serious version of the 'no concerns' position: not that critics are hysterical, but that each specific worry turns out smaller when you check the numbers.",
  "Energy is the clearest example. Google reported that a median text prompt to its Gemini assistant uses about 0.24 watt-hours, roughly what a TV uses in under nine seconds. Jobs are another. Yale's Budget Lab found the overall mix of US jobs stable for 33 months after ChatGPT launched, and Stanford researchers find no sign of job losses across the whole economy.",
  "Bias, defenders argue, is easier to catch in software than in people. Researchers can send the same résumé to a model thousands of times with only the name changed, which is exactly how University of Washington researchers caught AI ranking tools favoring some names. Doing the same audit on human hiring managers is far harder.",
  "On this view, the concerns are worth checking, and checking them mostly shrinks them."
 ],
 ne2a1: [
  "The previous reply is a real argument, and on some points the evidence backs it. A single text prompt really does use little energy, and economy-wide job numbers really have held up so far.",
  "But look at what it had to do to make its case. It took each concern seriously, measured it, and argued it was smaller than critics claim. That's what having a concern looks like. A concern that's smaller than feared is still a concern: the per-prompt energy is small, but data centers' total demand is a planning problem for whole regions, and while overall jobs held up, entry-level hiring in AI-exposed work fell.",
  "So the reply ends up on the other side of the opening. 'There are no real ethical concerns' and 'the concerns are real but often overstated' are different positions. The second can be argued case by case and often wins. The first can't survive even the reply written to defend it."
 ],
 ne3a: [
  "Almost every major technology has created losers. Cars ended the livelihoods of carriage makers and stable hands and brought road deaths. Electricity and the internet wiped out whole lines of work. We still judge them by their overall effect, and almost no one wants to go back.",
  "This reply asks for the same test for AI. Some people will pay real costs, and they deserve help: retraining, income support, compensation where their work was taken. But the existence of losers doesn't make a technology unethical to use. If it did, no technology would pass.",
  "Defenders add that AI's potential benefits are unusually large: faster science, earlier diagnoses, and expert help for people who could never afford it. Weighed against those, they argue, the costs are real but don't change the verdict."
 ]
};
for (const [id, body] of Object.entries(B)) { if (!N[id]) throw new Error(id); N[id].body = body; }
N.ne2a.src = [...new Set([...(N.ne2a.src || []), "google", "yale", "canaries", "uw_bias"])];
N.ne2a1.src = [...new Set([...(N.ne2a1.src || []), "google", "canaries"])];
N.ne1a1.src = [...new Set([...(N.ne1a1.src || []), "bartz"])];
N.ne3a.xr = [...(N.ne3a.xr || []).filter(x => x.to !== "bn0"), { to: "bn0", note: "The full case: 'AI could be one of the most beneficial technologies ever'" }];
fs.writeFileSync(p, JSON.stringify(t, null, 1) + "\n");
for (const id of Object.keys(B)) console.log(id, B[id].join(" ").split(/\s+/).length);
