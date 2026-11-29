import json
S=json.load(open('data/sources.json'))
S["unep_montreal"]={"title":"UNEP OzonAction: About the Montreal Protocol","url":"https://www.unep.org/ozonaction/who-we-are/about-montreal-protocol"}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False)
f='data/threads/inevit.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
D['in0']['x']="About one in six people worldwide used a generative AI tool in the second half of 2025, by Microsoft's estimate. The cost of a given level of capability keeps falling, and downloadable models trail the best ones by only months, so no single company, country or person can stop it. The useful question is how to shape it, not whether."
D['in0']['body'][0]=D['in0']['body'][0].replace("the price of a given level of performance keeps falling fast","the cost of reaching a given level of capability keeps falling")
D['in1a']['x']="Granting that, the practical choice is between working on how AI is governed and abstaining from it. Someone who learns AI and pushes for limits plausibly has more say in how it's used at work, at school or in their field than someone who stays out."
D['in1a1']['t']="Collective action, strikes included, is how some rules got made"
D['in1a1']['x']="Hollywood writers struck for 148 days in 2023, mainly over pay and residuals, with AI one of the issues. The contract that ended it says AI-generated material isn't a writer's work or source material (so it can't cut a writer's credit or pay), and that a studio can't require a writer to use AI software. The strike was a main source of the bargaining power behind those terms."
D['in1a1']['src']=["wga_harvard","wga_authors"]
D['in1a1a']['x']="Just 10.0% of US wage and salary workers belonged to a union in 2025, and 5.9% in the private sector. A strike works when a group can stop production, and most people who refuse AI at work or school can't. Unions aren't the only lever (lawsuits, professional bodies and legislation also exist), but they are the one that won the writers' terms."
D['in1a1a']['tk']="The writers' deal shows organized action can win concrete terms. Whether most workers have comparable leverage is a separate question: union membership is low, though unions are not the only form of collective action."
D['in2']['src']=["wmo_ozone","unep_montreal"]
D['in2a']['x']="Phasing out a class of chemicals meant changing what factories made, and it had ready substitutes and a limited set of producers (reasoning, not a sourced figure). Model weights are files: once published they can't be recalled, and downloadable models trail the best closed ones by about four months."
# in2a1 becomes non-leaf
a1=D['in2a1']
a1['x']=a1['x'].replace("something governments can see and, if they choose, regulate","something governments can see and, if they choose, regulate (data-center capacity is not the same thing as frontier training compute)")
for k in ('cx','tk','kind'): a1.pop(k,None)
a1['n']=['in2a1a']
t['nodes'].append({"id":"in2a1a","w":"d","s":2,"t":"The two biggest hosts are rivals","x":"Rules on frontier systems would need the US and China, which host most of the capacity, to bind themselves at the same moment while racing each other. A limit that only one side accepts is the situation the race debate describes, and it does nothing about models already published.","n":[],"cx":"Whether the US and China would agree to limit frontier systems.","tk":"Rules on the biggest systems are easier to enforce than rules on everyday ones, if governments choose to act. It would take the US and China acting together, and it does little about models already published. Which matters more depends on whether the main risks come from the frontier or from the wide spread of ordinary tools.","kind":"prediction","xr":[{"to":"rc0","note":"The race logic that makes joint limits hard"}],"checked":"2026-11"})
D['in3']['t']="The framing is not neutral"
D['in3']['x']="'Adopt now or be left behind' is useful to companies that profit from adoption. One opinion piece on IE University's IE Insights argues that the framing also lets companies present voluntary slowdowns as responsibility and strengthens their role in defining AI governance, while the public is excluded from the debate about the technology we want."
D['in3a1']['x']="By Microsoft's estimate about one in six people used generative AI in the second half of 2025, so five in six hadn't in that period, and the share rose 1.2 percentage points on the first half (Microsoft calls it continued growth). Two researchers argue that the claim that AI will profoundly transform society carries a heavy burden of proof, partly because long-run technology predictions are unreliable. That is a claim about transformation, not about how many people use it."
json.dump(t,open(f,'w'),indent=1,ensure_ascii=False)
