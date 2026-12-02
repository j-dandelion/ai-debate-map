# Applied 2026-12-02: opening body for water w0 (Pacific Institute Sept 2026; Ceres Aug 2026; 'Small Bottle,
# Big Pipe' 2026). Search excerpts only. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['pacinst_dc26']={'title':'Pacific Institute: How much water do data centers use, and why does it matter? (issue brief, Sep 2026)','url':'https://pacinst.org/wp-content/uploads/2026/09/Issue-Brief_AI-Data-Centers-2026_Final.pdf'}
S['ceres_newsweek']={'title':'Newsweek: Map shows states using the most water for data centers (on Ceres’s Aug 2026 report)','url':'https://www.newsweek.com/map-shows-states-using-the-most-water-for-data-centers-12374846'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/water.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['w0']
n['body']=[
"This opening argues that data centers drain water from the communities around them. Cooling takes water, often treated drinking water from local public systems, and about a quarter of data centers sit in areas already under water stress.",
"The amounts vary enormously by site. A September 2026 brief from the Pacific Institute, a water research group, put a single facility's daily use anywhere from 270 gallons to 3.9 million, with about 74% of the water withdrawn by a typical site consumed rather than returned to the local water basin. A 2026 preprint estimated US data centers could need 697 to 1,451 million gallons a day of new water capacity through 2030 if current use rates hold, comparable to New York City's supply.",
"Power plants add more. Ceres, a sustainability nonprofit, estimated in August 2026 that generating electricity for data centers in seven states drew about 3.4 trillion gallons of freshwater a year; in Arizona, 79% of that generation was in water-stressed areas. Withdrawal counts water that is later returned, so it runs far higher than consumption.",
"The opening shows real local strain in dry places. It doesn't show data centers are large water users nationally, which the replies below dispute.",
]
n['src']=['wef','pipe','pacinst_dc26','ceres_newsweek']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 2-5 applied; 1 kept (the public-water claim is the opening's reviewed summary, from the 'pipe' source).
