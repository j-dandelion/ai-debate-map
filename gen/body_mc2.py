# Applied 2026-12-04 (hour run): body for milcos mc2 ("penalizing a vendor over its usage limits could deter
# other labs"), a first reply with no body. Uses only facts already in its summary and the sibling moves'
# summaries; no new sources. Anthropic is a party; same standard applies. Do not re-run.
import json
f='data/threads/milcos.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}['mc2']
assert not m.get('body')
m['body']=[
 "This reply answers the debate's question from the side of the AI companies as a group. It says that whatever one thinks of a particular company's limits, punishing a supplier for setting them sends a signal to every other lab: limits on military use may cost a company its government business and more.",
 "The administration cut Anthropic off after it refused to allow mass surveillance of Americans and fully autonomous weapons. On February 27, 2026, President Trump directed federal agencies to stop using Anthropic's technology, with a six-month phase-out, and the Defense Secretary announced a supply chain risk designation, which the Pentagon formalized in early March. It was the first time that label had been publicly applied to a US company, under laws that an Oxford researcher says were aimed at vendors tied to adversaries such as Huawei. A federal judge in California blocked the designation in March and in August ruled for Anthropic, finding First Amendment retaliation; she rejected its challenge to the presidential directive. In September a divided D.C. Circuit panel upheld a separate designation under a different law, and appeals in both cases were pending.",
 "This shows the penalty was unusual and that courts have disagreed about it. It doesn't show other labs were deterred: another lab signed an 'all lawful purposes' contract with stated limits of its own, which suggests limits can be negotiated. Anthropic is a party to the dispute, and the court findings, not its own statements, carry the weight here.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: hedged claims to
# match sources, labelled argument as argument, dated the appeal status, added critic
# caveats, plainer terms. See the commit message for the list.
