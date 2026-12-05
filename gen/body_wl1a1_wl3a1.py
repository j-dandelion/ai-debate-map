# Applied 2026-12-05 (hour run): bodies for wall wl1a1 and wl3a1, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
t=json.load(open('data/threads/wall.json')); m={x['id']:x for x in t['nodes']}
a=m['wl1a1']; b=m['wl3a1']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that outside trackers show AI capabilities still climbing fast, with Epoch's capability index and METR's measure of task length both rising steadily.",
 "It says benchmarks aren't the world. Tests max out and can be gamed, and METR's tasks are mostly software; METR itself says its suite is nearly saturated. Epoch rates the ARC-AGI-3 test as flawed: GPT-6 Astra scored 62.7% in the standard setup and 98.6% in a setup that keeps the model's reasoning between steps. And a 2025 MIT report, as Fortune covered it, found that most generative AI pilots at companies had no measurable effect on profits.",
 "This shows that rising scores don't by themselves mean rising value in use. It doesn't show that the measured trend is false; the two sides are watching different numbers.",
]
b['body']=[
 "This reply answers the point that faster coding isn't faster progress, since deciding what to try, reviewing results and getting enough computing power can become the limits.",
 "It says AI can now run whole experiments, at least in one lab test. Anthropic reports that in an April 2026 test, nine AI agents, each given a vague starting direction, came up with their own research ideas, ran the experiments and recovered 97% of a performance gap in about 800 hours of work, roughly $18,000 of computing. Two human researchers recovered 23% in about a week. Anthropic chose the problem, set up the scoring and reported the result itself.",
 "This shows AI doing more of the research loop than writing code, in this one trial. It doesn't show faster progress for the field: Anthropic says the best method showed no significant gain on a production-scale model, which its authors say may reflect how early the trial was.",
]
open('data/threads/wall.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: "generative AI pilots" as the source says; the Anthropic trial kept to one lab
# test, in body and title (wl3a's body updated if it quoted the old title); an unconfirmed maker attribution cut.
t=json.load(open('data/threads/wall.json')); m={x['id']:x for x in t['nodes']}
b=m['wl3a1']; assert b['t']=="AI can now run whole experiments, not just write code"
b['t']="In one lab test, AI agents ran whole experiments"
p=m['wl3a']
for k,x in enumerate(p.get('body',[])):
    p['body'][k]=x.replace("The reply below says AI can now run whole experiments, not just write code.","The reply below says that, in one lab test, AI agents ran whole experiments.")
open('data/threads/wall.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
assert any("in one lab test, AI agents" in x for x in p["body"])
f='data/threads/rsi.json'; s=open(f).read(); o="“AI can now run whole experiments, not just write code”, in the “Is AI progress hitting a wall?” debate."
assert s.count(o)==1; open(f,'w').write(s.replace(o,"“In one lab test, AI agents ran whole experiments”, in the “Is AI progress hitting a wall?” debate."))
