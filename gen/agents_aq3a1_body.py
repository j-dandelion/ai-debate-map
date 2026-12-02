# Applied 2026-12-02 (2025-source sweep): body for agents aq3a1 with 2026 evidence that risk grows with what an
# agent can do (Anthropic system-card figures via WorkOS, a vendor, and VentureBeat). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['workos_surface']={'title':'WorkOS blog: Prompt injection depends on the surface, not the model (Aug 2026; vendor of access-control tools, citing Anthropic’s Opus 4.6 system card)','url':'https://workos.com/blog/ai-agent-governance-prompt-injection-surface-not-model'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/agents.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['aq3a1']
n['body']=[
"This reply answers the claim that hijacking can be managed the way scams are, with layered defenses and careful use. It says the careful settings take away much of what makes an agent useful: limited access, narrow instructions and logged-out modes protect people by letting the agent do less.",
"OpenAI's own December 2025 guidance says wide latitude makes it easier for hidden content to steer an agent, and one summary of that guidance, by Unite.AI, argued that following it makes the product less appealing.",
"2026 figures from Anthropic's own testing point the same way. As reported by WorkOS, a company that sells access-control tools, the same Claude model resisted every attack in 200 tries in a tightly limited coding setting, but in a setting where it operated a computer screen, attacks succeeded 17.8% of the time on the first try and 78.6% by the 200th without safeguards, and 57.1% with them. VentureBeat noted that Anthropic's lowest browser figure applies only with its full safeguards, which developers using the bare model don't get.",
"The reply shows that more freedom means more exposure. It doesn't show narrow agents are useless: OpenAI says narrow tasks make attacks harder without making them impossible.",
]
n['src']=n['src']+['workos_surface','vb_injection_2026']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 4 (two near-copies reworded; Opus 4.6 named and '2026' dropped; Opus 4.8 figures and the API caveat stated).
