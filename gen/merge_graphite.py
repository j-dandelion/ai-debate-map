# Applied 2026-12-04 (hour run): merged duplicate source axios_graphite_2025 into graphite (same URL; the one
# check.js warning). Moves citing the duplicate now cite graphite, with the fuller title kept. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['graphite']['title']=S['axios_graphite_2025']['title']
del S['axios_graphite_2025']
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/slop.json'; t=json.load(open(f))
for m in t['nodes']:
  src=m.get('src') or []
  if 'axios_graphite_2025' in src:
    new=[]
    for k in src:
      k='graphite' if k=='axios_graphite_2025' else k
      if k not in new: new.append(k)
    m['src']=new; print('repointed',m['id'])
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
