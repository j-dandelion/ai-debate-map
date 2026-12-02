# Applied Dec 1, 2026 (watch-list sweep: CCW review conference). Do not re-run.
import json
f='data/threads/military.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
m=D['ml0']
m['x']="AI weapons that choose and attack targets on their own take human judgment out of killing. The UN General Assembly voted 164 to 6 in December 2025 to address them, but a November 2026 review conference agreed only to keep working toward rules through 2028, without starting treaty talks."
m['body']=[
 "The argument draws a moral line: a decision to kill should rest with a person who can weigh the situation and answer for it. A weapon that picks and attacks its own targets removes that person from the decision.",
 "Governments have backed action on paper. The UN General Assembly passed resolution 80/57 on December 1, 2025 by 164 votes to 6, with 7 abstentions. In September 2026, an expert group under the Convention on Certain Conventional Weapons (CCW), the treaty that already restricts weapons such as blinding lasers and some landmines, agreed on a set of elements for a possible instrument.",
 "Turning that into a treaty has stalled. The CCW decides by consensus, so a few states can hold an outcome back. Its review conference in November 2026 didn't open negotiations. It told the expert group to \"elaborate, by consensus, an instrument, without prejudging its nature\" over 2027 and 2028, and to recommend then whether it should be binding. The campaign group Mines Action Canada says more than 95 states spoke in favor of negotiating a treaty and were overruled.",
 "The move claims that a person should make the final decision to kill, and that support for rules saying so is wide. It doesn't settle what a country should do while others keep building these weapons, which is the point of the reply about a country under attack.",
]
m['src']=['laws_un','ccw_apils','ccw_mac']
m['checked']='2026-12'
b=D['ml2']['body']
b[0]="This reply answers the claim that machines must never decide to kill. The parent says AI weapons that choose and attack targets on their own take human judgment out of killing, that the UN General Assembly voted 164 to 6 in December 2025 to address them, and that a November 2026 review conference agreed only to keep working toward rules through 2028."
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
S=json.load(open('data/sources.json'))
S['ccw_apils']={'title':'APILS: CCW Seventh Review Conference: a new mandate on autonomous weapons, but no review (Nov 2026)','url':'https://apils.org/2026/11/21/ccw-seventh-review-conference-a-new-mandate-on-autonomous-weapons-but-no-review/'}
S['ccw_mac']={'title':'Mines Action Canada (campaign group): Governments fail to address risks of autonomous weapons (Nov 2026)','url':'https://www.minesactioncanada.org/ccwrevcon'}
open('data/sources.json','w').write(json.dumps(S,indent=1,ensure_ascii=False)+'\n')
