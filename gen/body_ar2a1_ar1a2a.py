# Applied 2026-12-05 (hour run): bodies for aiart ar2a1 and ar1a2a, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
t=json.load(open('data/threads/aiart.json')); m={x['id']:x for x in t['nodes']}
a=m['ar2a1']; b=m['ar1a2a']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the suggestion to fix how AI is trained rather than reject the art form, since models trained only on licensed or opted-in work already exist.",
 "It looks at what licensing pays in practice. Adobe's own FAQ for Adobe Stock contributors says the company pays a yearly bonus for training its Firefly AI image model, but at its own discretion. Adobe publishes no amounts and makes no promise of future payments, and contributors can't opt their stock content out of training. On this view, a licensed model can still leave artists with little say over whether, or how much, they are paid.",
 "This shows that one prominent licensed model sets its terms on its own. It doesn't show that every licensing deal works this way; the reply below points to one that shares revenue every year.",
]
b['body']=[
 "This reply answers the point that credit in the arts follows responsibility for the whole, the way a film director is credited without acting in every scene.",
 "It says the comparison breaks down on consent and pay. On a film, the composer, the actors and the effects artists are usually named, hired and paid for their part. Artists whose work was used to train image models have said they were never asked or paid, and some have sued, as described in a review of 2025 lawsuits by the Copyright Alliance, a group that represents rights holders. On this view, handing work to a model isn't the same as handing it to collaborators.",
 "This shows a real difference in how contributors are treated. It doesn't settle whether unpaid contribution changes who the author is, or only whether the process was fair, which is the open question.",
]
open('data/threads/aiart.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])
# Reviewer fixes applied: 3 (softened and the Copyright Alliance described), 4. Declined 1-2: the titles name the general point the move makes, with Adobe as its example.
