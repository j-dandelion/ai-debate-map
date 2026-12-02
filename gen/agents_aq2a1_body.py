# Applied 2026-12-02 (2025-source sweep): body for agents aq2a1 with the Ninth Circuit's Amazon v. Perplexity
# (Aug 2026) via ABA Business Law Today. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['aba_agentic_liability']={'title':'ABA Business Law Today: Agentic AI and the emerging liability gap (Oct 2026; on Amazon.com Services v. Perplexity AI, 9th Cir., Aug 4, 2026)','url':'https://www.americanbar.org/groups/business_law/resources/business-law-today/2026-october/agentic-ai-emerging-liability-gap-businesses/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/agents.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['aq2a1']
n['body']=[
"This reply answers the claim that existing law already makes the company deploying an agent responsible for it. It says the case usually cited, Air Canada's chatbot, was about a false statement and a refund. An agent that deletes data, moves money or sends messages raises harder questions: how the cost splits between the developer, the company using it and the person who gave it access, and whether contracts can push the risk onto users.",
"The first US appeals ruling on a commercial agent, in August 2026, shows how unsettled this is. Amazon had sued Perplexity over its shopping agent, which used customers' Amazon accounts, and won a preliminary injunction. The Ninth Circuit lifted it, finding Amazon unlikely to show the agent had 'accessed' its systems under anti-hacking law, and calling the agent a tool rather than a person for that law's purposes. It also said it wasn't creating new rules for AI agents and left open whether Perplexity could be liable in tort for what the agent did.",
"An October 2026 review of the case for the American Bar Association concludes that the law here remains unsettled, and advises businesses to limit what agents can do, require human approval for sensitive actions and keep logs.",
"The reply shows the Air Canada ruling doesn't answer these questions. It doesn't show courts will leave victims without a remedy.",
]
n['src']=n['src']+['aba_agentic_liability']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 5 ('first' dropped; court's own words quoted; 'declined to decide'; ABA Business Law Today article; advice reworded).
