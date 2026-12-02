# Applied Dec 2, 2026 (2025-source sweep: benefits bn3 adds the Oct 2026 IZA paper's account of trials in Ghana, Nigeria and Sierra Leone). Do not re-run.
import json
f='data/threads/benefits.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['bn3']
n['body'][1]=n['body'][1]+" An October 2026 IZA discussion paper co-written by a World Bank economist cites randomized trials in Ghana, Nigeria and Sierra Leone where AI-supported programs raised learning measured without AI, then notes limits to those results."
n['src']=['nigeria_tutor','voxdev_nigeria','bemyai','iza_poorschools26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in n['body']))
# Reviewer fix applied afterwards in place (Haiku review, Dec 2, 2026): hedge "can lift" kept from the source,
# reworded, limits stated generally; the same sentence in tutor tu0 updated to match.
