# Applied Dec 1, 2026 (blind re-rating follow-up). Do not re-run. The reasons are recorded in docs/rating-audit.md; the strings below are notes only.
import json
for f,i,why in [
 ('data/threads/xrisk.json','x2a',"Sound logic about acting under risk, but the claim that even critics don't put the risk at zero has no source here, and the reply about made-up numbers answers part of it."),
 ('data/threads/productivity.json','pd0',"A large, well-designed field study with a measured effect, but it covers one occupation (customer support), and the title claims workers in general."),
]:
    t=json.load(open(f))
    for n in t['nodes']:
        if n['id']==i:
            assert n['s']==3; n['s']=2; n.pop('why',None)
    open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
