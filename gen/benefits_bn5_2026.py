# Applied Dec 2, 2026 (2025-source sweep: benefits bn5 gets the Federal Reserve's Nov 2026 review of the evidence). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['fed_ai_econ26']={'title':'Federal Reserve Board: Artificial Intelligence and the U.S. Economy, Current Evidence (FEDS 2026-074, Nov 2026)','url':'https://www.federalreserve.gov/econres/feds/artificial-intelligence-and-the-us-economy-current-evidence.htm'}
S['kcfed_prod26']={'title':'Kansas City Fed: A new U.S. productivity chapter? What industry data say about AI (Feb 2026)','url':'https://www.kansascityfed.org/documents/14564/EconomicBulletin26CakirMelekMiller0211.pdf'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/benefits.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['bn5']
n['body'].insert(2,"Measurements in 2026 still show a small aggregate effect. A Federal Reserve Board staff review, mostly completed in June 2026, found AI's effect on aggregate productivity growth small so far and judged that the recent pickup in productivity likely reflects factors that came before generative AI spread. A Kansas City Fed bulletin in February found industries that adopted AI more saw faster productivity growth, though adoption explained little of the economy-wide shift, which suggests it is still spreading.")
n['src']=['acemoglu','fed_ai_econ26','kcfed_prod26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 6 (staff writing in their own
# names with "appears small", reworded near-copies, "associated with", the review's point that broad
# technologies take years, "one economist's estimate", "overall" for "aggregate").
