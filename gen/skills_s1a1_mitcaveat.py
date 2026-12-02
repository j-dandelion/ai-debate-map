# Applied 2026-12-02 (2025-source sweep): s1a1 rests on session 4 of the MIT "Your Brain on ChatGPT" preprint.
# Adds sample size, preprint status (v2 Dec 31 2025, no journal reference listed) and the Dec 2025 outside comment.
# Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['mit_brain_comment']={'title':'Stankovic et al.: Comment on "Your Brain on ChatGPT" (arXiv preprint, Dec 2025)','url':'https://arxiv.org/abs/2601.00856v1'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/skills.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['s1a1']
n['body'].insert(2,"The evidence here is thin. The MIT work is a preprint: 54 people took part in the first three sessions, and only 18 returned for the fourth, where the write-first comparison happened. A revised version went up in December 2025 with no journal publication listed. That same month, four outside researchers posted a comment pointing to the small sample, questions about reproducing the analyses and the brain-scan methods, and inconsistent reporting, and said some results could be read more conservatively.")
n['src']=n['src']+['mit_brain_comment']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']), n['src'])
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): "limited" plus the authors' own
# "preliminary" caution; "four researchers" (affiliation not checked); EEG wording. Kept "preprint" over
# "not peer reviewed" (current review status not confirmed) and kept session 4 as the write-first comparison
# (the Brain-to-LLM swap is that comparison), worded as the swap.
