# Applied 2026-12-04 (hour run): bodies for dctown dc1 and dc2, first replies that had none. Built only from
# facts already in their summaries and sources (Loudoun County; The Register on Virginia; Brookings). Do not re-run.
import json
f='data/threads/dctown.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
for k in ('dc1','dc2'): assert not m[k].get('body')
m['dc1']['body']=[
 "This reply answers the question of whether a town should welcome a new data center. It says yes, for the money: data centers pay large tax bills, and those bills can lower taxes for everyone else.",
 "Its main example is Loudoun County, Virginia, which hosts many data centers. The county says its data-center tax revenue let it cut its property tax rate from $1.145 to $0.805 per $100 of value between 2016 and 2026. At the state level, Virginia's government cites an estimate by its legislative watchdog that data centers support 74,000 jobs and $9.1 billion of the state's economy.",
 "This shows what a large cluster can do for a local budget. It doesn't show what a single new data center would do for a typical town, since Loudoun's scale is unusual. The county's figures are its own, and the state's job figure is an estimate for all of Virginia, not a count of jobs inside the buildings. The next reply looks at how much of the revenue states give back in tax breaks.",
]
m['dc2']['body']=[
 "This reply answers the question of whether a town should welcome a new data center. It says the jobs case is weak: data centers are expensive buildings that need few people to run once they're built.",
 "Its evidence is a 2026 Brookings study of about 1,500 US data centers. In a typical case, a county's first large data center added roughly 100 to 200 jobs, and local wages didn't rise. Home prices in those counties rose 2% to 5%, which helps people who already own homes and raises costs for people trying to buy.",
 "This shows a data center isn't a large direct source of jobs. It doesn't settle whether a town should accept one, because jobs are only part of the case: tax revenue is the main argument for them, and the costs include land, power and water. The next reply points to growth in related tech jobs that the same study found over a longer period.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in m[k]['body']) for k in ('dc1','dc2')])
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: removed claims beyond the summaries (who
# gains from home prices, "main argument", how the state job figure was counted), "over a decade". Declined:
# retitling dc2 (outside this unit; dc2a answers the "lasting" point).
