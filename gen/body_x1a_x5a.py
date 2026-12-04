# Applied 2026-12-04 (hour run): bodies for xrisk x1a and x5a, replies that had none. Built only from facts in their
# summaries and sources already in the map. Do not re-run.
import json
f='data/threads/xrisk.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
for k in ('x1a','x5a'): assert not m[k].get('body')
m['x1a']['body']=[
 "This reply answers the claim that smarter-than-human AI is a leap from today's systems, which only predict the next word and still fail at simple tasks. It says that description undersells how fast capabilities are rising.",
 "The International AI Safety Report 2026 notes that leading systems now reach gold-medal level on Math Olympiad problems and beat PhD experts on science tests. In cybersecurity, Anthropic reported in May 2026 that one of its models, through its Project Glasswing, helped partners find more than 10,000 serious software vulnerabilities, and that it was the first model to complete both of the UK government's simulated cyberattacks from start to finish. Those cyber results are the company's own account.",
 "This shows that today's systems do more than autocomplete, in demanding areas. It doesn't show they are on a path to the goal-driven, smarter-than-human systems the extinction scenario supposes, or that test scores carry over to acting in the world. Strong results on set problems can sit alongside failures at simple tasks.",
]
m['x5a']['body']=[
 "This reply answers the claim that there is no realistic path from smart AI to killing everyone, because no AI could seize power without being challenged. It says the danger doesn't need a seizure at all.",
 "It draws on a 2025 paper by Kulveit and colleagues on gradual disempowerment. They argue that as AI gets cheaper and better at work, decision-making and even culture, people and institutions will hand over control one reasonable step at a time. No single AI or plan is needed, and there is no moment of takeover for anyone to resist. Each step makes sense on its own, which is what makes the overall drift hard to stop.",
 "This shows a way to lose control that the objection doesn't cover. It doesn't show the drift is happening or can't be checked: it is an argument about where incentives lead, not a measurement. One reply argues that each handover is a choice rules can limit; another, that many competing AI systems would keep each other in check.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in m[k]['body']) for k in ('x1a','x5a')])
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: x5a hedged to what the paper argues ("could"),
# unsourced "hard to stop" and "incentives" dropped, the parent's framing kept, "losing control" rather than
# "the danger". Not done (in leads): add the International AI Safety Report itself as a source for x1a.
