# Applied 2026-12-04 (hour run): bodies for energy e4a1 and e5a1, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
f='data/threads/energy.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
for k in ('e4a1','e5a1'): assert not m[k].get('body')
m['e4a1']['body']=[
 "This reply answers the claim that tech companies' emissions are still rising despite their clean-power deals. It doesn't deny the rise. It says the breakdown matters: the part tied to electricity is falling, and most of the growth comes from building.",
 "Its evidence is Google's 2026 environmental report, which covers 2025. Google says its emissions from the electricity it buys fell 3% from 2024, even as its electricity use rose 37%. Its supply-chain emissions, from making hardware and building data centers, rose about 25%, and that is where most of the increase came from. Its direct emissions, mostly from backup generators, rose 20%. These are Google's own figures.",
 "This shows that clean-power purchases are working on the electricity side. It doesn't show total emissions will fall, since building and hardware are growing fast, and they are harder to clean up than electricity. It also covers one company, and Microsoft's figures, cited in the reply above, rose too.",
]
m['e5a1']['body']=[
 "This reply answers the claim that data centers' health costs are real, unevenly spread and mostly unpriced. It says the figures are estimates, and that the fixes their own authors propose are rules, not giving up AI.",
 "The figures cited, from an MIT study and from a Caltech and UC Riverside preprint, come from models of how pollution spreads and how fast data centers grow. Their results depend on assumptions about growth and about how clean the grid becomes, so a projection for 2028 can move a lot if those change. The preprint's authors themselves recommend reporting standards for air pollution from data centers and payments to the hardest-hit communities.",
 "This shows that the harm, as estimated, can be addressed through policy. It doesn't show the estimates are too high, or that the policies will be adopted: a modeled cost is still the best available picture of a real harm, and until rules are in place, the communities near power plants and generators bear it.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in m[k]['body']) for k in ('e4a1','e5a1')])
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: source wording for electricity-related emissions,
# no causal claim about clean-power purchases and the carbon-free share added, unsourced glosses dropped, "claim
# above", "some low-income communities". Declined for now (in leads): retitling e4a1 and e5a1.
