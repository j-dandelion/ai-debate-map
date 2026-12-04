# Applied 2026-12-04 (hour run): body for abundance ab1a, a reply that had none. Built only from facts in its summary,
# its parent's summary and sources already in the map. Do not re-run.
import json
f='data/threads/abundance.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
assert not m['ab1a'].get('body')
m['ab1a']['body']=[
 "This reply answers the point that serious estimates of AI's economic effect are much more modest than talk of abundance: the economist Daron Acemoglu estimated a productivity gain of only about 0.7% over ten years, and Goldman Sachs forecast about 7% added to global GDP. It says those estimates are tied to what AI could do when they were made.",
 "Its main target is an assumption inside Acemoglu's estimate: that AI could profitably do only about 5% of tasks. The reply argues that this share is not fixed. It points to METR, a group that measures AI capabilities. Its Time Horizon 1.1 update, from January 2026, tracks how long a task AI systems can complete at a set success rate. If capabilities keep compounding, the reply says, an estimate built on today's share of tasks ages quickly.",
 "This shows that the modest estimates rest on an assumption that may not hold. It doesn't show that capabilities will keep growing at the same pace, or that more capable systems will turn into the large gains that abundance would require.",
]
if 'acemoglu' not in m['ab1a']['src']: m['ab1a']['src'].insert(0,'acemoglu')
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['ab1a']['body']))

# Reviewer fixes (Haiku, 2026-12-04): split the METR sentence and said 'at a set success rate', added the Acemoglu source for the 5% assumption. Declined: a Goldman time frame (not in the cited sources; listed in leads); title change listed in leads.
