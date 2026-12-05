# Applied 2026-12-05 (hour run): the ab2b1 body named its reply by the old title and repeated 'permanently', both
# changed in ab2b1a's review (gen/body_ab2b1a_ar1a1a.py). Do not re-run.
import json
t=json.load(open('data/threads/abundance.json')); m={x['id']:x for x in t['nodes']}
b=m['ab2b1']['body']; i=[k for k,p in enumerate(b) if 'no one owns the frontier for long' in p]; assert len(i)==1
b[i[0]]=b[i[0]].replace("open models keep up, so no one owns the frontier for long.","open models keep up, so capability can't stay locked up for long.").replace("build on it, permanently.","build on it.")
assert 'permanently' not in b[i[0]] and 'owns the frontier' not in b[i[0]]
open('data/threads/abundance.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
