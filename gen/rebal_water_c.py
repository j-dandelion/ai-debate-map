# Applied 2026-12-04 (rebalance run): critic reply under water w3a1 ("newer designs recirculate their water or
# use almost none"): w3a1a, low on-site water use can shift the water cost to power plants. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['techtarget_shadow_water26']={'title':"TechTarget: A shadow water problem: AI's power demand shifts consumption upstream (Sept 18, 2026)",'url':'https://www.techtarget.com/news/A-shadow-water-problem-AIs-power-demand-shifts-consumption-upstream/856955/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/water.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m={'id':'w3a1a','w':'c','s':2,
 't':'Saving water on site can move the cost to the power plant',
 'x':"Sealed cooling cuts the water a site uses, but the power it draws has a water cost too, often a larger one. In Meta's own 2024 figures, the water tied to its purchased electricity was about 24 times its direct use, though the two are counted differently.",
 'src':['techtarget_shadow_water26','lbnl_dc'],'checked':'2026-12',
 'body':[
 "This reply answers the point that newer data centers recirculate their cooling water or use almost none. It says that on-site figure leaves out the water used to make the electricity, and the designs that save water on site can use more power.",
 "A September 2026 TechTarget report gathers the evidence. A Lawrence Berkeley National Laboratory report estimated that US data centers used about 176 terawatt-hours in 2023, and that generating that power consumed nearly 800 billion liters of water. How much water a power plant consumes depends on its type and cooling: federal lab medians range from about 2 gallons per megawatt-hour for a gas plant with dry cooling to several hundred for coal or nuclear plants with recirculating cooling. Meta's own data for 2024 put water embedded in its purchased electricity at about 72,000 megaliters, against about 3,000 used directly, though the report notes the two are measured differently. UC Riverside's Shaolei Ren says the indirect use often far outnumbers the direct use.",
 "This shows a low on-site water figure is not the whole footprint, and that cooling choices trade water against electricity. It doesn't show newer designs are worse overall: the upstream cost depends on the grid, and a site powered by wind, solar or dry-cooled gas plants adds little. One operator cut its total water intensity by about two-thirds since 2018, mainly by buying renewable power, according to Ceres."],
 'cx':by['w3a1'].get('cx'),
 'tk':"Both points hold: newer cooling saves water on site, and the power behind it carries a water cost that depends on the grid. Which matters more varies by location.",
 'kind':'prediction','n':[]}
by['w3a1']['n'].append('w3a1a')
for k in ('cx','tk','kind'): by['w3a1'].pop(k,None)  # no longer an end point
i=[x['id'] for x in N].index('w3a1'); N.insert(i+1,m)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): 3 of 4 (wind and solar claim cut, since
# the source gives no figure; CyrusOne named and its measure described in plain words; "about 680" for coal and
# nuclear). Declined: a new crux, since end points in this branch keep the thread's crux.
