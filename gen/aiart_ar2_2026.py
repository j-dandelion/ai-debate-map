# Applied 2026-12-02 (2025-source sweep): ar2 gains the legal state of play in 2025-26 (UK Getty v. Stability
# ruling; US Getty suit surviving dismissal; Anthropic's authors settlement). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['getty_uk_ap']={'title':'AP via CTV News: Stability AI largely wins UK court battle against Getty Images (Nov 2025)','url':'https://www.ctvnews.ca/sci-tech/article/stability-ai-largely-wins-uk-court-battle-against-getty-images-over-copyright-and-trademark/'}
S['getty_us_bl']={'title':'Bloomberg Law: Getty’s AI copyright suit survives Stability’s bid for dismissal (Apr 24, 2026)','url':'https://news.bloomberglaw.com/ip-law/gettys-ai-copyright-suit-survives-stabilitys-bid-for-dismissal'}
S['getty_uk_fastco']={'title':'Fast Company: Stability AI and Getty Images UK court battle (Nov 2025)','url':'https://www.fastcompany.com/91435034/stability-ai-getty-images-uk-court-battle'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/aiart.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['ar2']
n['body'].insert(2,"Courts haven't settled whether that training was lawful. In November 2025, Britain's High Court rejected Getty Images' copyright claims against Stability AI, finding that its image model doesn't store or reproduce the photos it learned from; Getty won only a narrow trademark point. In the US, a judge let most of Getty's separate suit over more than 12 million photos go forward in April 2026. The reply's point is about consent and fairness, which a court loss doesn't answer.")
n['src']=n['src']+['getty_uk_ap','getty_uk_fastco','getty_us_bl']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 3.
