# Applied Dec 2, 2026 (2025-source sweep: mathai mr4 and mr4a updated with the 2026 Nature paper on The AI Scientist and its documented limits). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['nature_aiscientist26']={'title':'Lu et al.: Towards end-to-end automation of AI research (Nature 651, 2026; arXiv version)','url':'https://arxiv.org/abs/2606.15497'}
S['ubc_aiscientist26']={'title':'UBC Science: New AI scientist conducts its own research (Mar 2026)','url':'https://science.ubc.ca/news/2026-03/new-ai-scientist-conducts-its-own-research'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/mathai.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['mr4']
n['body'].insert(2,"The AI-written paper's own account then cleared a higher bar. In March 2026 Nature published the team's description of The AI Scientist, a system built by Sakana AI with academic partners that comes up with ideas, writes and runs code, analyzes results, drafts the paper and reviews it. The team also reports an automated reviewer whose scores closely matched human reviewers' acceptance decisions.")
n['src']=['alphaevolve','alphaevolve_paper','sciam_aiscientist','nature_aiscientist26']; n['checked']='2026-12'
n=D['mr4a']
n['body']=[
 "This reply answers the claim that AI tools are finding results in computing and machine learning too, through Google's AlphaEvolve and an AI-written paper that passed workshop review.",
 "It says these successes cluster where answers can be checked automatically. DeepMind describes AlphaEvolve as most useful where progress can be clearly and systematically measured, as in math and computer science. The AI-written paper was one of three the team submitted to a workshop that accepted about 70% of papers; people chose the topic and which three to submit, and the paper was withdrawn after review as agreed in advance.",
 "The team's 2026 Nature paper lists limits of its own: the system sometimes produced underdeveloped ideas or inaccurate citations, and it was tested on machine-learning research, where experiments run on a computer.",
 "The move claims that AI research tools work best where a computer can score the result, and that most science has no automatic scorer. It doesn't show that the tools can't spread to other fields.",
]
n['src']=['alphaevolve','sciam_aiscientist','nature_aiscientist26','ubc_aiscientist26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
for i in ['mr4','mr4a']: print(i,sum(len(p.split()) for p in D[i]['body']))
# Reviewer verdict: reject with fixes (Haiku, Dec 2, 2026). Applied 1, 3-8: no "higher bar" framing (the
# workshop bar caveat stated), automated-reviewer claim attributed to UBC with its exact sense, UBC cited on
# mr4, DeepMind and workshop sentences reworded, limits attributed to UBC, unsourced "experiments run on a
# computer" dropped; JSON note was a diff artifact. Fix 2 adapted: Sakana AI kept (other coverage ties the
# ICLR workshop paper to Sakana's AI Scientist-v2) alongside "university researchers including Jeff Clune".
# Re-reviewed after fixes.
# Re-review (Haiku): approve with fixes; applied 2-5 and 7 (reworded near-copies, "clearest successes",
# limits reworded, DOI link), trimmed to 250 words. Kept the "humans picked the topic and the three
# papers" point, which was already sourced and reviewed in mr4a's summary.
