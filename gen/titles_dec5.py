# Applied 2026-12-05 (hour run): title fixes reviewers suggested on Dec 4 (titles that promised more than their move
# shows), plus m2a1's summary and j2a1's rating. Titles are replaced everywhere they appear, including cross-link notes.
# Openings (sb0, ac0) were left matching their debate names. Do not re-run.
import json,glob
T=[("Few lasting jobs","Few jobs, and no rise in local wages"),
 ("The electricity side is improving; the rise is in building","Google reports its power emissions fell; the rise is in its supply chain"),
 ("Those are modeled estimates, and rules can address them","Those are modeled estimates, and the authors propose fixes"),
 ("Reuse and recycling could cut a large share of it","Reuse and recycling could cut e-waste by 16% to 86%"),
 ("Farm jobs vanished, and people found better ones","Farm jobs vanished, and living standards rose"),
 ("For most people it's a supplement, not a replacement","Most teens put real friendships first"),
 ("Regulating is what most critics want","Many critics want rules, not a ban"),
 ("Early estimates miss what's new","Early estimates assumed AI could do only about 5% of tasks"),
 ("Dismissing it has risks too","Dismissing it may carry risks too")]
hits={a:0 for a,_ in T}
for f in glob.glob('data/threads/*.json'):
    t=json.load(open(f)); ch=False
    for n in t['nodes']:
        for a,b in T:
            if n.get('t')==a: n['t']=b; hits[a]+=1; ch=True
            for x in n.get('xr',[]) or []:
                if a in x.get('note',''): x['note']=x['note'].replace(a,b); hits[a]+=1; ch=True
        if n['id']=='m2a1':
            old="Most critics aren't asking for a ban; they want rules like the ones cars got."
            assert n['x'].count(old)==1; n['x']=n['x'].replace(old,"Many critics aren't asking for a ban; they want rules like the ones cars got.")
            old2=" The hard line comes mostly from a loud online minority."
            assert n['x'].count(old2)==1; n['x']=n['x'].replace(old2,""); ch=True
        for i,p in enumerate(n.get('body') or []):
            o="The reply below says farm jobs vanished, and people found better ones. It says farms"
            if o in p: n['body'][i]=p.replace(o,"The reply below says farm jobs vanished and living standards rose. It says farms"); ch=True
        if n['id']=='j2a1':
            assert n['s']==3; n['s']=2; n.pop('why',None); ch=True
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(hits)
assert all(hits.values())

# Reviewer fixes (Haiku, 2026-12-05): e5a1, e4a1 (self-reported, supply chain), e6a1, h2 and ab1a titles closer to their summaries; never body sentence split. Declined: retitling m2a1 to a survey finding (the move's claim is an argument, and its body labels it as interpretation); 'some' in j2a1's title.
