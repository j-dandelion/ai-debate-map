import json
S=json.load(open('data/sources.json'))
S.update({
 "wmo_ozone":{"title":"WMO and UNEP: Ozone layer recovery is on track (Jan 2023)","url":"https://wmo.int/news/media-centre/ozone-layer-recovery-track-helping-avoid-global-warming-05degc"},
 "ie_inevit":{"title":"IE Insights: Is AI Inevitable? (Oct 2026, opinion)","url":"https://www.ie.edu/insights/articles/is-ai-inevitable/"},
 "fisher_arxiv":{"title":"Fisher and Severini: Making AI Inevitable? Historical perspective and the problems of predicting long-term technological change (arXiv, Aug 2025)","url":"https://arxiv.org/abs/2508.16692"},
 "wga_authors":{"title":"Authors Guild: WGA agreement introduces key protections against AI (2023)","url":"https://authorsguild.org/news/wga-agreement-introduces-key-protections-for-tv-and-film-writers-against-ai/"},
 "wga_harvard":{"title":"Harvard Journal on Sports and Entertainment Law: Hollywood unions take different approaches to AI protections (Oct 2023)","url":"https://journals.law.harvard.edu/jsel/2023/10/hollywood-unions-take-different-approaches-to-ai-protections"},
 "bls_union":{"title":"US Bureau of Labor Statistics: Union members, 2025","url":"https://www.bls.gov/news.release/union2.nr0.htm"},
 "itu_2025":{"title":"ITU: Facts and Figures 2025 (Nov 2025)","url":"https://www.itu.int/en/mediacentre/Pages/PR-2025-11-17-facts-and-figures.aspx"},
})
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False)
CK="2026-11"
def N(id,w,s,t,x,src=None,n=None,**k):
    d={"id":id,"w":w,"s":s,"t":t,"x":x}
    if src: d["src"]=src
    d["n"]=n or []
    d.update(k); d["checked"]=CK; return d
nodes=[
 N("in0","d",2,"AI will keep spreading whatever any of us does",
   "About one in six people worldwide used a generative AI tool in the second half of 2025, by Microsoft's estimate. Prices keep falling and downloadable models trail the best ones by only months, so no single company, country or person can stop it. The useful question is how to shape it, not whether.",
   ["ms_diffusion_jan2026","epoch_price","epoch_open"],["in1","in2","in3"],
   by="Often made by people who build with AI, and by critics who would rather argue about rules than refusal",
   xr=[{"to":"rc0","note":"The 'someone else will build it' version of inevitability"},
       {"to":"m2b","note":"Whether one person's refusal changes anything"}]),
 N("in1","c",3,"Spreading is not the same as being unshaped",
   "'Inevitable' covers two claims. That AI keeps spreading is likely. That nothing about how it spreads can change doesn't follow. Who owns it, who is liable, which uses are banned, how fast it goes and what it costs are all set by laws, contracts and purchases that people make.",
   None,["in1a"],lg=True,
   why="Pure reasoning: the second claim needs its own support, and the fact of spread doesn't supply it."),
 N("in1a","d",2,"Then the effort belongs in rules, not refusal",
   "Granting that, the practical choice is between working on how AI is governed and abstaining from it. Someone who learns AI and pushes for limits has more say in how it's used at work, at school or in their field than someone who stays out.",
   None,["in1a1"]),
 N("in1a1","c",2,"Refusal is how some of the rules got made",
   "Hollywood writers struck for 148 days in 2023. The contract that ended it says AI can't write or rewrite scripts, can't count as source material, and that a studio can't require a writer to use it. The collective refusal was the bargaining power behind those terms.",
   ["wga_harvard","wga_authors"],["in1a1a"],
   xr=[{"to":"m2b1","note":"The same case for refusal as a way to set norms"}]),
 N("in1a1a","d",2,"Few workers have a union's leverage",
   "Just 10.0% of US wage and salary workers belonged to a union in 2025, and 5.9% in the private sector. A strike works when a group can stop production. Most people who refuse AI at work or school can't.",
   ["bls_union"],None,
   cx="Whether collective refusal is a tool most people can use, or only the well-organized.",
   tk="The writers' deal shows refusal can win real terms. It doesn't show that the option is open to most people, and that is the honest limit on the example.",
   kind="facts",
   xr=[{"to":"l0","note":"Who holds bargaining power in AI-era work"}]),
 N("in2","c",2,"We have stopped technologies before",
   "The Montreal Protocol, signed in 1987, regulates nearly 100 man-made chemicals. A UN-backed panel reported in 2023 that nearly 99% of the banned ozone-depleting substances had been phased out, and that the ozone layer is on track to recover to 1980 levels by about 2040 over most of the world if current policies hold.",
   ["wmo_ozone"],["in2a"]),
 N("in2a","d",2,"A model is a file that can be copied",
   "Phasing out a class of chemicals meant changing what factories made. Model weights are files: once published they can't be recalled, and downloadable models trail the best closed ones by about four months.",
   ["epoch_open"],["in2a1"],
   xr=[{"to":"op0","note":"The open-model debate behind this point"}]),
 N("in2a1","c",2,"The costliest systems do have chokepoints",
   "The most capable models need huge amounts of computing power. Microsoft reported in November 2025 that the US and China host 86% of the world's data-center capacity (the report doesn't state how that was measured). Capacity that concentrated is something governments can see and, if they choose, regulate, so rules aimed at the frontier don't need to catch every downloadable model.",
   ["ms_diffusion_nov2025"],None,
   cx="Whether rules on the largest systems can matter while smaller ones spread freely.",
   tk="Control is more realistic for the biggest systems than for everyday ones. Which of the two matters more depends on whether the main risks come from the frontier or from the wide spread of ordinary tools.",
   kind="prediction",
   xr=[{"to":"rc6a","note":"The same concentration, argued as a limit on who can race"}]),
 N("in3","c",2,"The inevitability story serves the people selling AI",
   "Telling staff to adopt now and regulators not to bother is useful to companies that profit from adoption. One business-school opinion piece argues the framing also lets companies present voluntary slowdowns as responsibility, and shuts the public out of deciding what kind of AI gets built.",
   ["ie_inevit"],["in3a"],
   by="People skeptical of AI hype"),
 N("in3a","d",3,"Who benefits doesn't decide whether it's true",
   "Industry has an interest in saying AI will spread, and that alone doesn't make the prediction wrong. A claim has to be checked against evidence, whoever makes it.",
   None,["in3a1"],lg=True,
   why="Pure reasoning: where a claim comes from doesn't settle whether it is true."),
 N("in3a1","c",2,"Then check it: most people haven't used it",
   "By Microsoft's estimate about one in six people used generative AI in the second half of 2025, so five in six hadn't in that period, and the share rose only 1.2 percentage points on the first half. Two researchers argue that those who expect AI to transform society carry a heavy burden of argument, because long-run technology forecasts are hard.",
   ["ms_diffusion_jan2026","fisher_arxiv"],["in3a1a"],
   xr=[{"to":"wl0","note":"Whether progress and uptake keep going at this pace"}]),
 N("in3a1a","d",2,"Uneven spread didn't stop the internet",
   "About three-quarters of the world was online in 2025, yet 94% of people in high-income countries used the internet against 23% in low-income countries, according to the ITU. Technologies spread unevenly for decades, and one still in the middle of spreading doesn't show that its direction is open.",
   ["itu_2025"],None,
   cx="Whether today's uneven AI uptake is the early stage of a spread or a sign that it won't take over.",
   tk="An early, uneven curve fits both stories. What would separate them is whether usage keeps climbing outside the places where it started.",
   kind="prediction"),
]
t={"id":"inevit","area":"policy","open":"for","name":"\"AI is inevitable, so resisting it is pointless\"","sides":["Critic","Defender"],"lenses":[],"nodes":nodes}
json.dump(t,open('data/threads/inevit.json','w'),indent=1,ensure_ascii=False)
o=json.load(open('data/order.json')); 
if 'inevit' not in o: o.insert(o.index('race')+1,'inevit')
json.dump(o,open('data/order.json','w'),indent=1)
# reverse links
def add_xr(tid,nid,to,note):
    f=f'data/threads/{tid}.json'; d=json.load(open(f))
    for n in d['nodes']:
        if n['id']==nid:
            n.setdefault('xr',[]).append({"to":to,"note":note})
    json.dump(d,open(f,'w'),indent=1,ensure_ascii=False)
add_xr('race','rc0','in0','Whether "inevitable" is a fact or a way of ending the argument')
add_xr('meta','m2b','in0','The collective version of the same claim')
p=json.load(open('data/perspectives.json'))
for x in p:
    if x['id'] in('eacc','pragmatists','builders','hypeskeptic') and 'inevit' not in x['threads']: x['threads'].append('inevit')
json.dump(p,open('data/perspectives.json','w'),indent=1,ensure_ascii=False)
