import json
S=json.load(open('data/sources.json'))
S["eu_ai_first_rules"]={"title":"European Commission: First rules of the AI Act are now applicable (Feb 2025)","url":"https://digital-strategy.ec.europa.eu/en/news/first-rules-artificial-intelligence-act-are-now-applicable"}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False)
f='data/threads/inevit.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
a=D['in1a1a']
a['x']="Just 10.0% of US wage and salary workers belonged to a union in 2025, and 5.9% in the private sector. A strike works when a group can stop production, and most people who refuse AI at work or school can't."
cx,tk,kind=a.pop('cx'),a.pop('tk'),a.pop('kind'); a['n']=['in1a1a1']
t['nodes'].append({"id":"in1a1a1","w":"c","s":2,"t":"Courts and legislatures are levers too","x":"A judge approved a $1.5 billion settlement over pirated books in Anthropic's training data in July 2026, and the EU has banned a defined list of AI uses since February 2025. Neither needed a union. Collective action also runs through lawsuits, professional bodies and votes.","src":["bartz","eu_ai_first_rules"],"n":[],"cx":"Whether most people can reach a lever, or only the organized and well-funded.","tk":"The writers' deal shows organized action can win concrete terms, and lawsuits and laws show there are other routes. Whether most workers can reach any of them, given that union membership is low and litigation is costly, is the open part.","kind":"facts","checked":"2026-11"})
json.dump(t,open(f,'w'),indent=1,ensure_ascii=False)
