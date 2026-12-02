# Applied 2026-12-02 (2025-source sweep): body for agents aq3a with 2026 system-card injection data across labs
# (VentureBeat, Jun 2026). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['vb_injection_2026']={'title':'VentureBeat: Anthropic’s browser agent got hijacked 31.5% of the time before safeguards engaged (Jun 1, 2026; compares 2026 disclosures by Anthropic, OpenAI, Google and Meta)','url':'https://venturebeat.com/security/anthropic-browser-agent-hijacked-31-percent-before-safeguards-engaged'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/agents.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['aq3a']
n['body']=[
"This reply answers the claim that agents can be hijacked by hidden instructions in what they read, and that the problem may never be fully solved. It agrees there may be no complete fix and says that isn't the standard: phishing and fraud were never eliminated either, yet people still use email and online banking. The goal is to keep the risk smaller than the benefit.",
"OpenAI's December 2025 description of its approach fits this: an automated attacker that probes its own agent, fast patching, a logged-out mode, and advice to give agents narrow tasks rather than broad access.",
"2026 figures show layered defenses doing a lot of the work. VentureBeat's June comparison found Anthropic's newest browser agent was fooled on 31.5% of attempts by an adaptive attacker with safeguards off, and on 0.5% with its full safeguards on, though the article notes developers using the bare model don't get those safeguards. Meta's guardrail tools cut attack success on a public benchmark from 17.6% to 1.75%. OpenAI reported a single robustness score for one kind of tool connection, and Google published no figure.",
"The reply shows the risk can be cut sharply. It doesn't show it can be cut enough for agents trusted with money or sensitive data, and the labs measure it in ways that can't be compared.",
]
n['src']=n['src']+['vb_injection_2026']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 2-6 applied; 1 kept as the reply's own analogy ("it says"), which its reviewed summary already states.
