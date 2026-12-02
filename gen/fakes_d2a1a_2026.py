# Applied Dec 2, 2026 (2025-source sweep: fakes d2a1a gets the May 2026 start of TAKE IT DOWN platform duties and FTC enforcement). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['ftc_tida26']={'title':'FTC: FTC begins enforcing the TAKE IT DOWN Act (May 2026)','url':'https://www.ftc.gov/news-events/news/press-releases/2026/05/ftc-begins-enforcing-take-it-down-act'}
S['orrick_tida26']={'title':'Orrick: Take It Down Act enforcement in full swing (June 2026)','url':'https://www.orrick.com/fr-FR/Insights/2026/06/Nonconsensual-Intimate-Images-Online-Take-It-Down-Act-Enforcement-In-Full-Swing'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/fakes.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['d2a1a']
n['x']="The 2025 TAKE IT DOWN Act made publishing nonconsensual intimate images, including AI-made ones, a federal crime. Since May 19, 2026, platforms must remove them within 48 hours of a valid request, and the FTC is enforcing it. Targeting abusers and platforms doesn't require banning image models."
n['body']=[
 "This reply answers the claim that downloadable image models make any one company's safeguards optional, since the least careful developer sets the bar. It says the answer is to go after the abuse itself, whoever made the tool.",
 "The law now does that in two ways. Signed in May 2025, the TAKE IT DOWN Act made publishing nonconsensual intimate images, including AI-made deepfakes, a federal crime. Its second part took effect on May 19, 2026: covered platforms must offer a clear way to request removal, take the images and known identical copies down within 48 hours of a valid request, and face FTC civil penalties of up to $53,088 per violation. The FTC sent reminder letters to at least 15 major platforms beforehand and opened TakeItDown.ftc.gov to collect complaints about platforms that fail to act.",
 "The move claims that rules aimed at abusers and platforms can work without banning models. It doesn't show how well takedowns work in practice, or whether the law reaches images shared through private channels or sites outside the US.",
]
n['src']=['takeitdown','ftc_tida26','orrick_tida26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 6 of 7 (penalty as "may face",
# "platform duties" instead of "second part", 48-hour clause and letters reworded with the May 11 date,
# unsourced limits labeled as the sources' silence, the critic's anonymous-user point acknowledged).
# Kept the Orrick URL seen in search results.
