# Applied 2026-12-04 (hour run): bodies for energy e6a1 and e1b1 and power k1a1, replies that had none. Built only
# from facts in their summaries and sources already in the map. Do not re-run.
import json
fe='data/threads/energy.json'; te=json.load(open(fe)); me={x['id']:x for x in te['nodes']}
fp='data/threads/power.json'; tp=json.load(open(fp)); mp={x['id']:x for x in tp['nodes']}
for m in (me['e6a1'],me['e1b1'],mp['k1a1']): assert not m.get('body')
me['e6a1']['body']=[
 "This reply answers the projection that generative AI's electronic waste could grow hundreds of times over by 2030. It doesn't dispute the projection. It points out that the projection assumes nothing is done to reduce the waste.",
 "The same study's authors, as summarized in a 2024 science news release, estimate that keeping data-center equipment in use longer, reusing parts and recycling could cut that e-waste by 16% to 86%. The wide range reflects how many of these steps are adopted: a few modest measures give the low end, and adopting them all gives the high end.",
 "This shows that the size of the problem depends a lot on choices, not only on how fast AI grows. It doesn't show those steps will be taken. The higher figure needs every measure adopted, and the estimate comes from a model, not from measured waste.",
]
me['e1b1']['body']=[
 "This reply answers the point that the real environmental problem is the industry's build-out, not anyone's personal use: new gas plants, strain on the grid and costs that can land on household power bills. It agrees about the target and says the fix is energy policy, not refusing AI.",
 "Its proposal is to make data centers pay their own grid costs and buy clean power. It points to a sign that regulators have started: in June 2026 the Federal Energy Regulatory Commission, which oversees interstate electricity markets, ordered grid operators to justify or reform how they charge data centers and other very large users.",
 "This shows that the costs the critics describe can be addressed through rules. It doesn't show the rules will be strong enough or arrive in time. An order to justify or reform rates is a first step, and it doesn't on its own stop new gas plants from being built.",
]
mp['k1a1']['body']=[
 "This reply answers the claim that competition among a few giants is still concentration, and that the industry is using federal power to block state AI laws. It says a single national standard is reasonable in itself, and that the democratic process is pushing back against going further.",
 "It points to a Senate vote of 99 to 1 against a blanket ban on state AI rules, as described by the Center for American Progress. A national standard can spare companies a patchwork of differing state laws, which on this view is a fair goal and not evidence of capture.",
 "This shows that the strongest version of preemption, a blanket ban on state rules, failed in the Senate. It doesn't show that capture isn't happening by other routes, such as the executive order and Justice Department task force described in the claim above, or that a national standard would be as strong as the state laws it replaces.",
]
open(fe,'w').write(json.dumps(te,indent=1,ensure_ascii=False)+'\n')
open(fp,'w').write(json.dumps(tp,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in m['body']) for m in (me['e6a1'],me['e1b1'],mp['k1a1'])])
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: removed glosses beyond the summaries (what FERC
# oversees, gas plants, the low/high-end mapping, the patchwork argument), k1a1 now says it answers only the
# preemption half. Declined: retitling e6a1 (in leads) and "parent claim (k1a)" (the map's bodies say "claim above").
