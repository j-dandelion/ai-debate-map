# Applied 2026-12-04 (branching run): second reply under agents aq2 ("no one is clearly responsible"), so the
# branch forks: aq2a (existing law puts it on the deployer) and aq2b (the EU's new product liability rules).
# Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['gibson_pld26']={'title':'Gibson Dunn: EU Product Liability Directive, responding to software, AI and complex supply chains (Mar 2026)','url':'https://gibsondunn.com/eu-product-liability-directive-responding-to-software-ai-and-complex-supply-chains'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/agents.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
aq2b={'id':'aq2b','w':'d','s':2,
 't':'Europe now names a maker who pays',
 'x':"The EU's new product liability rules treat software, AI included, as a product. For products placed on the EU market after December 9, 2026, the maker answers for harm from a defect without anyone having to prove fault, and courts can presume a defect when the technology is too complex to prove one.",
 'src':['gibson_pld26'],'checked':'2026-12',
 'by':'EU lawmakers and consumer groups',
 'body':[
 "This reply answers the worry that no one is clearly responsible when an agent acts, because a developer, a deploying company and a user are all involved. It says lawmakers are already closing that gap, and points to the European Union's revised Product Liability Directive.",
 "The directive, adopted in 2024, has to be in member states' law by December 9, 2026, and covers products placed on the EU market after that date. It expressly counts stand-alone software and digital features as products, so a defective AI system can be treated like a defective appliance. Liability is strict: an injured person must show a defect, the damage and the link between them, not that anyone was careless. Courts can presume the defect or the link when technical or scientific complexity makes them too hard to prove, which one law firm calls particularly relevant to AI's 'black box'. A company that substantially modifies a product can count as its maker, and several liable parties answer jointly. Covered harms now include psychological injury and destroyed or corrupted personal data.",
 "This gives a clear first answer for some agent harms in Europe. It leaves much out. The rules cover death, injury, damage to property and destroyed data, but not property or data used only for work, and they list no purely financial losses such as a wrongful payment. Outside the EU, and for agents released before the date, the older questions remain."],
 'cx':'Whether product-style liability, built for physical goods, will reach the money and business harms agents are most likely to cause.',
 'tk':'The directive is a real answer to "who pays" for some harms in one large market. The harms it leaves out, especially financial ones, are many of the ones agents raise.',
 'kind':'facts','n':[]}
by['aq2']['n'].append('aq2b')
i=[x['id'] for x in N].index('aq2a1a'); N.insert(i+1,aq2b)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in aq2b['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): all 9 in substance (title dated and
# limited to "some harms"; "stand-alone software"; rebuttable presumption; psychological harm and non-work data
# as the source words them; the substantial-modification exception; by line "EU lawmakers"; take and crux
# tied to the debate's own financial-harm point). The reviewer made one stray end-of-turn call; it did nothing.
