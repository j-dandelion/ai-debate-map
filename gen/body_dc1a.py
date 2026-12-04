# Applied 2026-12-04 (hour run): body for dctown dc1a, a reply that had none. Built only from facts in its summary and
# sources already in the map. Do not re-run.
import json
f='data/threads/dctown.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
assert not m['dc1a'].get('body')
m['dc1a']['body']=[
 "This reply answers the claim that data centers pay large tax bills, with Loudoun County, Virginia, as the main example. It says states give some of that money back through tax breaks.",
 "Its first figure is from Virginia: the state gave up $1.6 billion in data-center tax exemptions in fiscal 2025, up 118% in a year, as reported by The Register. A Good Jobs First study, described by Bloomberg Government, found at least 10 states each losing more than $100 million a year to such breaks, over $3 billion in total. And Loudoun County itself expects its data-center revenue to level off within 5 to 10 years.",
 "This shows that a county's gain and a state's cost can both be true at once, and that the gain may stop growing. It doesn't show that the breaks cost more than the revenue and jobs they bring in, since the sources report a county's revenue and states' tax losses without netting the two against each other.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['dc1a']['body']))

# Reviewer fixes (Haiku, 2026-12-04): 'some', 'stop growing', netting wording. Declined: moving the body (dc1a is the end point, so it is already on the right node).
