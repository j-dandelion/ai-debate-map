# Applied 2026-12-05 (hour run): parent bodies of ethical et2 and faith fa4 named their replies by titles changed
# this run (et2a, fa4a). Do not re-run.
import json
for f,pid,old,new in [('ethical','et2',"The reply below says many products are already moving that way.","The reply below says parts of the checklist are becoming standard."),
                      ('faith','fa4',"The reply below says that, used well, machines give carers more time for people.","The reply below says that, used well, machines can give carers more time for people.")]:
    t=json.load(open(f'data/threads/{f}.json')); m={x['id']:x for x in t['nodes']}
    b=m[pid]['body']; i=[k for k,p in enumerate(b) if old in p]; assert len(i)==1,(f,pid)
    b[i[0]]=b[i[0]].replace(old,new)
    open(f'data/threads/{f}.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
