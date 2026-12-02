# Applied Dec 2, 2026 (2025-source sweep: x0 adds the December 2024 AI Impacts survey, published Sept 2026). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['espai2024']={'title':'AI Impacts: 2024 Expert Survey on Progress in AI (fieldwork Dec 2024, published Sept 2026)','url':'https://aiimpacts.org/wp-content/uploads/2026/09/ESPAI2024.pdf'}
S['espai2024_lw']={'title':'AI Impacts on LessWrong: What did AI researchers think at the end of 2024? (Sept 2026)','url':'https://www.lesswrong.com/posts/62j5mPY8pFo2GD5fo/what-did-ai-researchers-think-at-the-end-of-2024-1'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/xrisk.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['x0']
n['body'][1]="Many researchers take it seriously. In a 2023 survey of 2,778 researchers who had published at top AI venues, 38% to 51%, depending on how the question was asked, put at least a 10% chance on advanced AI causing outcomes as bad as human extinction. The next round, answered in December 2024 by 1,580 researchers (about a tenth of those contacted) and published in September 2026, asked about extinction or a similarly permanent, severe loss of human power: the average answer was 18%, and over half gave 10% or more."
n['src']=['espai','espai2024','espai2024_lw','iasr','iasr_ip']
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 7 of 8 (reworded 2023 line, the 2024
# question quoted with "mean", sample and response rate, the not-a-trend and non-response caveats, report
# lines reworded, "what those goals really are" restored). JSON note was a diff artifact. The reviewer also
# created a stray one-time reminder despite instructions; left to fire and expire (owner told in the final note).
