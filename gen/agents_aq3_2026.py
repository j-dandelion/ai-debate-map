# Applied Dec 2, 2026 (2025-source sweep: agents aq3 body with 2026 in-the-wild prompt-injection evidence). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['csa_ipi26']={'title':'Cloud Security Alliance: Indirect prompt injection goes operational (Apr 2026)','url':'https://labs.cloudsecurityalliance.org/research/csa-research-note-indirect-prompt-injection-in-the-wild-2026/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/agents.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['aq3']
n['body']=[
 "An agent reads web pages, emails and documents and then acts. If any of that text contains hidden instructions, the agent may follow them, which turns anything it reads into a possible attacker.",
 "The developers themselves say this can't be fully fixed. In December 2025 OpenAI wrote that prompt injection is unlikely ever to be completely solved, likening it to scams on the web, and the UK's National Cyber Security Centre said such attacks may never be fully prevented and advised limiting their impact instead.",
 "In 2026 the attacks moved from demonstrations to real use. A Cloud Security Alliance research note in April reported that Google had seen a 32% relative rise in malicious injected content on the pages it crawls between November 2025 and February 2026, and that Palo Alto Networks' Unit 42 had documented twelve cases aimed at AI agents. The same note lists bug bounties paid by Anthropic, GitHub and Google for injection flaws in their coding agents that could expose API keys. It says hidden instructions get past most input filters and recommends layered limits instead, such as restricting what tools an agent can use and requiring human approval for high-impact actions.",
 "The move claims that agents carry a risk that can be reduced but not removed. It doesn't show how often real users are harmed.",
]
n['src']=['tc_openai_inj','openai_atlas','csa_ipi26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 8 of 9 (OpenAI and NCSC
# attributed separately and reworded, "could carry an attack", the CSA note's provenance and its own
# framing, "detected" cases, bounty amounts and which flaws exposed keys, the note's caveat on defenses,
# source title labeled). Closing paragraph kept: provenance now sits in the evidence paragraph.
