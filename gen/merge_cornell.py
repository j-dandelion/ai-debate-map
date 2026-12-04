# Applied 2026-12-04 (hour run): merged chi26_diary_blv (added for ac0 the same day) into the existing
# cornell_diary26, which has the same URL and was already cited elsewhere in the accessibility debate. Do not re-run.
import json
S=json.load(open('data/sources.json')); del S['chi26_diary_blv']
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/accessibility.json'; t=json.load(open(f))
for m in t['nodes']:
    if 'chi26_diary_blv' in (m.get('src') or []):
        m['src']=[k for k in m['src'] if k!='chi26_diary_blv']
        if 'cornell_diary26' not in m['src']: m['src'].append('cornell_diary26')
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
