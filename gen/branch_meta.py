# Applied 2026-12-04 (branching run): second reply under meta m4a ("pro-AI views at least come from using it"),
# so the branch forks: m4a1 (users overrate it) and m4a2 (the heaviest users aren't the keenest). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['pew_ai_jun26']={'title':'Pew Research Center: Americans and AI 2026, chatbots, smart devices and views on impact (June 2026; survey of 5,119 US adults, Feb 2026)','url':'https://www.pewresearch.org/internet/2026/06/17/americans-and-ai-2026-chatbots-smart-devices-and-views-on-impact/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/meta.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m4a2={'id':'m4a2','w':'c','s':2,
 't':'Use is spreading, and skepticism with it',
 'x':"About half of US adults now use chatbots, yet in a February 2026 Pew survey more expected AI to harm society than help it. Adults under 30, who stand out for their use, were the most likely to expect harm.",
 'src':['pew_ai_jun26'],'checked':'2026-12',
 'body':[
 "This reply answers the claim that pro-AI views at least come from using the tools, while many critics have never tried them. It says the data on who uses AI and what they think doesn't fit that picture: skepticism has stayed widespread as use has spread.",
 "Its evidence is a Pew Research Center survey of 5,119 US adults in February 2026. Use has grown fast: 49% said they use AI chatbots, up from 33% in 2024, and about a quarter use them daily. Many report benefits: 30% of adults said chatbots help their productivity and 5% that they hurt it. Yet views of AI's wider effects tilt negative: 40% expected a negative impact on society over the next 20 years and 16% a positive one, and 63% said AI is advancing too quickly. Adults under 30, the age group that stands out for using AI, were the most wary: 48% expected a negative effect on society, against 37% of those 50 and older. Pew notes that younger adults use AI more but are not more favorable toward it.",
 "This shows that using AI and being skeptical of it often go together. It compares age groups, not users with non-users directly, so it does not settle whether trying the tools changes any one person's mind. It also leaves room for the parent's narrower point that some critics speak without having used the tools."],
 'cx':'Whether familiarity with AI tends to win people over, or mainly shows them its limits.',
 'tk':'Survey data cuts against the idea that critics are mostly non-users, though it does not show that use makes people more critical.',
 'kind':'facts','n':[]}
by['m4a']['n'].append('m4a2')
i=[x['id'] for x in N].index('m4a1a'); N.insert(i+1,m4a2)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m4a2['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): 6 of 7 (title "Young adults use it most
# and worry most"; 20-year horizon in the summary; no trend claim; pace figure separated; "suggests ... can go
# together"; take matched to the parent's "many"). Not applied: changing the productivity base to users; Pew's
# text says "Three-in-ten U.S. adults say using chatbots helps how productive they are".
