# Applied 2026-12-04 (hour run): body for safer sf1a, a reply that had none. Built only from facts in its summary and
# sources already in the map. Do not re-run.
import json
f='data/threads/safer.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
assert not m['sf1a'].get('body')
m['sf1a']['body']=[
 "This reply answers the objection that Waymo is grading itself, since most of the safety data comes from Waymo and is compared against human benchmarks Waymo builds. It says an outside study reaches a similar answer.",
 "Its first point is about the comparison: the benchmark is human drivers in the same cities where the robotaxis run, not drivers everywhere. Its second is an outside study. In July 2026 the Insurance Institute for Highway Safety, a research group funded by insurers, reported lower crash rates for Waymo's driverless cars than for people, after cleaning up the federal crash reports it worked from.",
 "This shows that the safety finding doesn't rest only on Waymo's own numbers. It doesn't show that the result holds for other companies' systems, in other cities, or in weather and roads the cars haven't yet driven at scale.",
]
w=m['sf1a']['why']; assert w=='An insurer-funded group, with no stake in Waymo, reached the same result.'
m['sf1a']['why']='An insurer-funded group, not Waymo, reached a similar result.'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['sf1a']['body']))

# Reviewer fixes (Haiku, 2026-12-04): 'an outside study', 'lower crash rates', dropped an inference about insurers, why field 'not Waymo... similar'. Declined for now: the federal-reports note (needs the IIHS page) and the title change (listed in leads).
