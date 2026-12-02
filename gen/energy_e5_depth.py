# Applied Dec 2, 2026 (energy depth: e5, e5a). Do not re-run.
import json
f='data/threads/energy.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
D['e5']['body']=[
 "The argument separates the computing from the fuel. A data center burns little itself; the pollution comes from the plants that make its electricity and from the diesel generators kept on site for backup. So the remedy is cleaner power and stricter rules for generators, not less computing.",
 "Studies of where the harm comes from fit that picture. An MIT study published in November 2026 traced data centers' 2023 electricity use through the grid and the atmosphere, and found the damage followed the regional mix of power plants and the wind, not how close people lived to the buildings. The American Lung Association names the same two sources, grid power and banks of diesel generators, and calls for clean electricity and clean backup power.",
 "Generators mostly run for tests and emergencies: a report to Virginia's governor found that the state's data-center generators emitted about 7% of their permitted pollution in 2023. But researchers at the Federation of American Scientists note that clean backup systems as reliable as diesel are still limited in practice.",
 "The move claims the pollution is a power-and-fuel problem that targeted rules can fix. It doesn't show that those rules are in place or how fast the grid will get cleaner; the reply below argues the harm from today's grid is already measurable.",
]
D['e5']['src']=['lung_dc','mit_aq','fas_backup']
D['e5']['checked']='2026-12'
D['e5a']['body']=[
 "The reply grants that cleaner power and generator rules would help, but says the harm is happening now, on today's grid, and that it isn't counted in what data centers pay.",
 "The MIT study estimated that extra air pollution from US data centers' electricity in 2023 caused about 650 premature deaths, 513 from fine particles and 137 from smog, or about 5.3% of all deaths linked to US electricity generation. The highest rates per person were in Iowa, Nevada, South Dakota and Kansas, roughly double those in Virginia and Texas, where most of the demand is.",
 "Projections point higher. A preprint by researchers at Caltech and UC Riverside projects that the public health cost of US data centers could pass $20 billion a year by 2028 in a high-growth scenario (an earlier version of the paper said 2030), and that the burden per household is far heavier in some disadvantaged communities.",
 "The move claims the health costs are real now, uneven and unpriced. It doesn't separate AI from other computing: the MIT figure covers all data-center electricity in 2023.",
]
D['e5a']['src']=['mit_aq','unpaid_toll','caltech_aq']
D['e5a']['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
S=json.load(open('data/sources.json'))
S['fas_backup']={'title':'Federation of American Scientists: Advance AI with cleaner air and healthier outcomes (Jun 2025)','url':'https://fas.org/publication/advance-ai-with-cleaner-air-and-healthier-outcomes/'}
open('data/sources.json','w').write(json.dumps(S,indent=1,ensure_ascii=False)+'\n')

# Reviewer fixes applied afterwards in place (see commit message).
