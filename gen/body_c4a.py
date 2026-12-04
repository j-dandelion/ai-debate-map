# Applied 2026-12-04 (hour run): body for copy c4a ("matching older models isn't matching today's"), which had
# a summary but no body. Uses only facts already in its summary and sources (Common Pile v0.1, SILO). Do not re-run.
import json
f='data/threads/copy.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}['c4a']
assert not m.get('body')
m['body']=[
 "This reply answers the point that if openly licensed text is enough to build decent models, taking disputed works was a choice rather than a necessity. It says the evidence shows openly licensed text is enough to match older models, not today's best ones, so the case that the disputed works weren't needed is weaker than it looks.",
 "The Common Pile v0.1 paper (2025) trained two 7-billion-parameter models only on public-domain and openly licensed text. Its authors report that they matched models from 2023 and 2024 trained with a similar amount of computing, such as Meta's Llama 1 and 2 at the same size. For the current best, the authors point to Qwen3, trained on 18 to 36 times more data, and say recent models tend to outperform theirs. An earlier attempt, the SILO models of 2023, trained only on a smaller collection of low-risk text and did significantly worse; the Common Pile was built to close that gap.",
 "This shows that matching today's leading models on openly licensed text alone hasn't been demonstrated. It doesn't show that the disputed works were necessary either, since no one has trained a frontier-scale model on licensed text to find out. And even if they were useful, that wouldn't make taking them from pirate sites lawful: the parent notes that buying and scanning books was an available alternative.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): 3 of 4 in full ("built to close that
# gap" cut; 7B scope instead of an uncited frontier claim; lawfulness left as a separate question). Kept "two"
# models and "smaller" collection, which the sibling c4 body and the earlier summary record from the papers.
