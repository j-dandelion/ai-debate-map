# Applied 2026-12-02: body for connect h2a with 2026 evidence (Stanford Aug 2026; 12-month longitudinal study;
# UBC 2026; MIT 2024 survey as counterpoint). Search excerpts only. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['stanford_companions26']={'title':'Stanford Report: AI companions may worsen loneliness for vulnerable users (Aug 2026)','url':'https://news.stanford.edu/stories/2026/08/ai-companions-chatbots-loneliness-research'}
S['psypost_longit26']={'title':'PsyPost: Turning to chatbots when lonely may exacerbate feelings of loneliness (May 4, 2026; 12-month longitudinal survey)','url':'https://www.psypost.org/turning-to-chatbots-when-lonely-may-exacerbate-feelings-of-loneliness-study-finds/'}
S['ggsc_ubc26']={'title':'Greater Good (UC Berkeley): Can chatbots really relieve loneliness? (2026; on a UBC study of 275 first-year students)','url':'https://greatergood.berkeley.edu/article/item/can_chatbots_really_relieve_loneliness'}
S['mit_companion_survey']={'title':'Liu et al., MIT Media Lab: Chatbot companionship, usage patterns and loneliness in active users (survey of 404, arXiv)','url':'https://arxiv.org/html/2410.21596v3'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/connect.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['h2a']
n['body']=[
"This reply answers the claim that for most people chatbots supplement friendships rather than replace them. It says the worry is the heaviest users: in a four-week study of nearly 1,000 people by MIT and OpenAI, heavier daily use went with more loneliness and dependence, though the authors call that a link, not proof of cause.",
"Studies from 2026 lean the same way. Stanford researchers surveyed 1,131 Character.AI users, 244 of whom shared full chat logs, and found that people with small offline social circles felt lonelier after turning to the chatbots for emotional support. A 12-month survey study found loneliness led people to use chatbots socially, and that more use was then followed by more emotional isolation. In a University of British Columbia study of 275 first-year students, only those who texted a random fellow student for two weeks became less lonely; those texting a chatbot built to act as an ideal friend didn't.",
"An earlier MIT survey of 404 regular companion-chatbot users found use alone didn't predict loneliness; outcomes depended on the person, and some users gained social confidence.",
"The reply shows heavy use and loneliness travel together for vulnerable users. It doesn't settle which causes which.",
]
n['src']=['mit_affect','cs_companions','stanford_companions26','psypost_longit26','ggsc_ubc26','mit_companion_survey']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 5 in substance (MIT survey dated 2024 from its arXiv number).
