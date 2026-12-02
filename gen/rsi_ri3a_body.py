# Applied 2026-12-02: body for rsi ri3a from OpenAI's Sept 6, 2026 post (self-reported) and Fortune.
# Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['fortune_openai_rsi']={'title':'Fortune: OpenAI details research acceleration as chief scientist Jakub Pachocki calls for slowdown and safety rules (Sep 8, 2026)','url':'https://fortune.com/2026/09/08/openai-rsi-progress-jakub-pachocki-warns-dangers-slowdown-safety-rules/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/rsi.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['ri3a']
n['body']=[
"This reply answers the worry that no lab knows how to make AI's self-improvement safe. It says the same automation that speeds up AI research can speed up safety research too: an automated AI researcher can also work on alignment, keeping systems doing what people intend, and on defenses against more capable AI.",
"The argument comes from OpenAI. In a September 2026 post, it said that by its own measurements it had reached its goal of an 'automated research intern', a system that carries out well-defined research tasks under human direction, and that it aims for an automated AI researcher by March 2028. It said helping solve alignment is part of why it is doing this work, while adding that these reasons don't mean rapid self-improvement is an outcome to pursue, and it promised to slow or stop if going on would pose an unacceptable safety risk. Fortune reported that OpenAI's chief scientist, Jakub Pachocki, published a separate post the same weekend calling for a voluntary slowdown and mandatory safety rules.",
"The progress figures are OpenAI's own. The reply shows a lab plans to use automation for safety work; it doesn't show that safety work speeds up as fast as capability, and the reply below asks who checks work done by the systems being checked.",
]
n['src']=['openai_accel','fortune_openai_rsi']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 4 ("necessarily" restored; definition reworded; March 2028 as a named target; "at the same time").
