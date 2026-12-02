# Applied 2026-12-02: body for art a2a (UBC 2023 study; Grassini & Koivisto, Scientific Reports 2024).
# Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['grassini_bias']={'title':'Grassini and Koivisto: Understanding how personality traits, experiences, and attitudes shape negative bias toward AI-generated artworks (Scientific Reports, 2024)','url':'https://pmc.ncbi.nlm.nih.gov/articles/PMC10876601'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/art.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['a2a']
n['body']=[
"This reply answers the claim that AI opens creativity up to everyone, letting people who can't draw or can't pay an illustrator make things. It says getting a finished image isn't the same as creating one: many artists say the value lies in the making, and a tool trained on skilled people's unpaid work moves value from them to everyone else.",
"Studies of audiences suggest the making matters to viewers too. In experiments by researchers at the University of British Columbia, published in 2023, people preferred artworks they were told a human had made, even when the labels were assigned at random, and the bias was stronger among those who see creativity as uniquely human. A 2024 study in Scientific Reports also found a negative bias toward works believed to be AI-made, and that personal traits such as openness to experience shaped how strong it was.",
"Those studies measure how people value art, not whether using AI is creative. Someone who directs a tool toward an idea of their own may still see that as making something.",
"The reply shows the value of art isn't only in the result. It doesn't show that people who use AI aren't creating, or settle the question of pay for the artists whose work trained it.",
]
n['src']=['ubc_art','grassini_bias']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 4.
