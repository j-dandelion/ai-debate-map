# Applied Dec 1, 2026 (merge sources listed twice under different keys). Do not re-run.
import json,glob
MERGE={'metr_rct25':'metr','ms_diffusion_jan2026':'ms_h2_2025','wb_nigeria':'nigeria_tutor'}
for f in sorted(glob.glob('data/threads/*.json')):
    t=json.load(open(f)); ch=False
    for n in t['nodes']:
        if 'src' in n:
            new=[]
            for s in n['src']:
                s2=MERGE.get(s,s)
                if s2 not in new: new.append(s2)
            if new!=n['src']: n['src']=new; ch=True
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print('updated',f)
S=json.load(open('data/sources.json'))
for k in MERGE: print('drop',k,S[k]['title'],'| keep',MERGE[k],S[MERGE[k]]['title']); del S[k]
open('data/sources.json','w').write(json.dumps(S,indent=1,ensure_ascii=False)+'\n')
