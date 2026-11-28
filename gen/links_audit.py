# One-time edit (2026-11-28): audit of cross-debate links (xr). Already applied; do not re-run.
import json,glob
files={};T={};H={};N={}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); files[t['id']]=(f,raw,t)
    for n in t['nodes']: H[n['id']]=t['id']; N[n['id']]=n
def K(s):
    a,b=s.split('>'); return a,b
REMOVE=["ac2>hl1a","hp1>ri1a","hp1a>k1a","ne3>pv0"]
NOTES={ # notes for existing links that had none
"ab2>j2a":"Who owns the gains from AI, argued from the worker's side.",
"ab2b>k1":"Whether competition and open models stop power from concentrating.",
"aiart>ar2":"",
"ar2>c0":"The training-data question behind this reply.",
"a2>ar0":"Whether AI-assisted work counts as art.",
"cp1>k1a":"Whether competition among a few giants still means concentrated power.",
"cp2>d2a1a":"One example of a harm that needs a law.",
"cr1>j1a1a":"The employment data for young workers.",
"cn2>h1a":"What treating AI as a person does to the people who do.",
"et1>n3a1a":"What critics of AI say they actually want.",
"et1a>cp0":"Whether rules end up favoring the biggest companies.",
"fa5>s0":"Whether skills weaken when machines do the work.",
"fa2a>ab2":"Who shares in the gains.",
"hp2>x4a":"Whether present and future risks compete for attention.",
"hy1a>x3a":"Where 'if we don't, someone worse will' reasoning leads.",
"kd1>h1a":"Companion products designed to keep users hooked.",
"n1a1>ac0":"Uses, like accessibility, that are hard to condemn.",
"ne1a1>o0":"Whether ordinary use makes you complicit.",
"ok1>s1a":"Whether writing and reasoning are skills worth protecting.",
"ok2a>ds0":"Whether to say when you used AI.",
"ok3>ar0":"Whether AI-assisted art is real art.",
"op1>d2a1":"How easily open models' safeguards come off, and what follows.",
"op2>k1a":"Whether open models spread power or only move it.",
"pd1>m4a1":"Whether users overrate the gains they feel.",
"sf2>rs0":"Who is responsible when AI fails in odd ways.",
"sp1>sm3a":"Whether low-quality output crowds out human work or goes unseen.",
"sl2>x2a1a":"Whether deep uncertainty is itself a reason for caution.",
"sb2a>op0":"Whether open models loosen the platforms' grip.",
"gs0>l0":"Who does the data work behind AI, and how they are treated.",
"gs3>sm2":"Whose languages and cultures get left out.",
"su3>cn0":"What would make an AI a being that matters.",
"tl1>d2a1":"How design and open access shape misuse.",
"tn1>c2a":"The scale-and-replacement argument, in the copyright debate.",
"x1a>au0":"Whether 'just autocomplete' still fits.",
"ps3>hl2a":"People who have no other help.",
"bn2>hl1":"The cancer-screening trial, argued in the health debate.",
"j2a1>pv0":"Who gets cheap expertise, and who is left out.",
"hp2>x4a":"Whether present and future risks compete for attention.",
}
NEW="""p0>sv0|Data collected about you can feed surveillance.
sv0>p0|The data collection that makes surveillance possible.
p2a>hl2|People share health and mental-health details with chatbots.
b0>sv0|Biased error rates matter most when police rely on AI.
sv1a>b0|Whether the tools work equally well for everyone.
b1a1>cp2|Rules for harms like discrimination.
b1a>hy2a|Audits versus self-reporting.
ml2>rc0|The 'we can't afford to wait' argument, applied to states.
ml2a>x3a1|Whether countries can coordinate on limits.
rc2>sv0|How states use AI on their own people.
bb3c>e1b1|Who pays for data centers' grid costs.
e1b>bb3c|Protections for ordinary electricity customers.
bb1>pd2|Whether companies are earning returns on their AI spending.
pd2>bb1|What weak returns would mean for the spending.
bb0>wl0|Whether progress keeps justifying the spending.
bb2a>k0|Whether a few buyers and sellers hold up the demand.
tu0>kd0|Whether children should use AI tutors.
tu1>s2|Whether students use AI to skip the work.
tu2>s1a|Whether struggle is needed for learning.
kd0>tu0|The learning case for AI.
kd2a>s0|What happens to basic skills when AI does the work.
s2>tu1|Whether tutoring designed for learning changes this.
a1a1a>j1a1a|The same 'ladder for beginners' problem in other jobs.
j1a1a>a1a1a|The same problem for young artists.
a3a>j0|Whether the argument reaches every job.
c2a>tn1|The same argument in the training debate.
c2>tn0|Whether training is like human learning.
n2a>c0|The theft claim itself.
et1>c3|Licensing deals that pay creators.
n0>o0|Whether every use makes you complicit.
o0>n0|The 'never' position behind this claim.
n0>ne0|The opposite hard line.
ne0>n0|The opposite hard line.
n5>m0|Whether the hard line is mostly emotion.
n2b>x0|The catastrophic-risk argument itself.
m2b>o2|Whether one person's use changes anything.
h2>sp0|The 'hollow content' argument itself.
sp2>c2a|AI answers replacing the creators they learn from.
d0>sp0|Low-quality and fake content flooding feeds.
sp0>d0|The harmful end of AI-made content.
hl0>tr0|Whether AI health answers can be trusted.
tr1a>s0|People not checking, and what that does to their thinking.
j0>cr0|The personal version of the jobs question.
j3a>cr2|Which jobs bundle tasks AI can take.
pd0>j2|Whether productivity gains make everyone richer.
wl1a1>pd2|Whether benchmark gains show up in company results.
pd2a>bn5a|Why big technologies start slow.
sb2>k0|Platforms holding the gains.
sb2>ab2b1|Cheap tools, concentrated ownership.
wr2>j3|Whether AI helps workers more than it replaces them.
ac0>bn3|The wider case for expert help for people who never had it.
ac2>fa4|Whether care can be handled by a machine or needs a person.
hp0>ag2|Whether labs' public claims are shaped by their incentives.
hp1a>cp0|Whether safety rules end up protecting big companies.
ne3>l0|A case where the costs land on workers elsewhere.
hp0>x0|The risk claim at issue.
hy0>hp0|Whether safety talk is marketing.
x3>rc0|The race argument itself.
x4>hp2|Whether present and future risks compete.
x1>au0|The 'just autocomplete' argument itself.
ag0>wl0|Whether progress is slowing.
wl0>ag0|Whether human-level AI is close.
ag2a>x1a|Fast progress and what it means for risk.
su0>x0|The extinction risk this view accepts.
hy1>rc0|The same 'better us than them' argument in the race debate.
sf1>hy2a|Self-grading versus outside oversight.
ps2a>hy2a|Fixes that companies grade themselves.
hy2a>ri1a|The same problem with lab figures.
tl0>rs0|Who is responsible for how a tool is used.
ps1a>rs1|Whether makers are responsible when chatbots do harm.
d2a>rs1|Whether makers are responsible for misuse.
et2>rs0|Accountability when AI causes harm.
ok0>et0|What would make an AI product ethical enough to use.
e2>bn1|The case that AI will speed up science.
mr4>ri2a|Whether AI can run whole research loops.
mr4a>wl1a1|Whether scoreable wins predict real-world progress.
sl1>bn2|Medical AI and the lives at stake.
sf0>bn4|The wider safety benefits.
tn1a1>c1a|The pirated-copies ruling.
fa0>j0|The jobs argument underneath.
fa3a>j1a2|Whether job loss is a policy problem.
fa3a1a>wr4|Whether sharing the gains is enough.
fa4>hl0|Whether AI should be making health decisions."""
miss=[]
# 1 remove
for r in REMOVE:
    a,b=K(r); n=N[a]; before=len(n.get('xr',[])); n['xr']=[x for x in n.get('xr',[]) if x['to']!=b]
    if len(n['xr'])==before: miss.append('remove '+r)
    if not n['xr']: del n['xr']
# 2 notes
for k,v in NOTES.items():
    if not v: continue
    a,b=K(k)
    if a not in N: miss.append('node '+a); continue
    hit=False
    for x in N[a].get('xr',[]):
        if x['to']==b and not x.get('note'): x['note']=v; hit=True
    if not hit: miss.append('note '+k)
# 3 new
added=0
for line in NEW.splitlines():
    ks,note=line.split('|'); a,b=K(ks)
    if a not in N or b not in N: miss.append('missing node '+ks); continue
    if H[a]==H[b]: miss.append('same thread '+ks); continue
    xs=N[a].setdefault('xr',[])
    if any(x['to']==b for x in xs): miss.append('dup '+ks); continue
    xs.append({'to':b,'note':note}); added+=1
# any remaining without note
rem=[(a,x['to']) for a,n in N.items() for x in n.get('xr',[]) if not x.get('note')]
print('added',added,'misses',miss,'still no note',rem)
for tid,(f,raw,t) in files.items():
    json.dump(t,open(f,'w'),indent=1,ensure_ascii=False); open(f,'a').write("\n" if raw.endswith("\n") else "")
