# One-time edit (2026-11-28): water comparison and reuse. Already applied; do not re-run.
import json
def load(p):
    raw=open(p).read(); return json.loads(raw),raw
def save(p,t,raw):
    json.dump(t,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write("\n" if raw.endswith("\n") else "")
S,raw=load('data/sources.json')
S.update({
 'bluefield_nv':{'title':'Nevada Legislature interim committee document citing Bluefield Research: data centers used about 39 billion gallons in 2025','url':'https://www.leg.state.nv.us/App/InterimCommittee/REL/Document/32705'},
 'tnw_golf':{'title':'The Next Web: Data centers vs. golf courses water use, the numbers are more complicated (2026)','url':'https://thenextweb.com/news/oleary-data-centers-water-golf-courses-comparison'},
 'toms_lawn':{'title':"Tom's Hardware: Amazon says its data centers use a tiny share of the water Americans use on lawns and gardens",'url':'https://www.tomshardware.com/desktops/servers/amazon-says-its-data-centers-consume-only-0-075-percent-of-the-water-americans-use-for-watering-their-lawns-and-gardens-company-also-boasts-of-its-improvements-in-water-efficiency'},
 'smallbottle':{'title':'Small Bottle, Big Pipe: impact of data centers on public water systems (arXiv preprint, 2026)','url':'https://arxiv.org/abs/2603.02705'},
 'ms_water':{'title':'Microsoft: Understanding water use at Microsoft datacenters','url':'https://local.microsoft.com/blog/understanding-water-use-at-microsoft-datacenters/'},
 'dck_reuse':{'title':'Data Center Knowledge: Why data centers rarely reuse cooling water','url':'https://www.datacenterknowledge.com/cooling/why-data-centers-rarely-reuse-cooling-water'},
})
save('data/sources.json',S,raw)
t,raw=load('data/threads/water.json'); N={n['id']:n for n in t['nodes']}
N['w0']['n']=['w1','w2','w3']
t['nodes']+=[
{"id":"w3","w":"d","s":2,"t":"All data centers combined use far less water than golf courses or lawns","x":"Bluefield Research estimates US data centers used about 39 billion gallons of water in 2025, roughly 107 million gallons a day. The Golf Course Superintendents Association puts US golf courses at about 2.08 billion gallons a day, and EPA data from 2017 put lawn and garden irrigation at about 9 billion gallons a day.","by":"AI companies; some water analysts","src":["bluefield_nv","tnw_golf","toms_lawn"],"n":["w3a"],"checked":"2026-11"},
{"id":"w3a","w":"c","s":2,"t":"Totals hide where the water comes from, and data centers are growing","x":"Estimates of data-center use range from about 107 million to about 449 million gallons a day, depending on what is counted. A 2026 analysis found golf courses get only about 7 to 9% of their water from municipal drinking supplies, while data centers mostly draw on local public systems. One projection has data-center demand overtaking golf courses by 2028, since golf use is flat.","by":"Water researchers; local officials","src":["tnw_golf","bluefield_nv","smallbottle","pipe"],"n":["w3a1"],"checked":"2026-11"},
{"id":"w3a1","w":"d","s":2,"t":"Newer designs reuse their water or use almost none","x":"Closed-loop, direct-to-chip cooling keeps water circulating in a sealed system. Microsoft says some of its sites use recycled or reclaimed water, and that evaporative sites cycle water two to five times before returning it to the utility. These are company statements, and most existing data centers still rely on evaporative cooling and rarely reuse the water.","by":"Data-center operators; cooling engineers","src":["ms_water","dck_reuse"],"n":[],
 "cx":"Whether the industry's water use will follow its best new designs or today's average facility.",
 "tk":"The best new designs use almost no water, and the average existing facility still uses a lot. What matters most to a community is which kind is being built near it.","kind":"prediction","checked":"2026-11"},
]
save('data/threads/water.json',t,raw)
t,raw=load('data/threads/energy.json'); e0={n['id']:n for n in t['nodes']}['e0']
e0['x']="AI's footprint goes beyond electricity: rising company emissions, new gas plants, local air pollution and electronic waste. Data-center electricity use is set to more than double by 2030, and AI is the main driver."
e0['body'][1]="Defenders usually grant that the build-out is real. They say one prompt uses very little, that all US data centers combined use a small fraction of the water that golf courses and lawns do, that newer designs recirculate or reuse cooling water, that most of the harm comes from how power is made and where facilities are built, and that regulation can change both. They also point to clean-energy purchases and to possible climate benefits."
save('data/threads/energy.json',t,raw)
t,raw=load('data/summary.json')
for a in t['weak']:
    if a[0]=="How much energy and water AI really uses":
        a[1]="One prompt uses very little, and all US data centers together use a small fraction of the water that golf courses and lawns do. The bigger questions are total demand, growth and where they're built."
        a[2]='w3'
save('data/summary.json',t,raw)
# Follow-up: independent review fixes (24) were applied with an ad hoc script on 2026-11-28; see git history.
