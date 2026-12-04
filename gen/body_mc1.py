# Applied 2026-12-04 (hour run): body for milcos mc1 ("makers know the limits of what they built"), a first reply
# with no body. Uses only facts in its summary and its source; Anthropic's reasons are its own account. Do not re-run.
import json
f='data/threads/milcos.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}['mc1']
assert not m.get('body')
m['body']=[
 "This reply answers the debate's question in favor of letting AI companies set limits. It says the company that built a model is best placed to know what the model can't yet do reliably, so its limits can be a safety judgment rather than a political one.",
 "In the dispute with the Pentagon in early 2026, Anthropic said its models were not yet capable enough to support mass surveillance or fully autonomous weapons safely. It cited the risk of misidentifying a target, of escalating a conflict, and of making a lethal decision that can't be reversed. It said these were not permanent limits, which frames them as tied to how reliable current models are rather than as a refusal to work with the military. On this view, a maker that knows a system's failure modes and says so is giving the buyer information it needs.",
 "This shows the reasoning behind one company's limits. It doesn't show the reasoning is right, or that the company, rather than the government, should make the final call; the next reply argues that elected officials and the chain of command decide how the military operates. The account here is Anthropic's own, and Anthropic is a party to the dispute.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: hedged claims to
# match sources, labelled argument as argument, dated the appeal status, added critic
# caveats, plainer terms. See the commit message for the list.
