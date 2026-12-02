# Applied Dec 2, 2026 (2025-source sweep: health hl2 gets 2026 APA survey; hl2a sourced with KFF and APA 2026). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['apa_chatbots26']={'title':'American Psychological Association: Psychologists say patients are turning to chatbots (2026 Chatbots and Mental Health Survey, June 2026)','url':'https://www.apa.org/news/press/releases/2026/06/patients-chatbots-mental-health'}
S['kff_aihealth26']={'title':'KFF: Poll finds 1 in 3 adults turning to AI chatbots for health information (Mar 2026)','url':'https://www.kff.org/health-information-trust/poll-1-in-3-adults-are-turning-to-ai-chatbots-for-health-information-equaling-the-share-who-use-social-media-for-health/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/health.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['hl2']
n['body'].insert(2,"A 2026 survey by the American Psychological Association adds what therapists are seeing. Of 1,242 psychologists who answered in April, 36% of those whose patients had ongoing chatbot conversations said patients were becoming dependent on a chatbot and 15% said patients were developing distorted thinking or delusions; 89% said chatbots may inadvertently encourage self-harm. The association says AI is not a safe or effective replacement for a qualified provider.")
n['src']=['illinois','apa_chatbots26']; n['checked']='2026-12'
n=D['hl2a']
n['x']="With long waitlists and high costs, some people find chatbots helpful between sessions or in place of them. In a 2026 KFF poll, uninsured adults were twice as likely as insured ones to use AI for mental health information. Bans don't create more therapists."
n['body']=[
 "This reply answers the claim that mental-health chatbots can do harm, with Illinois's 2025 ban on AI therapy as its example. It says the people turning to chatbots often have nowhere else to go.",
 "A KFF poll in February and March 2026 found that 16% of US adults had used AI chatbots for mental health information in the past year, including 28% of adults under 30 and 30% of uninsured adults, against 14% of insured ones. Among people who used AI for health, 19% gave being unable to afford a professional as a major reason, rising to 32% among those earning under $40,000.",
 "Therapists see some of this too. In the American Psychological Association's 2026 survey, 68% of psychologists whose patients had ongoing chatbot conversations said patients felt supported or validated, and 40% of all respondents were optimistic chatbots could help when no professional is available.",
 "The move claims that bans leave a real need unmet. It doesn't show chatbots are safe: most KFF respondents who asked about mental health didn't follow up with a professional, and the same APA survey reports dependency and distorted thinking.",
]
n['src']=['kff_aihealth26','apa_chatbots26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
for i in ['hl2','hl2a']: print(i,sum(len(p.split()) for p in D[i]['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 7 (harm figures without an
# unstated subgroup base, APA's "few reported unhealthy use" added for balance, near-copies reworded, exact
# 30%/14%, "some people ... few other options", poll dates, 68% base per APA's report page). Kept "major
# reason", which is KFF's wording.
