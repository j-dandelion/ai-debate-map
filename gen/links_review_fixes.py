# One-time edit (2026-11-28): apply independent review of the cross-debate links. Already applied; do not re-run.
import json,glob
files={};N={}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); files[f]=(raw,t)
    for n in t['nodes']: N[n['id']]=n
def K(s): return s.split('>')
REMOVE="fa4>hl0 hl0>tr0 sl2>ri3 x1a1a>ri3 rc1>ri3 p0>sv0 rc2>sv0 ab2>wr1".split()
REPOINT={ # old -> (new target, note)
"bn3a>tr0":("tu1","How many students use AI to skip the work."),
"cn2>h1a":("ps0","People who come to believe a chatbot has feelings."),
"wr5>gs0":("gs1a","The same adoption figures, in the Global South debate."),
"op2>k1a":("k1","Whether competition and open models spread power or only move it."),
"wr2>j3":("j2a1","The same evidence that AI helps less experienced workers most."),
}
RENOTE={
"s2>tu1":"How many students use AI to skip the work.",
"rc3>sv2a":"Whether policies actually constrain how police and agencies use AI.",
"gs3>sm2":"How AI treats smaller languages and cultures.",
"sp2>c2a":"Whether AI substitutes for the creators it learned from.",
"sp1>sm3a":"A similar finding for music.",
"fa0>j0":"The jobs argument this builds on.",
"fa3a>j1a2":"A policy answer to job loss.",
"sv1a>b0":"The separate argument about whether these tools err unevenly.",
"a2>ar0":"Whether work made by directing an AI counts as art.",
"ag0>ri0":"Whether AI is already speeding up AI research.",
"b0>sv0":"How AI is used in policing, and its documented errors.",
"e2>bn1":"Examples of AI speeding up science, from protein folding to weather.",
"su0>x0":"The debate over whether advanced AI could take control.",
"ag2a>x1a":"The risk debate's account of fast capability gains.",
"x1a>au0":"The 'just autocomplete' counter-claim.",
"n0>ne0":"The opposite hard line: no ethical concerns.",
"ne0>n0":"The opposite hard line: never use AI.",
"bn2>hl1":"The same Swedish screening trial, with more detail.",
"bn3>ac0":"The accessibility debate's case that AI opens access to expert help.",
"ps3>hl2a":"The argument that many people have no access to therapy.",
"hl2>ps0":"The debate over chatbots and delusions.",
"h1a>ps0":"The debate over chatbots and delusions.",
"wr3>ab2b":"Whether abundance would break up concentrated power.",
"wr3>j2a1":"Whether cheap expertise reaches ordinary people.",
"gs1a>wr5":"The same adoption gap, argued in the wealth debate.",
"bn6a>sl1a":"The debate about slowing AI down.",
}
miss=[]
def find(a,b):
    n=N.get(a)
    if not n: return None
    for x in n.get('xr',[]):
        if x['to']==b: return n,x
    return None
for r in REMOVE:
    a,b=K(r); h=find(a,b)
    if not h: miss.append('remove '+r); continue
    n,x=h; n['xr'].remove(x)
    if not n['xr']: del n['xr']
for r,(to,note) in REPOINT.items():
    a,b=K(r); h=find(a,b)
    if not h: miss.append('repoint '+r); continue
    assert to in N,to
    n,x=h
    if any(y['to']==to for y in n['xr'] if y is not x): n['xr'].remove(x); continue
    x['to']=to; x['note']=note
for r,note in RENOTE.items():
    a,b=K(r); h=find(a,b)
    if not h: miss.append('renote '+r); continue
    h[1]['note']=note
print('misses',miss)
for f,(raw,t) in files.items():
    json.dump(t,open(f,'w'),indent=1,ensure_ascii=False); open(f,'a').write("\n" if raw.endswith("\n") else "")
