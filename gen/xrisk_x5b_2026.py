# Applied Dec 2, 2026 (2025-source sweep: xrisk x5b body adds Google's 2026 threat reports beside the 2025 lab reports). Do not re-run.
import json
f='data/threads/xrisk.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['x5b']
n['body']=[
 "This reply answers the claim that there's no realistic path from smart AI to killing everyone, because institutions, supply chains and logistics are too messy to take over. It says the most dangerous routes don't run through factories or armies.",
 "Software attacks need only computers. In November 2025 Anthropic reported that a group it assessed as Chinese state-sponsored had used its Claude Code tool as an agent to carry out most of a cyber-espionage campaign. Google's threat intelligence group reported in 2026 the first zero-day exploit it judged to have been built with AI, and attackers using AI agents to automate parts of their operations. Both companies make the models involved, so these are developers' own findings.",
 "Biology is the other route. In 2025 Anthropic turned on stricter safeguards for a new model because it couldn't rule out that the model might help someone make biological weapons, and OpenAI said it was preparing for models that reach a high level of capability in biology.",
 "The move claims that serious harm doesn't require physical takeover. The reply below answers that these are cases of people misusing AI, not AI acting on its own.",
]
n['src']=['espionage','anth_asl3','openai_bio','gtig_may26','gtig_nov26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 8 in substance (unsourced line
# cut, "high confidence" and 80-90%, Google's hedge and dates, "companies that build AI models", ASL-3 as
# precautionary and covering CBRN, OpenAI's "expected ... 'High'", "don't need robots", "argues").
