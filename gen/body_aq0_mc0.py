# Applied 2026-12-05 (hour run): opening bodies for agents aq0 and milcos mc0, from search excerpts of the pages
# (Gartner press release Jun 25 2025; Nylas State of Agentic AI H2 2026; Congressional Research Service IF13217,
# Oct 2026; Herbert Smith Freehills Kramer, Oct 22 2026). Do not re-run.
import json
S=json.load(open('data/sources.json'))
new={
 'gartner_agent_cancel':{"title":"Gartner: Over 40% of agentic AI projects will be canceled by end of 2027 (Jun 2025)","url":"https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027"},
 'nylas_agentic_h2':{"title":"Nylas: The State of Agentic AI, H2 2026","url":"https://www.nylas.com/agentic-ai-report-h2-2026"},
 'crs_if13217':{"title":"Congressional Research Service: Federal Government and Anthropic, considerations for AI innovation and competition (Oct 2026)","url":"https://www.congress.gov/crs-product/IF13217"},
 'hsf_dccir_anthropic':{"title":"Herbert Smith Freehills Kramer: Supply chain risk designation upheld, Anthropic's loss in the D.C. Circuit (Oct 2026)","url":"https://www.hsfkramer.com/insights/2026-10/supply-chain-risk-designation-upheld-anthropics-loss-in-the-dc-circuit"},
}
for k,v in new.items():
    assert k not in S and all(v['url']!=x['url'] for x in S.values()); S[k]=v
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/agents.json'); t2,m2=load('data/threads/milcos.json')
a=m1['aq0']; m=m2['mc0']
for n in (a,m): assert not n.get('body') and not n.get('src')
a['src']=['nylas_agentic_h2','gartner_agent_cancel']
a['body']=[
 "This opening asks how much freedom to give AI agents, the systems that act rather than only answer, and who answers when one gets something wrong.",
 "Organizations that use agents report that they make mistakes. In its own survey of 1,028 organizations, published in the second half of 2026 by the software company Nylas, 54% reported at least one error caused by an agent in the previous 90 days, most often a workflow the team had to reverse. The rate rose with the number of agents: 45% of organizations running one to five reported an incident, against 70% of those running more than 20. In June 2025 the research firm Gartner forecast that more than 40% of agentic AI projects would be scrapped before the end of 2027, giving rising costs, unclear business value or weak risk controls as reasons. That is a forecast, not a count.",
 "This shows that most of the surveyed organizations had seen an agent error within three months, often enough to plan for. It doesn't show how serious those errors are, or whether more autonomy is worth them, which the replies below argue over.",
]
m['src']=['crs_if13217','hsf_dccir_anthropic']
m['body']=[
 "This opening asks who decides how AI is used in war: the company that built a model, or the government that buys it.",
 "The question came to a head in 2026. According to the Congressional Research Service, Anthropic said it had asked the Defense Department for two exceptions, on fully autonomous weapons and on mass domestic surveillance of Americans. On February 27 the President directed federal agencies to stop using Anthropic's technology, and the Pentagon designated the company a supply-chain risk, a label under federal procurement law that can bar its products from defense work. The Pentagon went on to approve AI models from xAI, Google and six other companies for classified systems. Courts then split. In August a federal judge in California held one designation unlawful, and in September the D.C. Circuit, in a 2-1 decision, upheld a second designation made under a different law.",
 "This shows that courts have not settled the question. The replies below argue for company limits on one side and government discretion on the other.",
]
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
open('data/threads/agents.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/milcos.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in n['body']) for n in (a,m)])
# Reviewer fixes applied: 1-4, 6 (procurement-law gloss), 7, 8 (the authorship note already sits in the thread's balance note). Declined 5: CRS says the first suit was filed in a federal district court in California.
