# Applied 2026-12-05 (hour run): bodies for milcos mc1a and mc2a, the government-side replies, which had none. Built
# only from facts in their summaries and sources already in the map. Anthropic is a party to this dispute. Do not re-run.
import json
f='data/threads/milcos.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
for k in ('mc1a','mc2a'): assert not m[k].get('body')
m['mc1a']['body']=[
 "This reply answers Anthropic's argument that the makers of a model know its limits, and that its models aren't yet capable enough to support mass surveillance or fully autonomous weapons. It says that even if the model has limits, deciding how to manage them is an operational judgment for elected officials and the chain of command, who answer for it, not for a vendor.",
 "Its case comes from the Pentagon's own statements. Defense Secretary Hegseth argued the department shouldn't be limited by a vendor's rules and should be able to use the technology for any lawful purpose. A Pentagon spokesperson said the department had no interest in mass domestic surveillance or autonomous weapons, but would not let any company dictate how it makes operational decisions. According to Axios, officials also called Anthropic's limits 'philosophical' and 'woke', and the Pentagon's lead AI negotiator called Anthropic's CEO, Dario Amodei, a 'liar', while a senior official said the dispute 'was never personal for us'.",
 "This shows a real principle, civilian and military control over military decisions, behind the government's side. It doesn't show that the model is capable enough for the uses Anthropic ruled out, which is the factual question the limits were about.",
]
m['mc2a']['body']=[
 "This reply answers the worry that penalizing Anthropic over its usage limits could deter other AI companies from setting limits of their own. It separates two steps: deciding not to buy from a vendor, and branding that vendor a risk.",
 "The first step, it says, is an ordinary procurement choice. A government can decline to buy from a supplier whose terms it rejects, and the February 2026 order gave agencies such as the Defense Department six months to switch. The Pentagon's position is that it needs a supplier it can rely on for all lawful uses. The legal fight is over the second step: designating the company a supply chain risk and barring military contractors from dealing with it, which a federal judge later found to be unlawful retaliation. The same judge rejected Anthropic's separate challenge to the presidential directive itself.",
 "This shows that the government's choice not to buy can be defended on its own terms, separate from the designation. It doesn't show whether other companies will read the episode as a warning, which is the deterrence the parent describes.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in m[k]['body']) for k in ('mc1a','mc2a')])

# Reviewer fixes (Haiku, 2026-12-05): Axios remarks with the official's denial, 'answer for it', 'capable enough' to match the parent, the judge's rejection of the directive challenge added to mc2a.
