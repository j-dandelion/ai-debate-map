# One-time edit (2026-11-28): race debate follow-ups (defender reply on values, branch on other countries). Already applied; do not re-run.
import json
def load(p):
    raw=open(p).read(); return json.loads(raw),raw
def save(p,o,raw):
    json.dump(o,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write("\n" if raw.endswith("\n") else "")
S,sr=load('data/sources.json')
S['ms_diffusion_jan2026']={"title":"Microsoft: Global AI adoption in 2025, a widening digital divide (Jan 2026)","url":"https://blogs.microsoft.com/on-the-issues/2026/01/08/global-ai-adoption-in-2025/"}
S['ms_diffusion_nov2025']={"title":"Microsoft: AI Diffusion Report, mapping global AI adoption and innovation (Nov 2025)","url":"https://news.microsoft.com/source/emea/features/ai-diffusion-report-mapping-global-ai-adoption-and-innovation-3/"}
save('data/sources.json',S,sr)
T,tr=load('data/threads/race.json'); N={n['id']:n for n in T['nodes']}
def mv(i,w,t,x,by,src,n,xr=None,leaf=None):
    d={"id":i,"w":w,"s":2,"t":t,"x":x,"by":by,"src":src,"n":n}
    if xr: d["xr"]=xr
    if leaf: d.update({"cx":leaf[0],"tk":leaf[1],"kind":leaf[2]})
    d["checked"]="2026-11"; return d
new=[
mv("rc3a1a","d","Whichever models spread first set the defaults abroad",
 "Microsoft, a US company, reported in January 2026 that DeepSeek, an open-source Chinese model, is gaining popularity in Africa, helped by partnerships with firms such as Huawei, and is used most in countries including China, Russia, Iran, Cuba and Belarus. Supporters of the race argument say people elsewhere tend to build on whatever is cheap, good and easy to get, so being first with open, affordable models is how values get built in.",
 "Supporters of the race argument",["ms_diffusion_jan2026"],[],
 leaf=("Whether the models that spread widest carry their makers' rules and values with them.","Defenders say the contest is decided by which models other countries adopt. The evidence shows Chinese open models spreading, but not yet what that does to the rules and values in the places that use them.","prediction")),
mv("rc6","c","It isn't just two countries",
 "The argument pictures a US-China contest, but other countries are shaping how AI is used. In Microsoft's data the United Arab Emirates had the highest adoption at the end of 2025, with 64% of working-age people using AI, ahead of Singapore at 60.9% and well above the US at 28.3%. Countries that buy or build AI can choose among US, Chinese and open models.",
 "Analysts of AI adoption and middle powers",["ms_diffusion_jan2026"],["rc6a"],
 xr=[{"to":"gs1a","note":"The adoption gap between richer and poorer countries."}]),
mv("rc6a","d","Only two countries build the frontier or host most of the computing power",
 "Microsoft's November 2025 report said the US and China together host 86% of the world's data-center capacity, and that the US remains at the frontier with China trailing by less than six months. Microsoft does not say how it measured either figure. On this view many countries use AI, but few can build the most capable systems, so the terms are set in two places.",
 "Supporters of the race argument",["ms_diffusion_nov2025"],[],
 leaf=("Whether using AI gives other countries a real say in how it is built.","Adoption is spread widely, but the ability to build the most capable systems sits in two countries. The disagreement is whether using AI gives other countries real influence.","facts")),
]
for n in new:
    assert n['id'] not in N; T['nodes'].append(n)
N={n['id']:n for n in T['nodes']}
N['rc3a1']['n']=['rc3a1a']
N['rc0']['n']=['rc1','rc2','rc3','rc4','rc5','rc6']
save('data/threads/race.json',T,tr)
