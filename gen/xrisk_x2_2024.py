# Applied Dec 2, 2026 (lead: x2 body trimmed and given the 2024 survey round). Do not re-run.
import json
f='data/threads/xrisk.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['x2']
n['body']=[
 "The survey behind the argument is by AI Impacts: 2,778 researchers from high-profile AI conferences and journals, described by Scientific American as the biggest such poll to date. Asked about the chance of AI causing human extinction or 'similarly permanent and severe disempowerment', half put it at 5% or more. A later round, answered by 1,580 researchers in December 2024 with a 10% response rate, gave a mean of 18%, with answers spread widely.",
 "The defender's reading is that the typical respondent still puts the chance well below certainty, and that the poll shows a split rather than a consensus for alarm. Scientific American's article names researchers who doubt the survey. Thomas Dietterich, a former AAAI president who declined to take part, says the framing assumes an existential-risk perspective and that respondents weren't asked to justify their numbers. Margaret Mitchell says the sample leaves out ethics-focused venues and may skew toward junior researchers.",
 "The article also notes funding for AI Impacts from effective-altruism-linked groups, which critics suggest may have shaped the framing; it presents that as a question rather than proof of bias. AI Impacts' Katja Grace defends the poll. The critic's reply asks what a 5% chance of extinction would mean if it were right.",
]
n['src']=['espai_crit','espai2024_lw']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 4 of 6 (non-response caveat instead of
# "spread widely", two near-copies reworded, "partial funding"). Kept the defender's reading (from the earlier
# reviewed body) and the pointer to the reply below, reworded; restored Grace's outreach answer from the earlier
# reviewed body.
