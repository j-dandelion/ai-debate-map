# Applied 2026-12-05 (hour run): first bodies for openings forced fo0, kids kd0 and open op0, from the Pew pages and
# the CSA research note read on Dec 5. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
F={k:load(f'data/threads/{k}.json') for k in ('forced','kids','open')}
fo=F['forced'][1]['fo0']; kd=F['kids'][1]['kd0']; op=F['open'][1]['op0']
for n in (fo,kd,op): assert not n.get('body')
fo['body']=[
 "This opening argues that AI is being put in front of people who never asked for it. It says assistants now sit in search engines, office software and customer service, often switched on by default, so that using them is less a choice than a setting someone else picked.",
 "Its evidence is how Americans say they feel. In a Pew Research Center survey of 5,023 US adults in June 2025, 61% said they want more control over how AI is used in their lives, up 6 points from 2024, and only 17% were comfortable with the control they have. Half said they were more concerned than excited about AI in daily life, up from 37% in 2021. Yet 73% said they would let AI help at least a little with day-to-day tasks.",
 "This shows a wide wish for more say over AI, alongside a willingness to let it help with everyday tasks. It doesn't show how many people use AI features only because they are on by default. The replies below take up use figures, support bots, and automated bans.",
]
kd['body']=[
 "This question asks whether children and teenagers should use AI. It starts from the fact that many already do, and fewer parents than teens say so.",
 "In a Pew Research Center survey of 1,458 US teens aged 13 to 17 and their parents, in fall 2025, 64% of teens said they use chatbots, while only 51% of parents thought their teen did. Teens most often used them to search for information (57%) and for help with schoolwork (54%); 12% used them for emotional support or advice. Most parents were fine with information search, but only 18% accepted chatbots for emotional support, the one use most parents rejected. Among teens with a negative outlook on AI, the top worry was relying on it too much and losing critical thinking or creativity.",
 "The figures show that use is already common. The replies below take up companion chatbots and whether early use builds skills or stunts them.",
]
op['body']=[
 "This question asks whether the most capable AI models should be released with open weights, the learned settings anyone can download, run and modify. It came to a head in mid-2026.",
 "On July 24, 2026, more than 270 companies and organizations, including Microsoft, Google, Amazon, Meta, OpenAI and NVIDIA, published an open letter arguing that open weights are essential to American AI leadership and that depending on a few closed vendors is itself a risk. Anthropic did not sign. Three days later its CEO, Dario Amodei, wrote that Anthropic doesn't favor banning open-weight models, but that the weights of the most capable models can't be withdrawn once released, a risk he tied mainly to misuse by authoritarian governments, especially China's, and also to cyberattacks and bioweapons.",
 "A Cloud Security Alliance research note called it an evidence-poor dispute between two credible positions, over which failure is more dangerous. The replies below take up stripped safeguards and concentrated power.",
]
for k,(t,m) in F.items(): open(f'data/threads/{k}.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in n['body']) for n in (fo,kd,op)])

# Reviewer fixes (Haiku, 2026-12-05): default-on framed as the opening's claim, 'help with everyday tasks', parent gap wording, 'negative outlook', no presumed answer for kids, dropped the business-motive line, named China as the main concern. Declined: 'open letter' (the CSA note calls it that).
