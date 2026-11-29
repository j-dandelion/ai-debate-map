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


xrep('aq2',"In the vendor-run survey only 7.2%","In a vendor-sponsored survey of 750 executives and technical leaders (April 2026), only 7.2%")
xrep('aq1a1a',"In the vendor survey (self-reported, methodology not described),","In a separate vendor-sponsored survey of 750 executives and technical leaders (April 2026; self-reported, methodology not described),")
xrep('b1a',"in a follow-up study,","in one study,")
xrep('rc5a'," Trump said the US would rather not integrate while it leads.","")
title('sm1',"AI can lift individual creativity")
title('sm3',"Even if writers gain, AI output competes with human work")
xrep('sm3'," Human work now competes with machine volume for attention.","")
xpre('sm3',"Even if each writer is helped, the amount of AI-made work competes with human work for attention.")
title('x5a2',"Many competing AIs keep each other in check")
xrep('x5a2',"Handing tasks to many different systems, run by different companies with different goals, doesn't add up to one AI that could take over.","Even if control is handed over step by step, it is handed to many different systems run by rival companies and governments, which doesn't add up to one AI that could take over.")
xrep('m2a1',"Most skeptics aren't absolutists.","Most critics aren't asking for a ban; they want rules like the ones cars got.")
xrep('m2a1',"The hard line you notice comes","The hard line comes")
title('mr2a',"Early opacity can be temporary: an earlier proof was improved within weeks")
xrep('n5a',"which is the boycott one.","that every use funds the companies behind the harms.")
N['n5a']['tk']=N['n5a']['tk'].replace("the boycott version","the strongest version")
xrep('fa2a',"The encyclical's concern is who benefits.","The concern of Pope Leo XIV's 2026 encyclical is who benefits.")
xrep('c4a',"The authors use Qwen3","The researchers who built them use Qwen3")
xrep('c4a',"a gap the Common Pile was built to address","a gap the researchers built their openly licensed text collection to close")
xrep('in1b',"A defender can say this is what 'inevitable' points to:","This is what 'inevitable' points to:")
for f,(t,nl) in files.items():
    if f in touched:
        open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if nl else ''))
print(len(touched),'files written')
