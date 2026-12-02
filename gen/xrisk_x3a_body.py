# Applied 2026-12-02 (2025-source sweep): body for xrisk x3a, adding September 2026's "A Call for Control of
# Frontier AI Models". Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['control_call_2026']={'title':'Government of the Netherlands: A Call for Control of Frontier AI Models (joint statement of 22 leaders, Sept 2026)','url':'https://www.government.nl/documents/2026/09/22/a-call-for-control-of-frontier-ai-models'}
S['control_call_aj']={'title':'Al Jazeera: 20 countries propose global oversight body to manage AI dangers (Sept 2026)','url':'https://www.aljazeera.com/news/2026/9/20/20-countries-propose-global-oversight-body-to-manage-ai-dangers'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/xrisk.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['x3a']
n['body']=[
"This reply answers the claim that if one developer or country holds back, the others simply carry on, so restraint by one side removes no risk. It says that reasoning is how arms races go wrong: when every side builds faster because the others might, all of them end up taking risks none would choose alone. The way out it points to is limits that the main players accept together.",
"It cites the October 2025 Statement on Superintelligence, which asked for a ban on building superintelligence until there is broad scientific agreement that it can be done safely and strong public support. Scientists and public figures signed it; the heads of the biggest labs did not.",
"Governments took a step in this direction in September 2026. At the UN General Assembly, 22 leaders, from 20 countries and the European Union, led by Finland and Norway, signed 'A Call for Control of Frontier AI Models'. It asks companies for testing before release with independent evaluators, asks governments for common standards and shared reporting of serious incidents, and asks UN members to explore an international body that could set standards and check compliance.",
"The call is not binding, and the United States and China, the two leading AI powers, did not sign. It shows interest in shared limits among governments, not that the main rivals have agreed to any. Whether such limits can be enforced is the next reply's question.",
]
n['src']=['super_unsw','super_nbc','control_call_2026','control_call_aj']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 4 in substance ("including the
# leaders of Norway and Finland"; "asks for steps rather than committing anyone"; Washington and Beijing's
# rejection and the countries missing at launch added; incident-sharing reworded); first two paragraphs
# tightened to stay at 250.
