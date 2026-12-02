# Applied 2026-12-02 (2025-source sweep, top lead): ri3 gains Amodei's Sept 2026 pacing essay and OpenAI's
# matching pledge. Do not re-run.
import json
f='data/threads/rsi.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['ri3']
n['body'].insert(1,"In September 2026 the labs went further. Anthropic's chief executive, Dario Amodei, argued in 'We Must Pace the Frontier' that the industry should deliberately slow gains in model capability, without stopping, so safety work can catch up, and Anthropic committed to giving outside evaluators such as METR ongoing, staff-like access. OpenAI's Sam Altman said OpenAI would do the same. These are the companies' own statements and pledges.")
n['src']=n['src']+['pace_frontier_rits','pace_frontier_opb']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 2 and 3 applied; 1 rejected (AP's
# report, cited, says the slowdown is meant to give safety measures time to catch up; the excerpt file held only
# the RITS summary).
