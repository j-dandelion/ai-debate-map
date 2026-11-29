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

# --- re-parent: replies that sat under a parent on their own side
for c in "bn1 bn2 bn3 bn4".split(): move(c,'bn5')
xpre('bn1',"These are measured results, not potential.")
xpre('bn2',"Also measured, not potential.")
xpre('bn3',"It isn't limited to a handful of specialized projects: it reaches people who never had expert help.")
xpre('bn4',"Also measured, not potential.")
move('fa4','fa2'); move('fa5','fa2')
title('fa4',"Care robots added work and cost hands-on contact")
xpre('fa4',"Taking drudgery out of care isn't always a relief.")
title('fa5',"Offloading tedious work can erode the skill behind it")
xpre('fa5',"Even routine mental work can be where expertise is maintained.")
move('gs3','gs1'); title('gs3',"Access doesn't answer consent")
xpre('gs3',"Even where AI tools reach people, they can be built from a community's data without its say.")
move('sm2','sm1'); move('sm3','sm1')
title('sm2',"The gains don't reach speakers of smaller languages"); xpre('sm2',"The gains aren't evenly shared.")
title('sm3',"AI volume competes with human creators for attention")
xapp('sm3',"Human work now competes with machine volume for attention.")
xpre('sm1',"AI can lift individual creativity, so sameness isn't a given.")
move('sp2','sp1'); title('sp2',"Even the human-written sites that rank are losing readers")
xpre('sp2',"Ranking may favor human writing, but AI summaries cut the clicks that reach it.")
move('d2','d3'); title('d2',"Debunking doesn't undo nonconsensual sexual deepfakes")
xpre('d2',"Debunking helps when the harm is being believed; here the harm is the image itself.")
move('hl2','hl1'); xpre('hl2',"Outside doctor-supervised screening, health AI can do harm.")
xpre('hl1',"Where AI supports clinicians rather than overriding them it can help patients, so one insurer's alleged misuse is a case for oversight, not a ban.")
move('s2','s1a1'); title('s2',"In practice many students use it as a substitute")
xpre('s2',"In practice, many students use AI as a substitute, not as support.")
move('m2b','m1'); xpre('m2b',"Even an informed hard line changes little.")

for k in ('cx','tk','kind'): N['s1a1'].pop(k,None)
touched.add(T['s1a1'])
# --- w2a: it agreed with its D parent; rewrite as a real reply
title('w2a',"Pushback after plans are filed is a late check, not protection")
xset('w2a',"Each of those 75 projects had to be fought one at a time, by residents who showed up at zoning meetings. A system that depends on communities blocking projects one by one is not the same as one that protects them in advance.")
N['w2a']['cx']="Whether community pushback shows the system works or shows it doesn't."
N['w2a']['tk']="Both readings fit the 75 blocked projects. What would separate them is whether harmful projects also get through, which a count of blocked ones can't show."
N['w2a']['kind']="facts"; touched.add(T['w2a'])

# --- xrisk
xset('x2',"Estimates are spread out, and many prominent researchers think extinction talk is overblown. In one survey, half of the researchers put the chance of extinction or permanent disempowerment at 5% or more.")
title('x3',"Even if the risk is real, going alone won't remove it")
xset('x3',"Granting that loss of control is possible, holding back on our own wouldn't prevent it, because less careful developers or countries would build it anyway.")
title('x4',"The takeover scenario is speculative next to harms we can see")
xset('x4',"Unlike bias, labor disruption and deepfakes, extinction rests on untested assumptions about future systems having goals of their own, and talking it up conveniently makes AI sound more powerful than it is.")
title('x1',"Smarter-than-us is a leap from today's systems")
xset('x1',"Chatbots predict the next word and still fail at simple tasks, so nothing yet shows a path to the goal-driven, smarter-than-human systems this scenario supposes. Extinction talk also makes them sound more powerful than they are.")
title('x3a1',"A ban nobody can verify doesn't slow the race")
xset('x3a1',"A ban can't be enforced against rival states or labs that don't sign, so in practice it would bind only the careful developers.")

# --- wealth
xpre('wr1b',"A record-low labor share today doesn't show a permanent shift.")
title('wr5a',"An early usage gap can close fast"); xpre('wr5a',"An early adoption gap needn't last.")

# --- copy
title('c3',"The dispute is being settled by deals, not treated as theft")
xapp('c3',"That suggests the question is being resolved through contracts rather than treated as plain theft.")
title('c4',"The disputed works matter less than 'built on stolen work' implies")
xset('c4',"'Built on stolen work' overstates how much the disputed material matters to what these models can do. Researchers trained 7-billion-parameter models only on public-domain and openly licensed text, and they were competitive with older models trained on unlicensed text.")
title('c2a1',"Competition isn't copying")
xpre('c2a1',"A cheaper competing supply of work isn't itself infringement.")

# --- abundance / trust / open / aiart / safer / accessibility
title('ab2b1a',"Open models keep up, so no one owns the frontier for long")
xset('ab2b1a',"Open models have held roughly the same four-month gap behind the newest frontier models, so capability is harder to lock up than internet audiences were. Once a capable model is released, anyone can run it, adapt it and build on it, permanently.")
xpre('tr2a1',"Confident wrong answers, citations included, are partly a training problem.")
xpre('op1a',"Researchers can only study and defend against stripped-down models if they can examine the weights.")
xpre('ar1',"On the law's test, choosing among outputs isn't the same as making the work.")
title('ar2',"The 'human choices' still lean on artists who weren't asked")
xset('ar2',"The choices made when directing an AI are choices among outputs from tools trained on work by artists who didn't consent and weren't paid, so the work isn't wholly the human's own. The tools now compete with those same artists.")
xpre('sf1a',"The benchmark is human drivers in the same cities.")
title('ac2',"On-demand AI can become the excuse to withdraw human help")
xset('ac2',"The same instant, cheap help can be used to justify cutting the human support it replaces. Disability advocates worry that cheap AI will be used to cut human support workers, interpreters and caregivers.")

# --- race
title('rc1',"Racing pressure pushes safety aside")
xset('rc1',"The case for building first rests on a rival being close behind, and that same pressure justifies cutting corners on testing. Arms-race thinking has led to dangerous outcomes before.")
xrep('rc1a',"US limits on exporting advanced chips slowed China's ability to scale while US labs kept their safety programs.","Competing doesn't require cutting safety: US limits on exporting advanced chips slowed China's ability to scale while US labs kept their safety programs.")
xrep('rc6a',"The article does not state","Microsoft's report does not state")

# --- benefits / bubble
xpre('bn6',"Even if the upside rivals electricity, 'most beneficial' is a net claim, and costs count.")
xpre('bn1a',"Beyond AlphaFold and weather models, headline claims have not always held up.")
title('bb1a',"The big spenders can fund the gap from profits")
xpre('bb1a',"Even if customer revenue trails the build-out,")
N['bb1a']['x']=N['bb1a']['x'].replace("Even if customer revenue trails the build-out, The","Even if customer revenue trails the build-out, the")
xpre('bb3b',"Unlike 2008, a pop wouldn't cascade through lenders.")
xapp('bb3b1a',"Off-balance-sheet private-credit deals are not covered by those ratings.")

# --- successor / art
xrep('su3a',"Faggella says his project's aim is","In IEEE Spectrum, Dan Faggella says the aim of his 'worthy successor' project is")
xpre('a2',"Some of the lost paid work is offset by new creators.")
xrep('a1a1a'," It's the same pattern as the entry-level jobs data.","")

# --- military / hypocrisy / ethical
xpre('ml1',"A ban on autonomy could itself cost lives.")
title('ml1a',"Precision isn't the same as choosing the right target")
xpre('hy2',"Publishing their own risks fits taking them seriously.")
xpre('et2a',"Much of this checklist is already becoming baseline rather than an extra demand on any one product.")

# --- milcos / never / mathai
xapp('mc2',"Other labs may read this as the price of setting limits on use.")
xpre('mc1a',"Even if the model has limits, managing them is an operational judgment that elected officials and the chain of command answer for.")
title('n5',"It's mostly identity, not reasons")
xrep('n5a',"Calling it fear also lets you skip","Calling it identity also lets you skip")
title('n2a1a',"Unlike those cases, the scraping is still going on")
xrep('n2a1a',"The scraping is ongoing, most creators","Unlike medicine's past experiments or old land seizures, the scraping is ongoing: most creators")
title('mr3',"The Navier-Stokes claim is clouded by a credit dispute")
xpre('mr3',"Whether the result is genuinely independent AI discovery is contested.")
title('mr2a',"Early opacity doesn't last: the unit distance proof was improved within weeks")
xpre('mr2a',"A proof that teaches little at first can teach a lot once humans digest it.")

# --- faith
title('fa1',"The encyclical asks for guardrails, not a rejection")
xrep('fa1',"not for a ban.","a narrower claim than that AI inherently degrades work, and not a ban.")
xpre('fa3a1',"Income and security can be provided other ways, which covers part of the harm; structure and status would have to be rebuilt elsewhere.")
xrep('fa3a1',"Income and security can be provided other ways. In Finland's","In Finland's")

# --- energy / water / jobs / fakes / power / agents / tutor
title('aq2a1a',"An agent can be treated like an employee, with contracts shifting the cost")
title('e2',"AI could help cut emissions elsewhere")
xset('e2',"AI could help cut emissions elsewhere, offsetting some of its own footprint: grid optimization, discovering new materials, better weather forecasts.")
xset('e3',"AI is one of many energy uses, and its electricity draw isn't unusual: streaming, gaming, crypto, air conditioning and holiday lights all use energy too.")
xpre('e5a',"Cleaner power and generator rules would help, but the harm from today's grid is already measurable.")
xpre('w2',"Local opposition can stop a harmful drain before it happens.")
title('j2',"Productivity creates demand for work elsewhere")
xset('j2',"Productivity gains raise demand for labor elsewhere: cheaper services, new products and more output overall mean total jobs need not fall even if some tasks are automated.")
xrep('j1a',"The same research finds","The research behind that 1940 figure also finds")
xpre('j1a1',"So far, the AI era hasn't repeated that pattern.")
xrep('j3a',"The same data shows","Studies that find flat or rising employment where AI assists also find")
xpre('d1',"The 'fake news' part of the worry has not shown up where it was most feared.")
xset('d3a',"Detection keeps lagging behind generation, and the assistants used for fact-checking can't be assumed safe: researchers testing AI tools in 2026 found that models sometimes suggested ways around their own election safeguards.")
title('k1a1',"One national standard is not capture")
title('tu1',"Many students use it to do the work, not learn from it")
xapp('tu1',"So a patient tutor is not what a sizable share is using.")

# --- inevit / meta / rsi / psychosis / noethics / labor
xrep('in3',"'Adopt now or be left behind' is useful to companies that profit from adoption.","The claim that AI will spread whatever anyone does is useful to companies that profit from adoption, so it deserves scrutiny.")
xrep('in2a1a',"A limit that only one side accepts is the situation the race debate describes,","A limit that only one side accepts leaves that side behind in an arms race,")
title('in3a1',"Then check it: forecasts like this are unreliable")
xset('in3a1',"Two researchers argue that the claim that AI will profoundly transform society carries a heavy burden of proof, partly because long-run technology predictions are unreliable. Today's use is a snapshot, not a trajectory: by Microsoft's estimate about one in six people used generative AI in the second half of 2025, up 1.2 percentage points on the first half (Microsoft calls it continued growth).")
xrep('ri1a',"OpenAI set the goal, defined \"research intern\", took the measurements and declared success.","OpenAI chose the metric (agent workdays), took the measurements and reported the result itself.")
xpre('ri2b',"Bottlenecks in one step don't settle that progress stays slow.")
xrep('ri3a1',"In the Hugging Face incident,","In an incident OpenAI reported involving Hugging Face,")
title('ps3a1',"Safeguards can be aimed at the at-risk without restricting everyone")
xpre('ps3a1',"Rules can be targeted at the vulnerable instead of restricting everyone.")
xrep('ne1a1',"'Not catastrophic' isn't the same as 'no concerns.'","'The wrong belongs to abusers and lawmakers' isn't the same as 'no concerns.'")
xset('ne0',"AI is a tool like any other, the worries are a moral panic, and using it raises no ethical questions at all. This is the common hard-line version from the other direction.")
xset('l2',"Phones, clothes and coffee also rely on low-paid, hard work, so exploitative pay is typical of global supply chains rather than special to AI.")

for f in touched:
    pass
for f,(t,nl) in files.items():
    if f in touched:
        open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if nl else ''))
print(len(touched),'files written')
