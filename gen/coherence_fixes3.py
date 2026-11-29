import json,glob,sys
files={};N={};T={};P={}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); files[f]=(t,raw.endswith('\n'))
    for n in t['nodes']: N[n['id']]=n;T[n['id']]=f
for t,_ in files.values():
    for n in t['nodes']:
        for c in n['n']: P[c]=n['id']
touched=set()
def title(i,v): N[i]['t']=v; touched.add(T[i])
def xset(i,v): N[i]['x']=v; touched.add(T[i])
def xrep(i,old,new):
    assert old in N[i]['x'],(i,old); N[i]['x']=N[i]['x'].replace(old,new,1); touched.add(T[i])
def xpre(i,s): N[i]['x']=s+' '+N[i]['x']; touched.add(T[i])
def xapp(i,s): N[i]['x']=N[i]['x'].rstrip()+' '+s; touched.add(T[i])
def move(c,new):
    old=P[c]; N[old]['n'].remove(c); N[new]['n'].append(c); P[c]=new; touched.add(T[old]); touched.add(T[new])
    assert N[c]['w']!=N[new]['w'],(c,new)


xrep('bn2',"Also measured, not potential.","The results are measured, not hypothetical.")
xrep('bn4',"Also measured, not potential.","These results are measured, not just potential.")
title('fa4',"In one Japanese care home, robots added work and cut hands-on contact")
xrep('fa4',"Taking drudgery out of care isn't always a relief.","Automating tasks doesn't always free time.")
xapp('gs3',"The case is in New Zealand, but it shows the consent problem that the leapfrogging claim leaves out.")
xrep('sp2',"Ranking may favor human writing, but AI summaries cut the clicks that reach it.","Hiding the junk isn't the whole story: even where rankings favor human writing, AI summaries cut the clicks that reach it.")
xrep('hl1',"so one insurer's alleged misuse is a case for oversight, not a ban.","so alleged misuse in one case is a case for oversight, not a ban.")
xrep('hl2',"Outside doctor-supervised screening, health AI can do harm.","Outside doctor-supervised screening there is often no such oversight, and health AI can do harm.")
xrep('s2',"and grades and degrees lose their meaning","and grades become a weaker signal of what students know")
title('m2b',"Refusing changes little in practice")
xrep('m2b',"so the hard line is purely symbolic","so the hard line is largely symbolic")
xpre('d2a',"The harm in this example came from one company's design choices, not from AI as such.")
for f,(t,nl) in files.items():
    if f in touched:
        open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if nl else ''))
print(len(touched),'files written')
