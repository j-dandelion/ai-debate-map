# Applied 2026-12-05 (hour run): bodies for never n2a1a and trust tr2a1a, replies that had none. Built only from
# facts in their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/never.json'); t2,m2=load('data/threads/trust.json')
a=m1['n2a1a']; b=m2['tr2a1a']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that much of modern life has tainted origins, from medicine built partly on unethical experiments to land taken by force. People usually respond to such wrongs with acknowledgment, compensation and better rules, not by refusing the benefits forever.",
 "It says the comparison breaks down because the harm isn't over. Unlike those past cases, it says, the scraping of creators' work is still going on: in its account, most creators haven't been paid and companies are still collecting more data. It points to the Copyright Alliance's tracking of AI copyright lawsuits as a sign that the dispute is live. On this view, 'never' is easier to justify against a harm that is still happening than against one in the past.",
 "This shows why the tainted-origins comparison doesn't fully fit. It doesn't show that refusal is the right response; the wrong could also be met with consent and payment from now on, and some repair, such as the $1.5 billion book settlement, is already under way.",
]
b['body']=[
 "This reply answers the point that the fix for made-up answers is known, since OpenAI's own researchers found a model trained to admit uncertainty declined 52% of the questions on one hard quiz instead of guessing.",
 "It says better test results haven't yet carried over to real use. On a 2026 benchmark of hard real-world questions, reported by The Decoder, the best setup tested, Anthropic's Claude Opus 4.5 with web search, still got about 30% wrong, and about 60% without search. Court filings with invented citations kept appearing into 2026, according to the UIC Law Library's tracking of sanctions.",
 "This shows that confident errors remain common even in the best systems tested. It doesn't show that the training fix fails, only that it hasn't closed the gap yet; checking may also improve sooner for facts that can be looked up than for judgment calls with nothing to check against.",
]
open('data/threads/never.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/trust.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: unsourced present-day claims attributed to the reply; "kept rising" softened to
# what the UIC title supports; the 52% tied to one quiz; OpenAI's figure labelled as its own; a long sentence split.
# Declined: dropping the $1.5 billion settlement (it is sourced in the map, in inevit in1a1a1's NPR-cited move).
