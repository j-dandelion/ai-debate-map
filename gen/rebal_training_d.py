# Applied 2026-12-04 (rebalance run): critic reply under training tn0b1 ("word-for-word recall seems tied to
# repetition"): tn0b1a, repetition favors the best-known works, which are the ones owners care about most. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['cooper_books_openweight']={'title':'Cooper, Gokaslan, Ahmed, Cyphert, De Sa, Lemley, Ho and Liang: Extracting memorized pieces of (copyrighted) books from open-weight language models (arXiv 2505.12546, v4 Nov 2025)','url':'https://arxiv.org/abs/2505.12546'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/training.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m={'id':'tn0b1a','w':'c','s':2,
 't':'Repetition favors the best-known books',
 'x':"If recall follows repetition, the famous works are the ones most at risk. A study of 17 open models found that most books were barely memorized, but Llama 3.1 70B held nearly all of 1984 and, under loose settings, about 91% of the first Harry Potter book.",
 'src':['cooper_books_openweight'],'checked':'2026-12',
 'body':[
 "This reply answers the point that word-for-word recall seems tied to repetition, so ordinary text is rarely stored. It accepts the pattern and says it cuts the other way for the works people argue about most. Famous books are quoted and copied all over the web, so they are the ones a model is most likely to have stored.",
 "A study led by A. Feder Cooper with co-authors including Stanford's Mark Lemley and Percy Liang, last revised in November 2025, tested 17 open-weight models on 50 books from Books3, a collection of about 200,000 pirated books. Most models did not memorize most books: the highest average extraction rate on random passages was just over 0.6%. But Meta's Llama 3.1 70B had memorized effectively all of 1984, and its extractable share of the first Harry Potter book ranged from about 91% under the loosest setting to about 17% under the strictest.",
 "This shows that the repetition pattern and the Harry Potter case fit together: rare text is seldom stored, popular text can be stored nearly whole. It doesn't show this is true of every model; memorization varied widely between models and books, and the tests used open models, not chatbots as sold. The authors say the results complicate both sides of the copyright cases: memorized books strengthen claims that a model holds a copy, while the rarity of memorization for most books makes class actions harder."],
 'cx':by['tn0b1'].get('cx'),
 'tk':"Both readings fit the study: most text isn't stored, and some famous books are. Whether that makes a model a copier depends on whether the law looks at typical works or at the ones it can replay.",
 'kind':'facts','n':[]}
by['tn0b1']['n'].append('tn0b1a')
for k in ('cx','tk','kind'): by['tn0b1'].pop(k,None)  # no longer an end point
i=[x['id'] for x in N].index('tn0b1'); N.insert(i+1,m)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): 8 of 8, adjusted: title hedged; "not
# memorized"; 1984 attributed to the authors' abstract wording; settings described as "tested"/"reported"; Books3
# without "pirated"; the web-copying link marked untested; "fits" for "shows"; class-action point as the authors
# frame it; tk limited to the study. Also kept "Meta's" (the model's maker is not in dispute).
