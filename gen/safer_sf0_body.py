# Applied 2026-12-02: opening body for safer sf0 (Waymo through June 2026; IIHS July 2026). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['iihs_preprint']={'title':'IIHS: Rise of the machines, crash experiences of highly automated vehicles and human drivers (preprint submitted to a journal, Jul 2026)','url':'https://www.iihs.org/api/datastoredocument/bibliography/2374'}
S['waymo_sep26']={'title':'Waymo: Safety data update through June 2026 (Sep 24, 2026; company data)','url':'https://waymo.com/blog/shorts/safetydata-september26/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/safer.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['sf0']
n['body']=[
"This opening argues that for some jobs AI is already safer than the people who do them, and that driving is the clearest case. Human drivers get tired, distracted and impaired; a system that doesn't could prevent many injuries.",
"Its main evidence is Waymo's driverless taxis. Waymo reports that across 271 million miles with no human driver, through June 2026, in Phoenix, the San Francisco Bay Area, Los Angeles, Austin and Atlanta, its cars were involved in 82% fewer injury crashes and 95% fewer crashes causing serious injury or death than human drivers in the same areas would be expected to have. These are the company's own figures.",
"An outside check points the same way. The Insurance Institute for Highway Safety, which is funded by insurers, studied about 50 million driverless miles from 2021 to 2024 in four cities and found Waymo cars were in 68% fewer crashes of the kind people report to the police, and 81% fewer injury crashes, per mile driven. Its president said the cars are safer than human drivers on a limited scale.",
"The opening shows strong results for one company in a few cities. It doesn't show the same holds elsewhere or for other companies, and the replies below question who measures and how far the results travel.",
]
n['src']=['waymo','waymo_sep26','waymo_iihs','iihs_preprint']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 5 (summary's mileage corrected to 271 million).
