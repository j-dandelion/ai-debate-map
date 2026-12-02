# Applied Dec 2, 2026 (2025-source sweep: productivity pd1a1 adds Faros AI's 2026 report). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['faros_2026_hn']={'title':'HackerNoon: AI is writing more code and creating a review bottleneck (on Faros AI’s AI Engineering Report 2026, vendor study)','url':'https://hackernoon.com/ai-is-writing-more-codeand-creating-a-review-bottleneck'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/productivity.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['pd1a1']
n['body'].insert(2,"Faros's 2026 follow-up, built from telemetry on about 22,000 developers in more than 4,000 teams, as summarized by HackerNoon, points the same way at a larger scale: tasks completed per developer rose about 34%, while the median time a pull request waited in review rose about 441%, pull requests merged with no review at all rose 31%, and incidents per pull request rose about 243%.")
n['body'][3]="Faros sells developer analytics and tools for managing AI coding spend, so it has a stake in how the results are read. Both reports track correlations; they don't test what causes them."
n['src']=['faros_paradox','faros_2026_hn']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 5 (two near-copies reworded, the
# 2026 report's gains added for fairness, causation caveat limited to the 2025 study plus the press-summary
# note, "heavy and light AI use"), trimmed to 250.
