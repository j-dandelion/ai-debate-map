# Applied Dec 2, 2026 (2025-source sweep: energy e6 and e6a get the two 2026 e-waste estimates that pull in opposite directions). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['vu_ewaste26']={'title':'VU Amsterdam: New estimate of AI e-waste (de Vries-Gao, Feb 2026)','url':'https://vu.nl/en/news/2026/new-estimate-of-ai-e-waste'}
S['rr_ewaste_cut26']={'title':'Resource Recycling: Study cuts projected AI server e-waste by 90% (June 2026)','url':'https://resource-recycling.com/e-scrap/2026/06/16/study-cuts-projected-ai-server-e-waste-by-90/'}
S['nw_ban26']={'title':'Network World: The amount of e-waste caused by AI is underestimated (Basel Action Network report, Sept 2026)','url':'https://www.networkworld.com/article/4223611/the-amount-of-e-waste-caused-by-ai-is-underestimated-we-cant-only-include-the-servers-2.html'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/energy.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['e6']
n['body'].insert(2,"A 2026 estimate points lower still. The data scientist Alex de Vries-Gao of VU Amsterdam, working from actual chip-production capacity and server lifespans, put AI servers' e-waste at 131,000 to 224,800 tonnes a year by 2030, below earlier modeled scenarios. It is a modeled range for servers only, not a measurement.")
n['src']=['ewaste_nat','ewaste_ieee','vu_ewaste26','rr_ewaste_cut26']; n['checked']='2026-12'
n=D['e6a']
n['body'].insert(2,"A September 2026 report from the Basel Action Network, an e-waste watchdog, argues the opposite direction: past estimates counted servers and chips, which it says are about 13% of a data center's electronic equipment. Counting everything else, it estimates 8.6 to 13.1 million tonnes of AI-driven equipment retired a year by 2030, roughly 40 to 60 times the lower 2026 estimate. Outside commentators said its long-range figures depend heavily on assumptions about growth and replacement cycles.")
n['src']=['ewaste_nat','ewaste_ieee','nw_ban26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
for i in ['e6','e6a']: print(i,sum(len(p.split()) for p in D[i]['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 9 substantive fixes ("narrower
# figure for AI servers alone", assumed lifespans, trade-press 90% cut cited, BAN mentioned in e6 too for
# balance, BAN labeled advocacy with "electromechanical infrastructure", comparison named, expert line
# reworded, "that earlier study" pointers).
