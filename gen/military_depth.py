# Applied Dec 1, 2026 (military depth: ml1, ml1a, ml2a). Do not re-run.
import json
f='data/threads/military.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
D['ml1']['body']=[
 "The argument is that autonomy can reduce harm. A weapon that stays on course when its radio link is jammed is less likely to miss and hit something nearby, so a ban on autonomy could leave armies with less accurate weapons.",
 "The evidence comes from Ukraine. A CSIS report by Kateryna Bondar (2025) says front-line operators put the success rate of cheap first-person-view (FPV) drone missions at 10% to 15%, and 30% to 50% for skilled pilots. With autonomous navigation, interviewees put it at about 70% to 80%, roughly three to four times more likely to succeed. In the cases the report describes, the operator confirms the target and locks on, and the onboard system flies the final approach, even if jamming cuts the link. One maker's autonomy module costs about $50 to $100.",
 "The figures come from interviews with Ukrainian officers, operators and manufacturers, not from independent tests, and the report doesn't say how success was measured. The report also says fully autonomous warfare isn't yet on the battlefield.",
 "The move claims the accuracy gain is real and that a blanket ban would give it up. It doesn't show that hitting the chosen target more often means fewer civilians harmed. The reply below argues that hitting precisely and choosing the right target are different things.",
]
D['ml1']['checked']='2026-12'
m=D['ml1a']
m['x']="A machine can hit its target precisely and still hit the wrong target. A figure in Ukraine's defense industry has claimed that fully autonomous drones have already killed soldiers, and Ukraine is still drafting a policy for such weapons."
m['body']=[
 "The argument separates two questions: how accurately a weapon hits, and whether it chose the right thing to hit. Precision only helps if the target is lawful. A system that mistakes a civilian car for a military one will hit the car precisely.",
 "UNITED24 Media reported in August 2026 that a senior figure in Ukraine's defense industry claimed AI-controlled quadcopters, programmed before launch and with no link to an operator, had killed soldiers near Bakhmut about two years earlier. The article says such accounts are the only evidence of a strike like this, and it doesn't verify them.",
 "The rules are unsettled. The same article says the defense ministry's rules require a person to verify targets at the final stage, but also that Ukraine has no official framework for AI-driven autonomous weapons, and an official says one is being drafted. Researchers quoted there doubt that human sign-off means much under pressure: Andrew Hoskins (University of Edinburgh) argues operators defer to the machine, and Mariarosaria Taddeo (Oxford) warns of a \"responsibility gap\" when no one clearly answers for a strike.",
 "The move claims that precision doesn't settle the moral question. It cites no figures showing that autonomous systems misidentify targets more often than people do.",
]
m['checked']='2026-12'
D['ml2a']['body']=[
 "The reply turns the urgency argument around. If each side automates because the other does, no country can safely stop on its own, and that is the situation shared rules are meant to solve. The move points to the treaties on landmines and chemical weapons as earlier cases of the same logic.",
 "Support for rules is real. In September 2026, Human Rights Watch counted 76 states calling for negotiations, 70 of them parties to the Convention on Certain Conventional Weapons (CCW), the treaty under which the talks take place. The International Committee of the Red Cross, quoted by UNITED24 Media, wants a binding treaty that bans especially unpredictable systems and regulates the rest, without banning all autonomy.",
 "The move claims a treaty is the answer to the arms-race pressure, not a casualty of it. It doesn't show that states at war would accept or keep such rules. In November 2026 the CCW's review conference agreed only to keep working on an instrument through 2028, without deciding whether it will be binding.",
]
D['ml2a']['src']=['laws_hrw','ukraine_u24','ccw_apils']
D['ml2a']['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
