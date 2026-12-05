# Applied 2026-12-05 (hour run): bodies for rsi ri2a1 and ri2b1, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
t=json.load(open('data/threads/rsi.json')); m={x['id']:x for x in t['nodes']}
a=m['ri2a1']; b=m['ri2b1']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that AI can now run whole experiments, as in an April 2026 test that Anthropic reports, where nine AI agents recovered 97% of a performance gap against 23% for two human researchers.",
 "It says those tasks were well-defined and checkable. The test had a clear score, humans chose the problem, and Anthropic itself says the result didn't transfer cleanly to production-scale models. OpenAI describes its own research intern as doing well-defined tasks under human direction. Anthropic says it is unclear whether current methods can produce research taste, meaning the judgment to pick good questions. Both statements are the labs describing their own work. On this view, success where answers are easy to score doesn't show success where they aren't.",
 "This shows that the evidence so far comes from tasks with a clear score. It doesn't show that AI can't do open-ended research; whether the results carry over is unknown, and Anthropic itself says this one didn't transfer cleanly.",
]
b['body']=[
 "This reply answers the point that bottlenecks don't rule out a runaway speed-up, since a 2026 analysis of automated AI research found that diminishing returns alone wouldn't rule out an intelligence explosion.",
 "It points to a condition in the same analysis. A speed-up driven by software alone isn't possible if experiments need proportionally more computing as frontier training runs grow, and the analysis says it is unclear whether they do. The reply adds that chips and energy are physical limits that faster coding can't remove, so on this view hardware and power would still limit how fast research can go.",
 "This shows where the question turns: on how the cost of experiments scales. It doesn't show which way it turns, since nobody has settled that yet.",
]
open('data/threads/rsi.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: Anthropic's figures labelled as its own; "both labs say so" narrowed to what
# Anthropic said (ri2a1's take line too); "research taste" explained; an editorial clause left to the take line.
# Declined: copying anthropic_aar onto ri2a1 (the figures are the parent's, and are cited there).
t=json.load(open('data/threads/rsi.json')); m={x['id']:x for x in t['nodes']}
a=m['ri2a1']; o="and both labs say so themselves."; assert a['tk'].count(o)==1
a['tk']=a['tk'].replace(o,"and the labs' own descriptions of their tools stop short of claiming it.")
open('data/threads/rsi.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
