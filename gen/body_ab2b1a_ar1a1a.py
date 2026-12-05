# Applied 2026-12-05 (hour run): bodies for abundance ab2b1a and aiart ar1a1a, replies that had none. Built only from
# facts in their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/abundance.json'); t2,m2=load('data/threads/aiart.json')
a=m1['ab2b1a']; r=m2['ar1a1a']
for n in (a,r): assert not n.get('body')
assert a['t']=='Open models keep up, so no one owns the frontier for long'; a['t']="Open models keep up, so capability can't stay locked up for long"
assert a['x'].count('build on it, permanently.')==1; a['x']=a['x'].replace('build on it, permanently.','build on it.')
a['body']=[
 "This reply answers the point that cheap tools can still come with concentrated ownership, as when the internet made information nearly free and a few platforms came to dominate it.",
 "It says AI differs in one way. According to Epoch AI, open-weight models, whose files anyone can download, have stayed roughly four months behind the newest closed frontier models. Once a capable model is released that way, anyone can run it, adapt it and build on it. On this view, the ability to use advanced AI is harder to lock up than internet audiences were.",
 "This shows that capability keeps spreading beyond the companies at the frontier. It doesn't show that ownership of the frontier itself, or of the chips and platforms, is spreading too; the parent argues those are concentrating.",
]
r['body']=[
 "This reply answers the point that a director has tighter control than someone writing prompts, since the Copyright Office found that prompts alone don't give enough control over what a model produces.",
 "It says some AI-assisted work involves more than a prompt. People edit parts of an image, combine several outputs, and mix them with work made by hand. The same Copyright Office report, published in January 2025, says that a human's creative arrangement or modification of AI output can be protected by copyright, as can human-made material that appears in the work.",
 "This shows that copyright can reach AI-assisted work where a person shapes the result. It doesn't say how much shaping is enough; the law asks for some creative arrangement or modification by a person, and each case is a judgment call.",
]
open('data/threads/abundance.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/aiart.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,r)])
# Reviewer fixes applied: 1-7 (retitle and summary included). Declined 8: the take's 'minimally creative' is the long-standing legal threshold, and a take may state it.
