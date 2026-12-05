# Applied 2026-12-05 (hour run): bodies for ethical et2a and faith fa3a1a, replies that had none. Built only from facts
# in their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/ethical.json'); t2,m2=load('data/threads/faith.json')
e=m1['et2a']; f=m2['fa3a1a']
for n in (e,f): assert not n.get('body')
assert e['t']=='Many products are already moving that way'; e['t']='Parts of the checklist are becoming standard'
e['body']=[
 "This reply answers a checklist for an ethical enough AI product: clear labeling, opt-in use of people's data, independent safety testing, protections for minors, and liability for foreseeable harm.",
 "It says much of that list is becoming a baseline rather than something to demand of each product. Some US states have passed laws requiring chatbots to disclose that they aren't human and to protect minors, as Bloomberg Government reported in February 2026. The EU's AI Act requires some AI-generated content to be labeled. Some companies publish the results of their own safety tests.",
 "This shows that parts of the checklist are moving into law and common practice. It doesn't show that the rest is: independent testing and liability for harm are not yet standard, and company-published test results are self-reported.",
]
f['body']=[
 "This reply answers the idea that if AI shrinks paid work, income and security can be provided another way, citing Finland's basic-income trial, where recipients were more satisfied with their lives.",
 "Its evidence is a large US study of cash with no strings attached, run by OpenResearch and issued as a National Bureau of Economic Research working paper in 2024. Recipients got $1,000 a month. Their wellbeing rose in the first year, but then fell back to the level of a comparison group. On this view, money helps for a while but doesn't replace what work provides, such as structure and a sense of purpose.",
 "This shows that cash alone did not keep wellbeing up in one large study. It doesn't show what would, and it leaves open whether structure and status can be rebuilt in other ways.",
]
open('data/threads/ethical.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/faith.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (e,f)])
# Reviewer fixes applied: 1 (retitle), 2 (laws passed), 5-7. Declined 3-4: the EU labeling duties apply from August 2026 and company test publication is already labeled self-reported; declined 8, which read the c-side body as belonging to the d-side parent.
