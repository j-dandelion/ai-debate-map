# Applied 2026-12-05 (hour run): bodies for milcos mc2a1 and mc2a1a, replies that had none. Built only from facts
# in their summaries and sources already in the map. Anthropic is a party: its statements are labelled as its own.
# Do not re-run.
import json
t=json.load(open('data/threads/milcos.json')); m={x['id']:x for x in t['nodes']}
a=m['mc2a1']; b=m['mc2a1a']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that declining to buy from a vendor is an ordinary procurement choice, and that the real fight is over the further step of branding Anthropic a risk and barring military contractors from dealing with it.",
 "It says a court found little basis for that step. In August 2026 a federal judge in California called the evidence that Anthropic was a national-security risk slim, according to NPR, and found that the company's public statements were a substantial motivating factor in the designation. She also found that the Pentagon kept pursuing a deal after the designation, which she saw as inconsistent with a genuine fear of sabotage. Anthropic won four of its five claims. Anthropic, a party to the case, says its objections were about how its models would be used, not a security flaw.",
 "This shows that one court found the designation unsupported and retaliatory. It doesn't settle the question; the reply below covers an appeals court that upheld a separate designation.",
]
b['body']=[
 "This reply answers the point that a California judge found little basis for treating Anthropic as a security risk.",
 "It points to a different court. On September 25, 2026, a divided D.C. Circuit panel upheld a separate designation under a 2018 supply-chain law. The majority said the question is what Anthropic does, regardless of why it does it. It cited cases where Claude's restrictions stopped it from doing tasks government users asked for, which left the department unsure Claude would perform in an ongoing operation. It rejected Anthropic's free-speech claim, because the company was excluded for refusing a contract term the department deemed essential, not for advocating regulation. It also said it had no reason to doubt the company's good intentions. Judge Henderson dissented, saying the government read the law too broadly and that any replacement contractor would face the same choice between accepting the department's terms and being designated.",
 "This shows that courts have split, by statute and by reasoning. It doesn't settle the matter: Anthropic asked the full appeals court to rehear the case on October 13, and no ruling had been found as of late November 2026.",
]
open('data/threads/milcos.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: the holding stated about Anthropic rather than vendors in general; the free-
# speech holding named; rehearing explained; the dissent's "same choice" spelled out. None declined; the title's
# "a vendor" wording goes to leads.
