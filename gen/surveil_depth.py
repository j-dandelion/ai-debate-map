# Applied Dec 1, 2026 (surveil depth: sv0 body and update, sv2a sourced with body). Do not re-run.
import json
f='data/threads/surveil.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
s=D['sv0']
s['x']="Police in the US have made at least 15 documented wrongful arrests after acting on bad facial-recognition matches, mostly of Black people. In England, vans that scan crowds for wanted faces are set to grow from 10 to 50."
s['body']=[
 "The argument is that AI makes watching and identifying people cheap enough to do at scale, and that both the errors and the power land on ordinary people. Two uses matter most: matching a photo of a suspect against a database of faces, and live systems that scan everyone who walks past a camera.",
 "Matching errors already have names attached. By June 2026 the ACLU counted at least 15 people in the US wrongfully arrested after a bad facial-recognition match, and in September 2026 the Policing Project, a legal research group, said it knew of 16. Most of the known cases involve Black people. Angela Lipps, a Tennessee grandmother, was arrested at gunpoint in July 2025 over bank thefts in North Dakota, a state her lawsuit says she had no connection to. She spent months in jail before prosecutors dropped all charges that December.",
 "Crowd scanning is spreading too. South Wales Police scanned about 820,000 faces in one year, and in January 2026 the Home Office said live facial-recognition vans would grow from 10 to 50, with £26 million for a national system. Members of Parliament have never voted specifically to authorize the practice; the government is consulting on a legal framework.",
 "The move claims the tools already cause documented harm and are spreading faster than the rules that govern them. It doesn't give an overall error rate. The replies argue that the tools also catch wanted people and that the wrongful arrests come from how police use them.",
]
s['src']=['frt_aclu','frt_detroit','frt_reason','frt_lipps','lfr_cw','lfr_digi']
s['checked']='2026-12'
a=D['sv2a']
a['x']="Policies only work if officers follow them. A Washington Post review found that 15 of 23 police departments with detailed records had arrested people on a facial-recognition match with no other evidence. Some cities have banned the tools outright."
a['body']=[
 "The reply accepts that the wrongful arrests came from police practice but doubts that rules fix it. Rules depend on officers following them under pressure to close cases, and a match from software can feel like proof.",
 "A Washington Post investigation published in January 2025 found 75 US police departments using facial recognition. Of the 23 that gave detailed records, 15 departments in 12 states had arrested people identified through a match with no independent evidence tying them to the crime. Many departments bar arrests on a match alone, the Post found, but officers made them anyway. Biometric Update, a trade publication, read the same findings as a problem with police more than with the software.",
 "The usual safeguard can also fail. The ACLU argues that a false match will tend to look like the real suspect, so a photo lineup that follows it can mislead witnesses. That is the combination Detroit's settlement banned. Some cities have gone further: San Francisco banned government use of facial recognition in 2019, and Boston and Portland later passed similar restrictions.",
 "The move claims that policies alone haven't prevented these arrests. It doesn't show that a binding, enforced rule like Detroit's has failed.",
]
a['src']=['frt_wapo_fortune','frt_wapo_bu','frt_dillon','frt_bans']
a['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
S=json.load(open('data/sources.json'))
S.update({
 'frt_reason':{'title':'Reason: He spent over 80 days in jail after Florida cops arrested him on faulty facial recognition (Jun 2026)','url':'https://reason.com/2026/06/30/he-spent-over-80-days-in-jail-after-florida-cops-arrested-him-on-faulty-facial-recognition/'},
 'frt_lipps':{'title':'Fox News: Grandmother sues over alleged AI facial recognition error (Sep 2026)','url':'https://www.foxnews.com/us/grandmother-sues-alleged-ai-facial-recognition-error-led-months-jail-experts-sound-alarm'},
 'lfr_cw':{'title':'Computer Weekly: Home Office announces sweeping police technology plans (Jan 2026)','url':'https://www.computerweekly.com/news/366638196/Home-Office-announces-sweeping-police-technology-plans'},
 'lfr_digi':{'title':"diginomica: UK's facial recognition rollout and its legal foundations (Aug 2025)",'url':'https://diginomica.com/uks-facial-recognition-rollout-represents-unprecedented-surveillance-expansion-questionable-legal'},
 'frt_wapo_fortune':{'title':'Fortune: Police continue to use facial recognition despite false arrests (on the Washington Post investigation, Jan 2025)','url':'https://fortune.com/2025/01/16/police-continue-to-use-facial-recognition-software-despite-evidence-of-racial-bias-and-false-arrests'},
 'frt_wapo_bu':{'title':'Biometric Update: Problem with police use of facial recognition isn\'t with the biometrics (Jan 2025)','url':'https://www.biometricupdate.com/202501/problem-with-police-use-of-facial-recognition-isnt-with-the-biometrics'},
 'frt_dillon':{'title':'ACLU: Dillon v. City of Jacksonville Beach (case page, Jun 2026)','url':'https://www.aclu.org/cases/dillon-v-city-of-jacksonville-beach'},
 'frt_bans':{'title':'Rutgers Policy Lab: Slowing down artificial intelligence in policing (Apr 2026)','url':'https://policylab.rutgers.edu/?p=10867'},
})
open('data/sources.json','w').write(json.dumps(S,indent=1,ensure_ascii=False)+'\n')

# Reviewer fixes applied afterwards in place (see commit message); this script reflects the first draft only.
