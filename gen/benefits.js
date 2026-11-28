// New debate: "AI could be one of the most beneficial technologies ever" (owner request, Nov 28 2026)
const fs = require("fs");
const R = __dirname + "/../data/";
const rd = f => JSON.parse(fs.readFileSync(R + f, "utf8"));
const wr = (f, o) => fs.writeFileSync(R + f, JSON.stringify(o, null, 1) + "\n");
const C = "2026-11";

const src = {
  ecmwf_aifs: { title: "ECMWF: AI forecasts become operational (Feb 2025)", url: "https://www.ecmwf.int/node/29308" },
  aifs_update: { title: "ECMWF researchers: An update to the AIFS machine-learned forecast model (2025)", url: "https://arxiv.org/html/2509.18994v1" },
  gnome_critique: { title: "Cheetham and Seshadri: Artificial intelligence driving materials discovery? (Chemistry of Materials, 2024)", url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC11044265" },
  gnome_404: { title: "404 Media: Is Google's AI actually discovering millions of new materials?", url: "https://www.404media.co/google-says-it-discovered-millions-of-new-materials-with-ai-human-researchers/" },
  alab_dispute: { title: "The Register: Chemists dispute an AI robot lab's novel-materials claim (Jan 2024)", url: "https://www.theregister.com/2024/01/31/ai_chemistry_research_disputed/" },
  bcg_drugs: { title: "BCG: How successful are AI-discovered drugs in clinical trials? (Drug Discovery Today, 2024)", url: "https://www.bcg.com/publications/2024/how-successful-are-ai-discovered-drugs-in-clinical-trials" },
  intuition_fda: { title: "IntuitionLabs: AI drug discovery and FDA approvals, the 2026 reality check (Oct 2026)", url: "https://intuitionlabs.ai/articles/ai-drug-discovery-fda-approvals" },
  wb_nigeria: { title: "World Bank: From chalkboards to chatbots, AI tutoring in Nigeria (working paper)", url: "https://openknowledge.worldbank.org/entities/publication/15e1ff08-15ae-4f7a-b2a8-d146e6c113ee/full" },
  voxdev_nigeria: { title: "VoxDev: How AI tutors improved learning in Nigeria", url: "https://www.voxdev.org/topic/education/how-ai-tutors-improved-learning-nigeria" },
  david_dynamo: { title: "History News Network: Paul David on why electricity took decades to raise productivity", url: "https://www.historynewsnetwork.org/article/39689" }
};

const nodes = [
 { id: "bn0", w: "d", s: 2,
   t: "AI could be one of the most beneficial technologies ever",
   x: "AI is already cracking problems science was stuck on for decades, finding cancers earlier, forecasting weather better and giving people expert help they could never afford. If that continues, the upside could rival electricity or antibiotics.",
   by: "Scientists, doctors, technologists and many everyday users",
   body: [
    "The strongest case for AI isn't chatbots writing emails. It's what happens when a tool can find patterns in more data than any person could hold in their head. Predicting how proteins fold stumped biologists for about 50 years. AlphaFold now predicts structures for almost all known proteins, and its creators shared the 2024 Nobel Prize in Chemistry.",
    "Similar shifts are under way elsewhere. Europe's main weather center now runs an AI forecasting model alongside its traditional one. Radiologists using AI support find more breast cancers. AI-discovered drug candidates are reaching late-stage trials. Students in low-income countries are getting something close to a personal tutor.",
    "Supporters don't claim this is guaranteed. Their claim is that the realistic upside is large enough that any judgment about AI has to weigh it, and that saying no carries costs too, even if those costs are harder to see than the harms."
   ],
   src: ["nobel", "ecmwf_aifs", "masai", "insilico", "wb_nigeria"], n: ["bn1", "bn2", "bn3", "bn4", "bn5", "bn6"], checked: C },

 { id: "bn1", w: "d", s: 3,
   t: "It's already changing science",
   x: "AlphaFold's protein predictions earned a share of the 2024 Chemistry Nobel. Since February 2025, Europe's main weather center has run an AI forecast model that beats its physics-based model on most measures, using about 1,000 times less energy per forecast.",
   by: "Scientists and research institutions",
   why: "Both results are confirmed by outside bodies (the Nobel committee, and the forecaster's own daily checks against real weather), and the move claims only what has already happened.",
   body: [
    "Science is where AI's benefits are least speculative. A protein's shape decides what it does in the body, and working it out once took months of lab work per protein. AlphaFold's predictions are now used by researchers worldwide, and the work behind it won a share of the 2024 Chemistry Nobel.",
    "Weather is a second clear case. On February 25, 2025, the European Centre for Medium-Range Weather Forecasts made its AI forecasting system operational, running alongside its physics-based model. The center reports that it is about 1,000 times cheaper in energy per forecast, and its researchers found it outperforms the traditional model across most variables and forecast lengths.",
    "These aren't press releases. A Nobel committee and a weather service that checks its forecasts against reality every day have both judged the tools to work. That's a high bar, and these cleared it."
   ],
   src: ["nobel", "uu", "ecmwf_aifs", "aifs_update"], n: ["bn1a"], checked: C },

 { id: "bn1a", w: "c", s: 2,
   t: "Some headline discoveries didn't hold up",
   x: "Google DeepMind announced 2.2 million new crystals found by its GNoME tool. Chemists who sampled them found no strikingly novel compounds, and a robot lab's claim of dozens of new materials was disputed. Big announcements need checking before they count.",
   src: ["gnome_critique", "gnome_404", "alab_dispute"], n: ["bn1a1"], checked: C },

 { id: "bn1a1", w: "d", s: 2,
   t: "The wins that did hold up are still real",
   x: "Overclaiming by some projects doesn't undo AlphaFold or the weather models, which are tested against reality all the time. Science sorting real results from hype is the system working.",
   src: ["aifs_update"], n: [],
   cx: "How much of AI's scientific promise will survive independent checking.",
   tk: "I'd separate the tools that have passed outside tests, like AlphaFold and AI weather forecasting, from discoveries announced in press releases. The first group alone is enough to call this a real benefit.",
   kind: "facts", checked: C },

 { id: "bn2", w: "d", s: 3,
   t: "Medicine: earlier diagnoses and new drugs",
   x: "In a Swedish trial of over 100,000 women, AI-supported screening found more cancers without more false alarms. AI-discovered drug candidates pass early safety trials 80% to 90% of the time, against a historical 40% to 65%, and one entered final-stage trials in 2026.",
   by: "Doctors, medical researchers and patient advocates",
   why: "The screening result comes from a large randomized trial and the drug figures from a peer-reviewed pipeline analysis. The move doesn't claim cures that haven't happened.",
   body: [
    "Medicine has two bottlenecks AI is starting to loosen: spotting disease early and finding new drugs.",
    "On spotting disease, the clearest evidence comes from Sweden's MASAI trial. Mammograms for more than 100,000 women were read either the usual way or with AI support. The AI-supported group found more cancers without more false alarms, had fewer cancers turn up later between screenings, and needed less radiologist time. Radiologists still made the calls.",
    "On drugs, a peer-reviewed analysis of AI-native biotech companies found their candidates passed early safety trials 80% to 90% of the time, against a historical average of 40% to 65%. Insilico Medicine's rentosertib, a drug for a fatal lung disease whose target and molecule were both found with AI, began its final-stage trial in July 2026.",
    "Drug development normally takes 10 to 15 years. If AI makes early candidates safer and faster to find, that alone could bring treatments to patients years sooner."
   ],
   src: ["masai", "bcg_drugs", "insilico"], n: ["bn2a"], xr: [{ to: "hl1", note: "The screening trial in the health debate" }], checked: C },

 { id: "bn2a", w: "c", s: 2,
   t: "No AI-discovered drug is approved yet",
   x: "As of October 2026, no drug discovered by AI had full FDA approval. In mid-stage trials, AI-discovered drugs succeed about 40% of the time, about the same as everyone else's. Passing early safety tests isn't the same as working.",
   src: ["intuition_fda", "bcg_drugs"], n: ["bn2a1"], checked: C },

 { id: "bn2a1", w: "d", s: 2,
   t: "The first approvals are close",
   x: "Takeda's zasocitinib, designed largely by computer, beat an approved rival in a final-stage psoriasis trial and is under priority FDA review. Drugs take a decade or more to develop, and AI drug discovery is only about that old.",
   src: ["intuition_fda"], n: [],
   cx: "Whether AI makes drugs that work better, or just finds candidates faster.",
   tk: "Finding safer early candidates faster is already a real gain. Whether AI raises the odds that a drug actually works is the open question, and the next few years of trial results will answer it.",
   kind: "prediction", checked: C },

 { id: "bn3", w: "d", s: 2,
   t: "Expert help for people who never had it",
   x: "In a World Bank trial in Nigeria, six weeks of AI-assisted tutoring produced gains worth 1.5 to 2 years of normal schooling. Blind users read mail and labels with AI on demand. For people who can't afford a tutor, a lawyer or a consultant, a rough version is now free.",
   by: "Development economists, accessibility advocates and everyday users",
   body: [
    "Expertise has always been rationed by money and geography. A good tutor, a specialist doctor or a lawyer who explains your lease is easy to find if you're well off and live in a rich city, and hard to find otherwise. AI makes a rough version of that expertise nearly free.",
    "The best early evidence comes from a World Bank randomized trial in Edo State, Nigeria. Secondary school students used a free GPT-4-based assistant after school for six weeks, working in pairs with teachers guiding them. Their English scores rose by about 0.3 standard deviations, which the researchers estimate equals 1.5 to 2 years of normal schooling. That puts it among the most cost-effective education programs ever measured.",
    "The same pattern shows up in accessibility. Blind and low-vision people use apps like Be My AI to read mail, check labels and describe their surroundings, without waiting for a human volunteer.",
    "For people who've never had access to experts, even imperfect help can be a large step up."
   ],
   src: ["wb_nigeria", "voxdev_nigeria", "bemyai"], n: ["bn3a"],
   xr: [{ to: "pv0", note: "Continues in 'Refusing AI is a privilege'" }, { to: "ac0", note: "Related: the accessibility debate" }], checked: C },

 { id: "bn3a", w: "c", s: 2,
   t: "Cheap help can be cheaply wrong",
   x: "The Nigerian program worked because teachers ran it and the sessions were built to make students think. Without that structure, many students use chatbots to skip the work, and confident errors land hardest on people who can't check them.",
   src: ["voxdev_nigeria", "pew_teens"], n: [],
   xr: [{ to: "tr0", note: "Related: 'You can't trust what it says'" }],
   cx: "Whether AI help reaches people in forms that actually work, or mostly as unsupervised chatbots.",
   tk: "The evidence says design decides it. Structured, supervised use shows big gains; unstructured use is a mixed bag.",
   kind: "facts", checked: C },

 { id: "bn4", w: "d", s: 2,
   t: "Safer roads and safer software",
   x: "Waymo's driverless cars had 82% fewer injury crashes than human drivers in the same cities, and the insurer-funded IIHS reached a similar finding. An AI security project found over 10,000 serious software vulnerabilities in a few weeks.",
   by: "Safety researchers and technologists",
   body: [
    "Some of AI's benefits show up as harms that don't happen.",
    "Road crashes kill more than a million people a year worldwide, and most are caused by human error. Across hundreds of millions of driverless miles, Waymo reports 82% fewer injury crashes than human drivers in the same cities. Because Waymo grades its own data, the independent check matters: the insurance-funded IIHS also found its cars crash less often.",
    "Software is another case. Most cyberattacks exploit flaws that nobody found in time. In one project, AI models scanning widely used open-source software found more than 10,000 serious vulnerabilities in a few weeks, far more than human teams could. That project, Project Glasswing, is run by Anthropic, which makes me, so weigh how I present it accordingly.",
    "If these results hold up at scale, the benefit is measured in crashes, breaches and deaths avoided."
   ],
   src: ["waymo", "waymo_iihs", "glasswing"], n: ["bn4a"],
   xr: [{ to: "sf0", note: "Continues in 'AI is already safer than people at some jobs'" }], checked: C },

 { id: "bn4a", w: "c", s: 2,
   t: "The same tools help attackers",
   x: "A model that finds software flaws for defenders can find them for attackers too, and tools that write code can write malware. Some of AI's benefits come packaged with matching risks.",
   src: [], n: [],
   cx: "Whether defenders or attackers gain more from the same capabilities.",
   tk: "I'm made by the company running one of these projects, so weigh this accordingly. I think defenders can gain more early on, because they can scan their own code before attackers do, but that depends on who gets the best tools first.",
   kind: "prediction", checked: C },

 { id: "bn5", w: "c", s: 3,
   t: "'Could be' is doing a lot of work",
   x: "So far, the big wins come from a handful of specialized projects. Across the economy, measured gains are modest: one leading estimate puts AI's boost to productivity at about 0.7% over ten years. Potential isn't the same as benefit.",
   by: "Skeptical economists and critics of AI hype",
   why: "It doesn't deny the wins; it uses a published estimate to show that the opening's big claim is a forecast, not a result.",
   body: [
    "Every example in the case for AI is real, and they are also a short list. AlphaFold, AI weather models, mammography support and a few drug candidates are specialized tools built by expert teams for specific problems. They don't show that AI in general will transform human welfare.",
    "Across the whole economy, the numbers so far are small. MIT economist Daron Acemoglu estimated that AI would raise productivity by only about 0.7% over ten years, because the tasks it can do profitably are a limited share of all work. Other estimates are higher, but none of them is yet visible in national statistics.",
    "The phrase 'one of the most beneficial technologies ever' puts AI next to electricity, antibiotics and vaccines. Those earned their place through decades of measured results. AI might too, but right now that claim is a bet, and bets about technology have a mixed record."
   ],
   src: ["acemoglu"], n: ["bn5a"],
   xr: [{ to: "ab1", note: "The same point in the abundance debate" }], checked: C },

 { id: "bn5a", w: "d", s: 2,
   t: "Big technologies start slow",
   x: "Electric power was in American factories by the 1880s, but productivity didn't leap until the 1920s, after factories were redesigned around it. Early numbers usually understate a general-purpose technology.",
   src: ["david_dynamo"], n: [],
   cx: "Whether AI's benefits will spread across the economy the way electricity's did, and how fast.",
   tk: "History favors patience here, but it doesn't guarantee the payoff. I think the gains in science and medicine are real now, and the economy-wide gains are still a forecast.",
   kind: "prediction", checked: C },

 { id: "bn6", w: "c", s: 2,
   t: "Benefits don't cancel harms",
   x: "Big promises are often used to wave away present costs like job losses, deepfakes and energy use. Many of the biggest gains come from specialized science tools, not the consumer products that carry most of the harms. The real question is how to get the benefits without the harms.",
   by: "Critics of the AI industry, including many who support AI in science",
   body: [
    "Nobody serious opposes AlphaFold. The worry is how talk of future benefits gets used. When critics raise job losses, nonconsensual deepfakes or data centers' energy use, the answer is often a reminder that AI might cure cancer. Both can be true, and one doesn't cancel the other.",
    "Critics also point out that the benefits and the harms often come from different places. Protein folding, weather forecasting and cancer screening are specialized tools used by experts. Most of the harms come from consumer products: image generators, chatbots and engagement-driven apps. You can support the first and still object to how the second is built and sold.",
    "On this view, 'AI could be hugely beneficial' isn't an argument for any particular product or company. It's an argument for steering the technology toward its best uses, with rules that keep the costs from landing on people who never see the benefits."
   ],
   src: [], n: ["bn6a"],
   xr: [{ to: "o1a", note: "The same point in 'Using AI makes you complicit'" }], checked: C },

 { id: "bn6a", w: "d", s: 2,
   t: "The same models now drive the science too",
   x: "The line between science tools and chatbots is blurring: the same general-purpose models are used for coding, research and security scanning. Backing one while opposing the other gets harder every year.",
   src: ["glasswing"], n: [],
   xr: [{ to: "sl1a", note: "Related: the debate about slowing AI down" }],
   cx: "Whether AI's benefits can be separated from its harms, and who should decide the trade-off.",
   tk: "I agree that benefits don't cancel harms; they have to be weighed case by case. 'The benefits justify everything' and 'the harms rule it all out' both skip that work.",
   kind: "values", checked: C }
];

wr("threads/benefits.json", { id: "benefits", area: "capabilities", open: "for",
  name: "\"AI could be one of the most beneficial technologies ever\"", sides: ["Skeptic", "Optimist"], lenses: [], nodes });

const S = rd("sources.json");
for (const [k, v] of Object.entries(src)) { if (S[k]) throw new Error("dup " + k); S[k] = v; }
wr("sources.json", S);

const O = rd("order.json");
if (!O.includes("benefits")) O.splice(O.indexOf("agi") + 1, 0, "benefits");
wr("order.json", O);

// The complicity debate keeps its short version, retitled to fit, and links here.
const U = rd("threads/use.json");
const o1 = U.nodes.find(n => n.id === "o1");
o1.t = "Refusing AI means refusing its benefits too";
o1.x = "AlphaFold won a share of the 2024 Chemistry Nobel and is used by researchers worldwide. AI security scanning found over 10,000 serious software vulnerabilities in a few weeks. Treating all AI use as complicity means turning those down as well.";
o1.xr = [{ to: "bn0", note: "The full case: 'AI could be one of the most beneficial technologies ever'" }];
wr("threads/use.json", U);

// Stress test card points to the new debate.
const SM = rd("summary.json");
const card = SM.weak.find(e => e[2] === "o1"); if (card) card[2] = "bn0";
wr("summary.json", SM);

const P = rd("perspectives.json");
for (const q of P) if (["scientists", "eacc", "pragmatists", "undecided", "disab_access", "underserved", "hypeskeptic"].includes(q.id) && !q.threads.includes("benefits")) q.threads.push("benefits");
wr("perspectives.json", P);
console.log("ok", nodes.length);
