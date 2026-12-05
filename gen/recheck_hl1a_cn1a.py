# Applied 2026-12-05 (hour run): health hl1a and conscious cn1a rechecked after reviewers questioned their strong
# ratings. MASAI release (EurekAlert, Jan 29, 2026) read on Dec 5: randomised; radiologists still read every screen;
# "Our study does not support replacing healthcare professionals with AI." hl1a moves to solid (two reviewers: the AI did route cases, so 'supporting, not deciding' claims a little more than the trial shows); cn1a stays strong with a why.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/health.json'); t2,m2=load('data/threads/conscious.json')
h=m1['hl1a']
old="The insurance case is about an algorithm overriding doctors to save money."
assert h['x'].count(old)==1
h['x']=h['x'].replace(old,"The insurance case alleges an algorithm that overrode doctors to save money.")
assert h['s']==3
h['s']=2; h.pop('why',None)
b=h['body'][1]; o="the AI supported their reading rather than replacing it."
assert b.count(o)==1
h['body'][1]=b.replace(o,"the AI sorted low-risk cases into single reading and high-risk cases into double reading, and radiologists did the reading.")
h['checked']='2026-12'
c=m2['cn1a']
c['why']="Its limits come from the very analysis the other side cites, which calls its own evidence not decisive."
open('data/threads/health.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/conscious.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')

# Reviewer fixes (Haiku, 2026-12-05): hl1a strong to solid, triage described. Declined: rewording cn1a's 'no agreed theory of consciousness' (already in its summary and widely stated; a source could be added later).
