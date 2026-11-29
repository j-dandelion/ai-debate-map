import json,glob
nodes={};file={}
for f in glob.glob('data/threads/*.json'):
    t=json.load(open(f))
    for n in t['nodes']: nodes[n['id']]=(t,n,f)
R=[("op1","in2a","Whether a released model can be recalled, from the inevitability debate"),
("wl0","in3a1","Whether 'inevitable' is a forecast with evidence or an assumption"),
("p0","sv0","Where collected data gets used: surveillance"),
("x0","su0","The view that replacement by AI wouldn't be a catastrophe"),
("rs1","ps1a","A case of makers' responsibility when chatbots harm users"),
("rs1","d2a","A case of makers' responsibility for misuse: image tools"),
("c2a","sp2","The creators' side: AI answers cut traffic to the sites they learned from"),
("pd2","wl1a1","The benchmark side of the gap between tests and company results"),
("s0","kd2a","The same worry applied to children learning the basics"),
("gs1a","rc6","Who is in the race: more than two countries"),
("sv2a","rc3","The democracy-versus-dictatorship split, applied to policing"),
]
touched={}
for a,b,note in R:
    t,n,f=nodes[a]; assert b in nodes
    if any(x['to']==b for x in n.get('xr',[])): continue
    n.setdefault('xr',[]).append({"to":b,"note":note}); touched[f]=t
for f,t in touched.items(): json.dump(t,open(f,'w'),indent=1,ensure_ascii=False)
print(len(touched),"files")
