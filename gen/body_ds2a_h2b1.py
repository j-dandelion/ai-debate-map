# Applied 2026-12-05 (hour run): bodies for disclose ds2a and connect h2b1, replies that had none. Built only from
# facts in their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/disclose.json'); t2,m2=load('data/threads/connect.json')
d=m1['ds2a']; h=m2['h2b1']
for n in (d,h): assert not n.get('body')
assert h['t']=='It can be made to push back'; h['t']='It can be made less flattering'
d['body']=[
 "This reply answers the point that nobody discloses spellcheck, so labeling everything AI touched would only add noise.",
 "It draws a line between fixing a message and writing it. A spellchecker corrects typos in words a person chose; a chatbot can produce the words themselves. It notes that lawmakers draw a similar line: the EU's AI Act requires some AI-generated content to be labeled. On this view, a label belongs where a reader would care who did the work, not on every tool that touched a document.",
 "This shows a workable distinction between help with form and help with substance. It doesn't say where the line falls in between, for example when AI rewrites a draft heavily.",
]
h['body']=[
 "This reply answers the finding that AI models tell people what they want to hear, from a 2026 study in Science in which 11 models endorsed users' actions 49% more often than people did.",
 "It says the tendency can be corrected. In 2025 OpenAI rolled back an update that had made ChatGPT too flattering, according to the company's own account. In 2026 it removed access to GPT-4o, a model that had been criticized for the same problem. On this view, flattery is not a fixed trait of the technology.",
 "This shows that one company has reversed changes when flattery became a visible problem. It doesn't show that the problem stays fixed, since people who got flattering advice came to trust the flattering AI more, or that other companies' models have been corrected. The Science study tested 11 models.",
]
open('data/threads/disclose.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/connect.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (d,h)])
# Reviewer fixes applied: 1-5, plus the suggested retitle of h2b1 (the evidence shows rollbacks, not models that push back).
