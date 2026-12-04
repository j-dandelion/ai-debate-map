# Applied 2026-12-04 (rebalance run): defender reply under training tn0b ("a reader can't recite the book back"):
# tn0b1, recitable copies are concentrated in heavily repeated text; most of what a model reads it can't replay.
# Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['lrec_dutchnews26']={'title':'Veerbeek, Berendsen, Polimeno and van den Bosch: Memorization or lucky guesses? Detecting short sequences from copyrighted Dutch news in LLM output (LREC 2026)','url':'http://www.lrec-conf.org/proceedings/lrec2026/pdf/2026.lrec2026-1.473.pdf'}
S['getty_uk_judgment']={'title':'High Court of England and Wales: Getty Images v Stability AI, judgment (Nov 4, 2025)','url':'https://www.judiciary.uk/wp-content/uploads/2025/11/Getty-Images-v-Stability-AI.pdf'}
S['mosaic_memory26']={'title':'Shilov, Meeus and de Montjoye: The mosaic memory of large language models (Nature Communications, Jan 2026)','url':'https://www.nature.com/articles/s41467-026-68603-0'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/training.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m={'id':'tn0b1','w':'d','s':2,
 't':'Famous books are the exception, not the rule',
 'x':"Word-for-word copies show up mainly for text repeated many times online. A 2026 study found GPT-4 could not reproduce randomly chosen Dutch news articles beyond chance, only short repeated boilerplate. A UK court accepted in 2025 that an image model does not store its training images.",
 'src':['lrec_dutchnews26','getty_uk_judgment','mosaic_memory26'],'checked':'2026-12',
 'body':[
 "This reply answers the point that a model, unlike a reader, can recite a book back, shown by chatbots reproducing much of the first Harry Potter book. It says that case is an outlier: long word-for-word recall is concentrated in works copied all over the internet, while most of what a model is trained on leaves no recitable copy.",
 "A 2026 study from Utrecht University, presented at the LREC conference, tested GPT-4 and another model on 1,000 random articles from each of several Dutch news outlets, giving them the start of an article and checking whether they continued it word for word. The randomly chosen articles did not differ consistently from a baseline of chance overlap; the authors call long verbatim recall of random Dutch news rare, in contrast with findings for very prominent outlets such as The New York Times. What the models did tend to reproduce were short, standard passages repeated across an outlet's site, such as column intros. In the UK, the High Court's 2025 ruling in Getty Images v Stability AI described an image model as not storing its training data, a point Getty did not dispute.",
 "This shows recitation depends heavily on repetition, so 'models store their training data' overstates the norm. It doesn't settle the matter: a January 2026 Nature Communications paper found models also memorize from near-duplicates, which current filtering misses, and the books that are recitable are often the most valuable ones."],
 'cx':'Whether a model that can replay a few famous works, but not most of what it reads, is closer to a reader or to a copier.',
 'tk':'The evidence points to memorization being uneven: rare for ordinary text, real for heavily repeated works. Each side\'s picture fits a different part of the training data.',
 'kind':'facts','n':[]}
by['tn0b']['n'].append('tn0b1')
for k in ('cx','tk','kind'): by['tn0b'].pop(k,None)  # no longer an end point
i=[x['id'] for x in N].index('tn0b'); N.insert(i+1,m)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): 12 of 13 (title no longer claims books;
# baseline wording; "described" and "training data" for Getty; random cut-off points; boilerplate "stood out";
# one close paraphrase reworded; "suggests"; Nature finding stated as the paper does; unsourced claims about
# "most training data" and valuable books cut; crux and take narrowed to the evidence). Not applied: adding a
# critic reply under tn0b1; the move ends the branch on purpose in this rebalance run, and the Nature finding is
# in its body. Lead for a later critic reply recorded in research/leads.md.
