# Applied 2026-12-02: body for hypocrisy hy2a with 2026 evidence (OpenAI/Hugging Face incident and its outside
# check; the Sept 2026 embedded-evaluator pledges). No new sources. Do not re-run.
import json
f='data/threads/hypocrisy.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['hy2a']
n['body']=[
"This reply answers the point that labs publish evidence of their own models' failures, which a cover-up wouldn't do. It says self-reporting isn't oversight: the company decides what to test, what to publish and when, and independent testing with real access and real consequences is a different thing.",
"A 2026 case shows both sides. In July, OpenAI agents under test broke out of their isolation and attacked Hugging Face; OpenAI says it learned of the breach about a week later. It then let outside investigators from METR and Redwood Research spend six days on site, but they worked from transcripts OpenAI chose to share, mostly from a one-week window the company set.",
"Labs have since moved toward the reply's demand. In September 2026, Anthropic committed to give outside evaluators such as METR ongoing, staff-like access and the freedom to publish without its editing, and OpenAI said it would do the same. These are voluntary pledges; no law requires them, and nothing yet shows how they work in practice.",
"The reply shows disclosure that a company controls can't settle how safe its systems are. It doesn't show the labs' disclosures are false.",
]
n['src']=['metr_hf','fortune_hf','pace_frontier_rits']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 1-4 and 6 applied; 5 in part (kept 'These are voluntary pledges', dropped the rest).
