# Applied 2026-12-02: body for slop sp2a1a (Gerstgrasser et al. 2024; Dohmatob et al., ICLR 2025). No new
# sources. Do not re-run.
import json
f='data/threads/slop.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['sp2a1a']
n['body']=[
"This reply answers the worry that AI answers will get worse as the web fills with AI-made text, because models trained again and again on their own output degrade. It says the experiments behind that worry replaced the human data with AI data at each round, which isn't how the web works: new text piles up alongside the old.",
"A 2024 study led by Stanford researchers tested both setups across language models and other kinds of generative models. Replacing the data each round did make performance decline round after round. Adding each round's AI-made data on top of the original human data did not: the error stayed within a fixed limit however many rounds were run.",
"Other work complicates the picture. A study by researchers at Meta and NYU, published at ICLR in 2025, found in a simplified setting that even a very small share of AI-made data can stop bigger training sets from improving performance, and that larger models can make this worse, though very large ones may soften it.",
"The reply shows collapse isn't inevitable when human data is kept. It doesn't show human writing will keep being produced at the same pace, which the reply itself names as the real question.",
]
n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 5 in substance.
