# Applied 2026-12-02: body for water w1a1a (Guardian June 2026 analysis via Tom's Hardware; Pacific Institute;
# 'Small Bottle, Big Pipe'). Search excerpts only. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['toms_hw_drought']={'title':'Tom’s Hardware: Most new US AI data centers are going up on drought land (on the Guardian’s June 2026 analysis)','url':'https://www.tomshardware.com/tech-industry/most-new-us-ai-data-centers-are-going-up-on-drought-land'}
S['constructconnect_water']={'title':'ConstructConnect: AI data center boom is running into America’s water problem (Jun 2026)','url':'https://news.constructconnect.com/ai-data-center-boom-is-running-into-americas-water-problem'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/water.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['w1a1a']
n['body']=[
"This reply answers the point that the water problem is really about where data centers are built. It agrees, and says siting is going badly.",
"A Guardian analysis in June 2026, using project data from Cleanview and the federal drought monitoring system, found that 517 of 809 planned US data centers, about two-thirds, are in places that had drought conditions over the past year; a similar share of existing data centers already sit in drought-hit areas. The paper reported that large tech companies often favor dry, thinly populated regions for cheap land and tax breaks. At the time, more than 60% of the lower 48 states was in some level of drought, the largest share on modern record.",
"Communities also struggle to learn what they're signing up for. The Pacific Institute noted in September 2026 that basic information about data centers' water use is limited, and a 2026 study of public water systems warned that host towns can face costly upgrades to meet peak demand.",
"Planned projects aren't guaranteed to be built, and some newer sites use closed-loop cooling that needs far less water. The reply shows the industry is heading where water is scarce; it doesn't show each project will strain local supply.",
]
n['src']=['toms','pipe','toms_hw_drought','pacinst_dc26','constructconnect_water']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 5 in substance.
