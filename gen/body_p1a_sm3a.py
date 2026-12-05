# Applied 2026-12-05 (hour run): bodies for privacy p1a and sameness sm3a, strong replies that had none. Built
# only from facts in their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/privacy.json'); t2,m2=load('data/threads/sameness.json')
a=m1['p1a']; b=m2['sm3a']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that people can opt out of having their chats used for training, and that business and developer data is excluded anyway, as Anthropic's 2025 terms update set out.",
 "It makes two points. The first is about defaults: when sharing is switched on unless someone turns it off, people tend to leave it on, so an opt-out setting leaves many users' data in training. TechCrunch's coverage of the 2025 change framed it as a choice users now had to make: opt out or share. The second is that a setting can't override a court. In the New York Times lawsuit against OpenAI, a court order required the company to keep ChatGPT logs it would otherwise have deleted.",
 "This shows that an opt-out gives users less control than it appears to. It doesn't show that any company misused the data it kept, and whether an opt-out counts as real consent is the open question.",
]
b['body']=[
 "This reply answers the point that AI output competes with human work for attention, since more than half of the new tracks uploaded to Deezer each day are fully AI-generated, according to Deezer's July 2026 figures.",
 "It says listeners mostly ignore those tracks. According to Deezer's own April 2026 figures, AI tracks drew only 1% to 3% of plays, and up to 85% of their plays were found to be fake and removed from royalty payments. On this view, uploads measure supply, not attention, and the attention is still going to human-made music.",
 "This shows that, on one platform, audiences are not choosing AI music in large numbers. It doesn't show that the flood is harmless: fake plays still have to be caught, and the figures come from Deezer itself.",
]
open('data/threads/privacy.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/sameness.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: "most" softened in the body; Deezer figures dated; uncited "crowd search
# results" and "outside audit" dropped; p1a and sm3a retitled to what they show (parent bodies and the forced.json
# link note updated).
# Declined: changing the NYT v. OpenAI sentence (a May 2025 order did require OpenAI to preserve ChatGPT output logs
# that would otherwise be deleted), splitting p1a, and lowering p1a and sm3a to solid; the p1a why's uncited
# "defaults are well studied" goes to leads.
import re
for fn,i,o,n in [('privacy','p1a',"Defaults decide what most people do","Defaults steer what most people do"),('sameness','sm3a',"Listeners mostly ignore it","On Deezer, listeners mostly ignore it")]:
    t=json.load(open('data/threads/%s.json'%fn)); m={x['id']:x for x in t['nodes']}
    assert m[i]['t']==o; m[i]['t']=n
    open('data/threads/%s.json'%fn,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
for fn,o,n in [('privacy',"The reply below says defaults decide what most people do.","The reply below says defaults steer what most people do."),
               ('sameness',"The reply below says listeners mostly ignore it.","The reply below says that, on Deezer, listeners mostly ignore it."),
               ('forced',"“Defaults decide what most people do”","“Defaults steer what most people do”")]:
    p='data/threads/%s.json'%fn; s=open(p).read(); assert s.count(o)==1,o; open(p,'w').write(s.replace(o,n))
