# Applied Dec 1, 2026 (jobs j1a1: Yale Budget Lab finding brought up to date). Do not re-run.
import json
OLD="Yale's Budget Lab found the mix of US jobs stable for 33 months after ChatGPT came out"
NEW="Yale's Budget Lab, in its October 2026 update, still finds no clear sign that AI is changing the mix of US jobs"
OLD2="Yale's Budget Lab found the overall mix of US jobs stable for 33 months after ChatGPT launched"
NEW2="Yale's Budget Lab still found no clear sign in October 2026 that AI is changing the overall mix of US jobs"
for f in ['data/threads/jobs.json','data/threads/noethics.json']:
    t=json.load(open(f)); n=0
    for m in t['nodes']:
        if OLD in m['x']: m['x']=m['x'].replace(OLD,NEW); n+=1
        if m.get('body'):
            nb=[p.replace(OLD,NEW).replace(OLD2,NEW2) for p in m['body']]
            if nb!=m['body']:
                m['body']=nb
                if 'yale_track' not in m.get('src',[]): m['src']=m.get('src',[])+['yale_track']
        if m['id']=='j1a1':
            m['src']=['yale_track']+[s for s in m['src'] if s!='yale_track']; m['checked']='2026-12'
    open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
S=json.load(open('data/sources.json'))
S['yale_track']={'title':'The Budget Lab at Yale: Tracking the impact of AI on the labor market (Oct 2026)','url':'https://budgetlab.yale.edu/node/1419/pdf'}
open('data/sources.json','w').write(json.dumps(S,indent=1,ensure_ascii=False)+'\n')
