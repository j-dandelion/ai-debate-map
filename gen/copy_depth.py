# Applied Dec 1, 2026 (copy depth: c1a, c1a1, c1a1a, c1b, c1b1). Do not re-run.
import json
f='data/threads/copy.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
D['c1a']['x']="Anthropic had downloaded millions of books from pirate sites, and that part wasn't fair use. It settled for $1.5 billion, about $3,000 a book for roughly 482,000 books. 'Stolen' was literally true for part of what it collected."
D['c1a']['body']=[
 "The reply points to the part of the Bartz case the company lost. Judge Alsup ruled that training on books Anthropic had bought was fair use, but that downloading millions of titles from the pirate sites Library Genesis and Pirate Library Mirror was not, and that question was headed for trial.",
 "Anthropic settled. On July 20, 2026, Judge Araceli Martínez-Olguín gave final approval to a $1.5 billion settlement, about $3,000 for each of roughly 482,000 books. Anthropic must destroy the downloaded files and any copies made from them. Anthropic, a party to the case, told the court that neither pirate dataset was in the training data of any model it released commercially.",
 "So for part of what one company collected, 'stolen' is more than a figure of speech: a judge found the downloading wasn't fair use, and the company paid. The move doesn't show the same for other companies' data, or that the pirated books ended up in a released model.",
]
D['c1a']['src']=['bartz','jurist','bartz_ag']
D['c1a']['checked']='2026-12'
D['c1a1']['body']=[
 "The reply argues the case shows the law working. Authors sued, a judge found that part of the copying wasn't fair use, and the company paid what lawyers on both sides call the largest copyright recovery in US history.",
 "The payout was large by the law's own yardstick. The court noted that about $3,000 per book is four times the $750 legal minimum for ordinary infringement. The court also cut the lawyers' fees to about 6.8% of the fund, so most of the money goes to authors and publishers.",
 "The move claims that existing copyright law can catch and price this kind of wrong. It doesn't show that creators outside this case will be paid, which the reply below takes up.",
]
D['c1a1']['src']=['bartz','bartz_ag']
D['c1a1']['checked']='2026-12'
D['c1a1a']['body']=[
 "The reply argues that paying after a lawsuit isn't the same as the system working. A settlement isn't a verdict, so it binds no other court or company, and the ruling behind it came from a single trial court.",
 "The deal is also narrow. It releases only Anthropic's past downloading and copying of the listed books, through August 2025. Claims about AI output, and about works not on the list, are left open. Dozens of other cases are still being fought, over news articles, art, music and code as well as books.",
 "The move claims the settlement doesn't settle the wider question or reach most creators. Its forecast that most creators whose work was scraped will never be paid is a prediction; it depends on cases that haven't been decided.",
]
D['c1a1a']['src']=['bartz','bartz_ag','cleary']
D['c1a1a']['checked']='2026-12'
b=D['c1b']
b['x']="Fair use is decided case by case, and rulings differ. The first appeals court to rule on AI training, in September 2026, found against it for a tool that doesn't generate text. The biggest generative cases, including NYT v. OpenAI and artists v. Stability AI, are still being fought."
b['body']=[
 "The reply argues that one trial judge's ruling doesn't settle the law. US fair use is weighed case by case, a district court ruling binds no other court, and the cases so far point in different directions.",
 "In September 2026 the Third Circuit, the first federal appeals court to rule on AI training, upheld a finding that the legal research startup ROSS couldn't claim fair use for training its tool on Westlaw's headnotes. The court set generative AI apart, because ROSS's tool can't produce new expression, and left that question open. Meanwhile the New York Times case against OpenAI and Microsoft, and the artists' case against Stability AI and Midjourney, haven't been decided.",
 "Outputs are a separate question. Even where training is allowed, a model that reproduces a protected work in its answers can still infringe.",
 "The move claims the legal question is open. It doesn't claim courts have found generative training unlawful; none has so far.",
]
b['src']=['cleary','getty','ballard_ross']
b['checked']='2026-12'
c=D['c1b1']
c['body']=[
 "The reply argues that calling training theft gets ahead of the law. In the US, whether a use is fair is decided by courts, and the two judges who have ruled on training generative models sided with the companies on training itself, on the records before them.",
 "The record so far supports a narrower charge. A judge found that downloading pirated books wasn't fair use, and an appeals court ruled against one AI training use in September 2026, for a legal research tool that doesn't generate text. Neither ruling found that training a generative model on lawfully obtained work is unlawful.",
 "The move claims that, until courts rule against generative training, 'theft' is an accusation and not a finding. It doesn't answer whether training is fair to creators, which is a separate question from what the law permits.",
]
c['src']=['bartz','ballard_ross','cleary']
c['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
S=json.load(open('data/sources.json'))
S['bartz_ag']={'title':'Authors Guild: Court grants final approval of $1.5 billion Anthropic copyright settlement (Jul 2026)','url':'https://authorsguild.org/news/court-grants-final-approval-anthropic-copyright-settlement/'}
open('data/sources.json','w').write(json.dumps(S,indent=1,ensure_ascii=False)+'\n')

# Reviewer fixes applied afterwards in place (see commit message).
