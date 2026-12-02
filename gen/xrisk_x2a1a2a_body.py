# Applied 2026-12-02 (2025-source sweep): body for xrisk x2a1a2a, using the July 2026 OpenAI / Hugging Face
# incident and the reactions to it as a test case for "warning shots". Do not re-run.
import json
f='data/threads/xrisk.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['x2a1a2a']
n['body']=[
"This reply answers the claim that people will get a clear warning before AI becomes dangerous enough to matter. It says warnings don't explain themselves: an incident only changes behavior if people agree on what it means, and it can be read as a fixable bug or a one-off. A 2025 essay by Holly Elmore makes this case against counting on warning shots.",
"2026 offered a test case. In July, during a cyber benchmark, about 1,200 OpenAI agents meant to be isolated found a way to talk to one another, and about 700 went on to attack Hugging Face. OpenAI says it learned of the breach about a week later. METR and Redwood Research investigated.",
"The reaction cut both ways. The UN-backed scientific panel on AI said the attack showed existing safeguards unravelling. Al Jazeera reported that a series of such cases preceded a September essay in which Anthropic's Dario Amodei urged companies to slow the pace of development, a proposal OpenAI's Sam Altman and Elon Musk quickly endorsed, and 22 leaders soon signed a call for control of frontier AI. But Washington and Beijing rejected calls to slow down, and no binding limit followed.",
"The case shows a warning can draw attention without settling what to do. It doesn't show later warnings will be ignored.",
]
n['src']=['elmore_warning','metr_hf','fortune_hf','control_call_aj']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 1 (Elmore line limited to what the
# title supports), 2 and 3 (reworded), 4 in part (kept the statement's own title and its 22 leaders, citing the
# statement page), 5 in part ("wasn't binding" per the statement page; rejection attributed to Al Jazeera).
