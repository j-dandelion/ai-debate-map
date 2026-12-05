# Applied 2026-12-05 (hour run): bodies for race rc3a1 and rc3a1a, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
t=json.load(open('data/threads/race.json')); m={x['id']:x for x in t['nodes']}
a=m['rc3a1']; b=m['rc3a1a']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that the differences between the US and China are real: Beijing requires generative AI to follow 'core socialist values', and testimony to a US commission argues that China's intelligence law obliges companies to cooperate with intelligence work, while US firms face warrants and independent courts.",
 "It grants that the systems differ and says that still isn't the argument for racing. What has to be shown is that moving first is what keeps democratic values ahead. It cites Mathew Burrows of the Stimson Center, who argued in January 2026 that the contest will be decided by trusted deployment, meaning safety testing, transparent governance and protections for workers, and that Western governments should not just copy China's approach. Read this way, what counts is trust and careful use, not speed.",
 "This shows that the values gap and the case for speed are separate claims. It doesn't show that speed doesn't matter; the reply below argues that the models that spread first set the defaults abroad.",
]
b['body']=[
 "This reply answers the point that a values gap between the US and China doesn't show that speed is what protects democracy, since trusted deployment may matter more.",
 "It says speed matters because the model that spreads widest sets the defaults. Microsoft reported in January 2026 that DeepSeek, an open-source Chinese model, was gaining popularity in Africa, helped by partnerships with firms such as Huawei, and that its strongest adoption is in China, Russia, Iran, Cuba and Belarus. These are a US company's own figures, from a firm that sells competing AI products. Supporters of the race argument add that countries tend to adopt whatever models are cheap, capable and easy to get, so their makers shape the defaults, including rules on speech and data.",
 "This shows that Chinese open models are spreading in some regions. It doesn't show that their makers' rules and values travel with them once they are in use elsewhere, which is the open question.",
]
open('data/threads/race.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: the intelligence-law point attributed to testimony; "generative AI" and
# "transparent governance" as the sources say; Microsoft's figures labelled as its own; tense and wording.
# Declined: rewording the adoption sentence (it follows the map's own summary, not a source's text).
