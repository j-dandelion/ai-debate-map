# Applied Dec 2, 2026 (2025-source sweep: energy e1a, e1a1, e1a1a updated to IEA's April 2026 update). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['iea_kq26']={'title':'IEA: Key questions on energy and AI, executive summary (Apr 2026)','url':'https://iea.org/reports/key-questions-on-energy-and-ai/executive-summary'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/energy.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['e1a']
n['body'][1]="The reply says a typical text prompt isn't the whole picture. It says reasoning models, image and video generation and agents running for hours use far more, and that per-prompt figures leave out training and the huge total number of prompts. The International Energy Agency's April 2026 update backs the first point: video generation, reasoning and agent tasks can take hundreds or thousands of times more energy per query than simple text."
n['src']=['google','iea_kq26']; n['checked']='2026-12'
n=D['e1a1']
n['x']="Even in 2030, data centers come to about 3% of the world's electricity, the IEA projects, and energy per AI task keeps falling fast. The IEA estimates well-proven AI uses could save more energy than that if adoption barriers are overcome."
n['body']=[
 "This reply answers the claim that a typical text prompt isn't the whole picture. The parent says reasoning models, image and video generation and agents running for hours use far more, and that per-prompt figures leave out training and the huge total number of prompts.",
 "The reply says the total is still small worldwide. In its April 2026 update, the International Energy Agency projects data-center electricity use roughly doubling from 485 terawatt-hours in 2025 to 950 in 2030, about 3% of global demand, and says energy per AI task has fallen at least tenfold a year recently. It puts data-center emissions at about 2% of the power sector's by 2035, and estimates that well-documented AI uses could save over 13 exajoules of energy by 2035, about 3% of final energy use, if barriers to adoption are overcome.",
 "The reply below says 'could save' is carrying a lot, because the growth is already happening and much of it is being met with gas.",
]
n['src']=['iea_kq26','iea_dem']; n['checked']='2026-12'
n=D['e1a1a']
n['x']="Those savings depend on adoption that hasn't happened yet. Data-center power use grew 17% in 2025 and AI-focused centers 50%, and US developers are turning to onsite gas because grid hookups are slow."
n['body']=[
 "This reply answers the claim that AI's total energy use stays small worldwide and could be outweighed by the savings AI makes possible.",
 "The reply says the savings are conditional while the growth is real. The IEA's April 2026 update counts its savings estimate only if barriers to adoption are overcome. Meanwhile, it reports data-center electricity use rose 17% in 2025, with AI-focused centers up 50%, and expects AI-focused use to triple by 2030. In the US, slow grid connections are pushing developers toward gas generated on site, with 15 to 27 gigawatts possible by 2030, and gas turbine orders rose 70% in 2025.",
 "The reply doesn't dispute that the global share stays small. It argues that a fast-growing addition, much of it met with gas, is a real cost now, whatever later savings arrive.",
]
n['src']=['iea_kq26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
# Also in place before review: e1a1a retitled "'Could save' is carrying a lot" (the 2026 update speaks of
# savings, not of offsetting emissions); e1a's pointer paragraph updated to e1a1's new summary.
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 9 (no cross-unit savings
# comparison, "well-documented", "global electricity sector", iea_dem dropped from e1a1, gas claims
# limited to onsite gas with the grid-preference caveat, closer paraphrases reworded).
