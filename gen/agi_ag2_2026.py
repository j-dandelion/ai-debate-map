# Applied 2026-12-02 (2025-source sweep): ag2 gains a 2026 paragraph: lab leaders' own calls to slow down, and
# OpenAI's self-reported research-intern milestone, both bearing on the hype reading. No new sources.
# Do not re-run.
import json
f='data/threads/agi.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['ag2']
n['body'].insert(2,"2026 gave both readings something to work with. OpenAI said in September that, by its own measurements, it had met its goal of an 'automated research intern' on schedule, and it named March 2028 as its target for an automated AI researcher; the yardstick is the company's own. That same month, Anthropic's chief executive urged the industry to slow the pace of AI progress, and OpenAI's Sam Altman agreed. Skeptics can read warnings like these as another way of signaling power; others see them as an odd sales pitch, since they invite rules on the companies making them.")
n['src']=n['src']+['openai_accel','pace_frontier_rits']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 4.
