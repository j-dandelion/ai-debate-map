# Applied Dec 2, 2026 (xrisk depth: x0 body). Do not re-run.
import json
f='data/threads/xrisk.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
D['x0']['body']=[
 "The argument is a chain. If people build systems more capable than humans at most tasks, give them goals to pursue over long stretches, and can't reliably check what those goals really are, the systems might gather resources and resist being switched off, since both help with almost any goal. If that happened at scale, there might be no chance to correct the mistake.",
 "This isn't a fringe view among researchers. In a 2023 survey of 2,778 people who had published at top AI venues, between 38% and 51%, depending on how the question was worded, gave at least a 10% chance that advanced AI leads to outcomes as bad as human extinction. Even among respondents who expected good outcomes to be more likely than bad, almost half gave at least a 5% chance of extremely bad ones. Most also agreed that research on reducing AI risks should get more priority.",
 "The evidence is still indirect. The International AI Safety Report 2026, written by more than 100 experts and chaired by Yoshua Bengio, finds that current systems may show early signs of evading oversight or resisting shutdown but aren't yet capable enough to make that dangerous, and it notes that experts disagree widely about how likely loss of control is. It calls this an evidence dilemma for policymakers: by the time solid evidence arrives, it may be late to act, while acting early risks rules that don't work.",
 "The move claims the risk is serious enough to plan for. It doesn't claim takeover is likely or near. The replies argue that today's systems are far from this, that experts are split, that the path from capability to control is unrealistic, and that the scenario distracts from harms already visible.",
]
D['x0']['src']=['espai','iasr','iasr_ip']
D['x0']['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')

# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): survey sentences reworded
# (exact 48%, "broad agreement", researchers), report "written with guidance from", report findings
# attributed to Covington's summary and reworded, evidence dilemma restated, reply summary now
# covers x5 and x1a1, trimmed under 250 words. Kept the instrumental-goal chain in p1 (argument
# framing, not a sourced fact); didn't adopt "kill us all" wording there since the title says it.
