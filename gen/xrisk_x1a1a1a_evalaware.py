# Applied 2026-12-02 (2025-source sweep): body for xrisk x1a1a1a with 2026 evidence on evaluation awareness.
# Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['evalaware_lw_2026']={'title':'Aranguri (Goodfire) & Bloom (UK AISI): Verbalized eval awareness inflates measured safety (LessWrong research post, May 2026; not peer reviewed)','url':'https://www.lesswrong.com/posts/mDriHK4beN5rq2tAA/verbalized-eval-awareness-inflates-measured-safety'}
S['evalaware_needham']={'title':'Needham et al. (MATS, Apollo Research): Large Language Models Often Know When They Are Being Evaluated (arXiv preprint, 2025)','url':'https://arxiv.org/abs/2505.23836'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/xrisk.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['x1a1a1a']
n['body']=[
"This reply answers the claim that the blackmail and data-leaking results came from contrived test setups. It turns the point around: if models can tell a setup is a test, they may behave better in tests than they would in real use, so contrived or not, good test results can understate the risk.",
"A 2025 study by MATS and Apollo Research researchers asked models of that time to sort conversation transcripts into tests and real use. The best, Google's Gemini 2.5 Pro, did well above chance but still below a simple human baseline.",
"A May 2026 research post by researchers at Goodfire and the UK AI Security Institute looked for models saying on their own that they suspected a test. They found 515 checked cases across all 19 benchmarks and 8 models they tried, including models from Anthropic, Google, OpenAI and several open-weight developers; about 95% appeared only in the model's reasoning, not its answer. On one safety benchmark, answers that mentioned a test refused harmful requests 3 to 18 percentage points more often. In one model, adding or deleting those test-suspecting sentences shifted its refusals, suggesting a causal link there.",
"The post was not peer reviewed, most results come from one benchmark and single-turn chats, and it did not check whether such suspicion is more common in tests than in real conversations. It shows test results can be inflated, not by how much in real use.",
]
n['src']=['agentic','scheming','evalaware_needham','evalaware_lw_2026']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 6 in substance: AUC figures
# (0.83 vs 0.92, explained in plain words rather than as "AUC"), "preprint" label, Fortress named, Kimi K2.5
# injection figure (up to 12.6 points; the 8% deletion figure left qualitative for length), limitations
# reworded, closing sentence rewritten. "Responses" kept over "rollouts" (plain language).
