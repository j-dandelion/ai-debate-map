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


xset('bb1a',"Even if customer revenue trails the build-out, the firms spending the most are among the most profitable in history and pay largely from their own cash flow. Nvidia, which sells much of the hardware, alone reported more than $120 billion in net income for fiscal 2026.")
xrep('bb3b1a',"so the AI debt wave is almost entirely investment-grade,","so the bond part of this borrowing is mostly investment-grade,")
title('d3a',"Fact-checking AI can't be assumed safe")
xset('e3',"AI is one of many energy uses: streaming, gaming, crypto, air conditioning and holiday lights all use energy too, so singling out AI needs a reason.")
xrep('hy2',"Publishing their own risks fits taking them seriously.","Hypocrisy would mean hiding the risks, and the labs publish evidence of them.")
xrep('j1a',"automation has wiped out more jobs than new work has created","automation has displaced work faster than new work has been added")
title('k1a1',"A federal standard isn't capture by itself")
xset('l2',"Low pay for hard labor runs through many global supply chains, so the fix is pay floors and contract rules, not something peculiar to AI.")
xrep('mc2'," Other labs may read this as the price of setting limits on use.","")
xpre('mc2',"The administration cut Anthropic off after it set limits on military use, which other labs may read as the price of setting limits.")
title('mr3',"OpenAI's Navier-Stokes claim is clouded by a credit dispute")
xrep('mr3',"Whether the result is genuinely independent AI discovery is contested.","Whether OpenAI's claimed Navier-Stokes proof is independent AI discovery is contested.")
xrep('op1a',"Researchers can only study and defend against stripped-down models if they can examine the weights.","Stripped-down models are the ones defenders most need to study, and they can only do that if the weights are public.")
title('d1',"The election fear hasn't materialized")
title('x3a1',"A ban can't be enforced against rivals")
xrep("sf1a","the same conclusion","a similar conclusion")
for f,(t,nl) in files.items():
    if f in touched:
        open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if nl else ''))
print(len(touched),'files written')
