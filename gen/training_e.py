# Applied 2026-12-04 (hour run): defender reply under training tn1a2 ("a German court said memorized lyrics in
# ChatGPT are copies"): tn1a2a, a UK court found an image model was not a copy. Clears the training branch-balance
# warning. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['cms_getty_uk']={'title':'CMS: AI and copyright case tracker, Getty Images v Stability AI (UK High Court; status as of Jan 2026)','url':'https://cms.law/en/int/publication/artificial-intelligence-and-copyright-case-tracker/united-kingdom-getty-images-us-inc-ors-v-stability-ai-ltd'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/training.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m={'id':'tn1a2a','w':'d','s':2,
 't':'A British court found an image model was not a copy',
 'x':"European courts are split. In November 2025 England's High Court held that Stable Diffusion was not an infringing copy of Getty's photos, because the model did not store or reproduce them. Getty had dropped its training and output claims before judgment, and an appeal was reportedly allowed.",
 'src':['getty_uk_judgment','cms_getty_uk'],'checked':'2026-12',
 'body':[
 "This reply answers the Munich ruling that song lyrics memorized in OpenAI's models were copies. It says another European court, looking at a different kind of model, reached the opposite view on whether a trained model is itself a copy of what it learned from.",
 "In Getty Images v Stability AI, decided on November 4, 2025, Mrs Justice Joanna Smith of the High Court of England and Wales accepted that an AI model can be an article under UK copyright law, but held that Stable Diffusion was not an infringing copy. According to the CMS case tracker's summary of the judgment, the model did not store or embody reproductions of Getty's works, and its weights did not contain or allow extraction of any specific image. Getty had abandoned its main copyright claims about training and outputs late in the trial, partly because the training happened outside the UK. It won narrow trademark findings over watermarks in early model versions. Permission to appeal the copy question was reportedly granted in December 2025.",
 "This shows that whether a model is a copy depends on the facts of what it retains, and that a court can find it isn't. It doesn't contradict the Munich ruling directly: the lyrics were shown to be reproducible from the model, while Getty did not show its images were. Neither ruling is final."],
 'cx':by['tn1a2'].get('cx'),
 'tk':"The two rulings fit together if the test is whether a model can reproduce a work. Appeals in both countries will decide whether that test holds.",
 'kind':by['tn1a2'].get('kind') or 'facts','n':[]}
by['tn1a2']['n'].append('tn1a2a')
for k in ('cx','tk','kind'): by['tn1a2'].pop(k,None)
i=[x['id'] for x in N].index('tn1a2'); N.insert(i+1,m)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): all 8 (permission to appeal; "different
# results"; "infringing copy"; no "opposite"; reworded the holding; "not final" dated to the tracker; the court's
# finding instead of what Getty failed to show; tk hedged).
