# One-time edit (2026-11-28): add reverse cross-debate links where the target move argues the same claim. Already applied; do not re-run.
import json,glob
files={};N={};H={}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); files[f]=(raw,t)
    for n in t['nodes']: N[n['id']]=n; H[n['id']]=t['id']
ADD="""c0>ar2|The same claim as it affects artists.
c0>n2a|The 'built on theft' claim as a reason never to use AI.
ac0>n1a1|The argument that such uses undercut a 'never' position.
x0>n2b|The 'never' position that rests on catastrophic risk.
au0>x1|The same dismissal, argued in the risk debate.
l0>gs0|The Global South debate on data work and AI.
ri0>wl0|Whether progress is hitting a wall.
ri0>ag0|Whether human-level AI is close.
hy2a>sf1|A case of a company grading its own work.
rs0>tl0|Whether the people who use a tool are the ones responsible.
ps0>h1a|Products designed to keep users hooked.
ps0>cn2|Whether treating AI as conscious deepens this.
bn5a>pd2a|Why new technology can take years to pay off.
j2>pd0|Evidence on AI productivity gains.
m4a1>pd1|Evidence that the gains vary a lot.
c3>et1|Whether licensing deals amount to consent and payment.
s0>fa5|The argument that skills fade when machines do the work.
s0>tr1a|Evidence on whether people check AI answers.
ab2b>wr3|The case that cheap AI spreads the gains as lower prices.
ab2>fa2a|The argument that the gains have to be shared on purpose.
hp0>hy0|Whether labs' safety claims are hypocritical.
ag2>hp0|The claim that doom talk is marketing.
cp0>hp1a|Whether sincere safety concern can serve big companies.
rc0>x3|Why racing is dangerous, in the risk debate.
rc0>hy1|Whether 'better us than them' justifies racing between companies.
m0>n5|The identity-and-fear claim.
j1>n6a1|The farm-jobs history behind this claim.
wr1>n6a|The tractor analogy and who owns the gains.
ab1>bn5|The 'could be' critique of claims about benefits.
pv0>bn3|The expert-help argument this builds on.
k0>sb2|Platforms taking the gains.
x3a>hy1a|A critique of 'if we don't, someone worse will'.
x3a1>ml2a|A treaty as the answer to arms races.""".splitlines()
miss=[];n_add=0
for line in ADD:
    ks,note=line.split('|'); a,b=ks.split('>')
    if a not in N or b not in N: miss.append(ks); continue
    if H[a]==H[b]: miss.append('same '+ks); continue
    xs=N[a].setdefault('xr',[])
    if any(x['to']==b for x in xs): miss.append('dup '+ks); continue
    xs.append({'to':b,'note':note}); n_add+=1
print('added',n_add,'misses',miss)
for f,(raw,t) in files.items():
    json.dump(t,open(f,'w'),indent=1,ensure_ascii=False); open(f,'a').write("\n" if raw.endswith("\n") else "")
