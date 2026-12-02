# Applied 2026-12-02: opening body for trust tr0 (court hallucination counts through April 2026). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['heise_halluc']={'title':'heise online: AI hallucinations in court (2026; on NPR’s report and Damien Charlotin’s database)','url':'https://heise.de/-11257675'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/trust.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['tr0']
n['body']=[
"This opening argues that AI chatbots can't be trusted, because they state false things with the same confidence as true ones, and nothing in the answer shows which is which.",
"Courts have become the clearest record of the problem, because there a made-up source is easy to spot and has consequences. A database kept by Damien Charlotin, a Paris-based legal researcher, counted about 712 court decisions worldwide dealing with AI-invented citations or quotes by late 2025, about 90% of them written that year, Bloomberg Law reported. By April 2026 his count passed 1,300, according to NPR's reporting. More than 220 US federal cases involving such citations appeared in the first three months of 2026, by a University of Illinois Chicago law library count. Judges have sanctioned lawyers, and a few judges have published faulty rulings themselves.",
"Charlotin also notes that many of these filings come from people representing themselves, and that AI has still helped people get access to justice.",
"The opening shows false output is common enough to burden courts. It doesn't show AI is less reliable than other sources people use, or that checking can't fix it, which the replies below argue about.",
]
n['src']=['halluc_bl','halluc_uic','heise_halluc']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 4 in substance.
