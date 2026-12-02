# Applied 2026-12-02 (2025-source sweep): hp0 gains Amodei's Sept 2026 essay "We Must Pace the Frontier" and the
# reactions, as a 2026 case both sides of this debate can read. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['pace_frontier_rits']={'title':'NYU Shanghai RITS: Amodei calls to "pace the frontier"; Altman and Musk agree (Sept 2026 summary, links the essay and reactions)','url':'https://rits.shanghai.nyu.edu/ai/amodei-calls-to-pace-the-frontier-altman-and-musk-agree/'}
S['pace_frontier_opb']={'title':'AP via OPB: Anthropic CEO Dario Amodei says AI industry needs to slow down for safety (Sept 12, 2026)','url':'https://www.opb.org/article/2026/09/12/anthropic-ceo-dario-amodei-says-ai-industry-needs-to-slow-down-for-safety/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/hype.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['hp0']
n['body'].insert(2,"A 2026 case tests both readings. In September, Anthropic's chief executive, Dario Amodei, published 'We Must Pace the Frontier', urging the industry to slow how fast it improves its models, though not to stop. OpenAI's Sam Altman agreed and Elon Musk posted support. Anthropic committed to outside evaluators working inside the company and free to publish without its editing; the essay also backs rules for all US frontier companies and curbs aimed at China. President Trump rejected a slowdown, saying whoever wins AI wins.")
n['src']=n['src']+['pace_frontier_rits','pace_frontier_opb']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']), n['src'])
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 3, 4 and 6 in full; 1 reworded to
# "fits both readings"; 2 as "downplayed it, wanting the US to stay ahead of China" (NPR/KPBS headline listed in
# the RITS page: "Trump downplays calls for AI slowdown"); 5 rejected (the China curbs bear on the marketing
# reading), length kept at 250 by shortening paragraph 2's last sentence.
