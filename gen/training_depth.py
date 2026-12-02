# Applied Dec 1, 2026 (training depth: tn1, tn1a, tn1a1; Third Circuit ruling added). Do not re-run.
import json
f='data/threads/training.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
D['tn1']['body']=[
 "The reply accepts that people learn from others' work, but says two things break the comparison: scale and substitution. A person reads perhaps a few thousand books in a lifetime. A model is trained on millions of works, and the result can turn out competing text, images or music on demand, at almost no cost.",
 "Harm to the market for the original is one of the four factors US fair-use law weighs. In Kadrey v. Meta (June 2025), Judge Vince Chhabria found Meta's training highly transformative and ruled for Meta, but only on the record the authors had built. He wrote that a market-dilution argument, in which AI output in the same genre crowds out human books, might well have won, and he stressed that his ruling didn't make such training lawful.",
 "The first appeals court to rule on AI training, the Third Circuit, held in September 2026 that a startup called ROSS couldn't claim fair use for training a legal research tool on Westlaw's headnotes. Market harm counted against ROSS: its product competed with Westlaw, and the copying hurt a growing market for licensing training data. The court set generative AI apart and didn't decide that question.",
 "The move claims that scale and substitution make training different in ways the law can count. It doesn't show that a particular AI system has cut a particular author's sales, which is the evidence courts have so far asked for.",
]
D['tn1']['src']=['cleary','kadrey_goodwin','ballard_ross']
D['tn1']['checked']='2026-12'
a=D['tn1a']
a['t']="Two courts found training transformative"
a['x']="In June 2025, two federal judges ruled that training AI on books was fair use because the use was transformative. One of them compared it to people learning from what they read."
a['body']=[
 "The reply points to what courts have decided about generative AI. In June 2025, two federal judges in San Francisco ruled for AI companies in authors' lawsuits. In Bartz v. Anthropic, Judge William Alsup held that training on books Anthropic had bought was fair use, and he likened it to people learning from what they read. Two days later, in Kadrey v. Meta, Judge Vince Chhabria found Meta's training highly transformative and ruled for Meta.",
 "Transformative means the use serves a different purpose from the original: a novel is written to be read, while training extracts patterns to build a tool. Courts give that factor heavy weight, and in both cases it favored the companies.",
 "The move claims that judges who have ruled on generative training so far found the training itself transformative. It doesn't claim courts accept the human-learning comparison across the board: Chhabria didn't, and he said his ruling rested on the authors' weak evidence of market harm. The reply below takes up another limit, how the books were obtained.",
]
a['src']=['bartz','kadrey_goodwin','ballard_ross']
a['checked']='2026-12'
b=D['tn1a1']
b['x']="The same ruling said downloading pirated books wasn't fair use, which led to a $1.5 billion settlement. And in September 2026 the first appeals court to rule on AI training found against it, though for a tool that doesn't generate text."
b['body']=[
 "The reply narrows what the Anthropic ruling allowed. Judge Alsup split the company's conduct in two. Training on books it had bought and scanned was fair use, but downloading millions of titles from pirate sites such as Library Genesis was not, and that part was headed for trial.",
 "Anthropic settled instead. A federal judge gave final approval on July 20, 2026 to a $1.5 billion settlement covering roughly half a million works, about $3,000 per work. A settlement sets no binding precedent, and the training ruling came from a single district court, so other courts can reach different conclusions. Anthropic, a party to the case, says the ruling that training on books is fair use remains the law.",
 "Other courts have since drawn limits. Judge Chhabria said his ruling for Meta didn't make such training lawful. In September 2026, the Third Circuit upheld a ruling that a legal research startup, ROSS, couldn't claim fair use for training its tool on Westlaw's headnotes, though the court said that tool doesn't generate text and left generative AI open.",
 "The move claims the fair-use win depends on how the copies were obtained and isn't settled law. It doesn't show that training on books bought legally is unlawful.",
]
b['src']=['bartz','bartz_tc','kadrey_goodwin','ballard_ross']
b['why']="Accurately states the limit of the ruling it answers, backed by the settlement that followed and the first appeals ruling on AI training."
b['checked']='2026-12'
# restatements in tn0/tn1 bodies of the retitled reply
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
S=json.load(open('data/sources.json'))
S['kadrey_goodwin']={'title':'Goodwin: Northern District of California judge rules that Meta\'s training of AI models is fair use (Kadrey v. Meta, Jun 2025)','url':'https://www.goodwinlaw.com/en/insights/publications/2025/06/alerts-practices-aiml-northern-district-of-california-judge-rules'}
S['ballard_ross']={'title':'Ballard Spahr: Third Circuit addresses fair use in AI training, leaves generative AI questions unresolved (Oct 2026)','url':'https://www.ballardspahr.com/insights/alerts-and-articles/2026/10/third-circuit-addresses-fair-use-in-ai-training-but-leaves-generative-ai-questions-unresolved'}
S['bartz_tc']={'title':"TechCrunch: Anthropic's landmark $1.5B copyright settlement is approved (Jul 2026)",'url':'https://techcrunch.com/2026/07/20/anthropics-landmark-1-5b-copyright-settlement-is-approved/'}
open('data/sources.json','w').write(json.dumps(S,indent=1,ensure_ascii=False)+'\n')

# Reviewer fixes applied afterwards in place (see commit message).
