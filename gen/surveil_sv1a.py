# Applied Dec 1, 2026 (surveil depth: sv1a body). Do not re-run.
import json
f='data/threads/surveil.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
D['sv1a']['body']=[
 "The reply grants that live facial recognition can catch wanted people, and argues that success doesn't settle the question. A camera that checks every face against a watchlist screens everyone who walks past, and the same system could track where anyone goes. On this view the harm comes from the capability itself, whoever controls it and however accurate it is.",
 "Critics in Britain make this case. Big Brother Watch, a civil-liberties group, says live recognition turns every passer-by into \"a walking barcode\". Shami Chakrabarti, a Labour peer and former director of the rights group Liberty, says police use has been largely unregulated. Police leads answer that it has found thousands of wanted offenders, and the policing minister cited 580 arrests by London's Metropolitan Police in a year.",
 "The European Union has written a version of this line into law. Since February 2, 2025, its AI Act has banned police use of real-time face recognition in public places, with three exceptions: searching for specific victims or missing people, stopping an imminent threat, and finding suspects of serious crimes. Even those uses need a national law allowing them and approval from a judge or independent authority each time.",
 "The move claims that identifying everyone in public is a harm in itself, apart from accuracy. It's a claim about values, so error rates can't settle it either way.",
]
D['sv1a']['src']=['lfr_ind','eu_rbi_fpf','eu_rbi_bnetza']
D['sv1a']['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
S=json.load(open('data/sources.json'))
S['lfr_ind']={'title':"The Independent via inkl: Rollout of live facial recognition vans treats us all as a 'nation of suspects', say critics",'url':'https://www.inkl.com/news/rollout-of-live-facial-recognition-vans-treats-us-all-as-a-nation-of-suspects-say-critics'}
S['eu_rbi_fpf']={'title':'Future of Privacy Forum: Red lines under the EU AI Act, real-time remote biometric identification (Apr 2026)','url':'https://fpf.org/blog/red-lines-under-the-eu-ai-act-restricting-real-time-remote-biometric-identification-systems-for-law-enforcement-purposes/'}
S['eu_rbi_bnetza']={'title':'Bundesnetzagentur: AI Act prohibited practices','url':'https://bundesnetzagentur.de/EN/Areas/Digitalisation/AI/08_ProhibitedPractices/start.html'}
open('data/sources.json','w').write(json.dumps(S,indent=1,ensure_ascii=False)+'\n')

# Reviewer fixes applied afterwards in place (see commit message).
