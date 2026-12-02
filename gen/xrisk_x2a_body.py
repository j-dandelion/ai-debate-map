# Applied Dec 2, 2026 (xrisk x2a body; adds the 2024 survey round). Do not re-run.
import json
f='data/threads/xrisk.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['x2a']
n['body']=[
 "This reply answers the claim that experts are split on how likely extinction is, since in the 2023 AI Impacts survey half of respondents put the chance at 5% or more. It accepts the split and asks what the numbers would mean if they were roughly right.",
 "For an outcome that can't be undone, a 5% chance is very high. People refuse far smaller risks of disaster in everyday life: a passenger wouldn't board a plane with a 5% chance of crashing. The critics quoted against the survey question its wording and sample, but none of them puts the risk at zero.",
 "The next round of the survey, answered by 1,580 researchers in December 2024 and published in September 2026, asked about 'human extinction or similarly permanent and severe disempowerment'. The mean answer was 18%, over half gave 10% or more, and a third gave 20% or more. The question differs from 2023's, and the authors note some non-response bias.",
 "The move claims that even the lower estimates justify serious precautions. It doesn't claim the survey numbers are precise, and the reply below argues they are guesses rather than real probabilities.",
]
n['src']=['espai','espai2024','espai2024_lw']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 4 of 5 and 1 in part (the plane line
# kept as the reply's own argument, framed as such; "none is quoted giving a figure"; 10% response rate;
# reworded survey shares; x2a1's own wording).
# Follow-up: summary's 'don't put the risk at zero' changed to match the body, per the reviewer's point.
