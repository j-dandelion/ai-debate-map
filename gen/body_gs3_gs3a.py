# Applied 2026-12-05 (hour run): bodies for south gs3 and gs3a, replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
t=json.load(open('data/threads/south.json')); m={x['id']:x for x in t['nodes']}
a=m['gs3']; b=m['gs3a']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that AI helps poorer countries leapfrog, since AI tools reach anyone with a phone and Microsoft's own usage data shows people in the Global South using AI more for education and learning than people in the North.",
 "It says access doesn't answer consent: tools can reach people while being built from their community's data without its say. Its example comes from New Zealand, as reported by Context. When OpenAI released its Whisper speech model with Māori among its languages, Māori groups objected that their language had been used without their say, and a Māori ethicist compared data to land and natural resources. The case isn't from a poor country, but it shows a problem the leapfrogging claim leaves out.",
 "This shows that reaching people and asking them are separate questions. It doesn't show how widespread the problem is, and it rests on one case. The reply below argues for building AI on the community's own terms.",
]
b['body']=[
 "This reply answers the point that AI can be built from a community's data without its say, as Māori groups objected when OpenAI's Whisper model included their language.",
 "It says the answer is ownership, not refusing AI. Te Hiku Media, a Māori broadcaster, built its own speech recognition for te reo Māori and kept the recordings under community control instead of handing them to big platforms. NVIDIA, whose chips the project used, reported an accuracy of about 92% in a company blog post, and MIT Technology Review covered the project in 2022. On this view, a community can get the benefits of AI and keep its data.",
 "This shows that community-owned AI can work at small scale. It doesn't show that it can hold up when large labs can still scrape the same language freely; that depends on laws or norms the reply doesn't supply.",
]
open('data/threads/south.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: Microsoft's and NVIDIA's own figures labelled as theirs. None declined.
