# Applied 2026-12-04 (hour run): bodies for race rc4 and rc5, first replies that had none. Built only from
# facts already in their summaries and sources (AP via PBS on the Sept 2026 summit, CSIS, Brookings,
# War on the Rocks). Do not re-run.
import json
f='data/threads/race.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
for k in ('rc4','rc5'): assert not m[k].get('body')
m['rc4']['body']=[
 "This reply answers the case for racing, which says that if democracies slow down, China sets the terms. It says the argument never defines what winning would be, so it can't say when a lead is enough or what falling behind would cost.",
 "Winning could mean having the best single model, the widest everyday use of AI, or a military advantage, and these can come apart. Estimates of the gap also differ. After the September 2026 summit between the two countries' leaders, President Trump said the US leads by at least a year, maybe a year and a half. The case for racing, citing a CSIS analysis, says Chinese models are only months behind. The two figures measure different things, and neither says which kind of lead decides the outcome.",
 "This shows the racing argument rests on an undefined goal, and that a lead of months may not hold. It doesn't show a lead is worthless. The next reply argues that the frontier of model capability and computing power is where a lasting lead would come from.",
]
m['rc5']['body']=[
 "This reply answers the case for racing, which sets building faster against falling behind. It says those aren't the only options: rivals can keep competing while also setting up ways to manage the risks they share.",
 "It points to recent steps. In September 2026 the US and China agreed to set up a channel for reporting AI incidents and a dialogue on AI risks, while Trump said the US would not slow its AI work. In 2024 Presidents Biden and Xi affirmed that humans, not AI, should decide on using nuclear weapons. There is precedent from the Cold War: a US-Soviet hotline set up in 1963 was followed in 1987 by Nuclear Risk Reduction Centers, created while the two rivals kept competing.",
 "This shows that competition and risk-reduction can run side by side, so racing need not mean racing with no limits. It doesn't show the new channel will change anything. The next reply notes that it sets no limits on development, that China's readout was brief, and that no way to verify it has been published.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in m[k]['body']) for k in ('rc4','rc5')])
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: dropped "between the two countries'
# leaders", labelled Trump's lead figure as one rival's claim. Declined: removing "citing a CSIS analysis"
# (rc0's own source is csis_china, which the reviewer didn't have).
