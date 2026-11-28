# One-time edit (2026-11-28): broaden the energy debate to environmental impact in general.
# Already applied; do not re-run.
import json
def load(p):
    raw=open(p).read(); return json.loads(raw),raw
def save(p,t,raw):
    json.dump(t,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write("\n" if raw.endswith("\n") else "")
S,raw=load('data/sources.json')
S.update({
 'unpaid_toll':{'title':'The Unpaid Toll: quantifying the public health impact of AI and data centers (arXiv preprint, 2024)','url':'https://arxiv.org/abs/2412.06288'},
 'mit_aq':{'title':"MIT News: Study reveals data centers' long-distance damage to air quality (2026)",'url':'https://news.mit.edu/2026/study-reveals-data-centers-long-distance-damage-air-quality-1119'},
 'caltech_aq':{'title':'Caltech: Air pollution and the public health costs of AI','url':'https://eas.caltech.edu/news/air-pollution-and-the-public-health-costs-of-ai'},
 'lung_dc':{'title':'American Lung Association: State of the Air 2026, data center factsheet','url':'https://www.lung.org/getmedia/364c77cd-5713-4761-929b-887e03d0bd56/SOTA-2026-Data-Center-Factsheet.pdf'},
 'google_env26':{'title':'Google: 11th annual Environmental Report (Jun 2026)','url':'https://blog.google/company-news/outreach-and-initiatives/sustainability/2026-environmental-report/'},
 'axios_google':{'title':"Axios: Google's AI boom sends emissions, power use soaring (Jun 2026)",'url':'https://axios.com/2026/06/30/google-ai-boom-emissions-power-use'},
 'axios_ms':{'title':"Axios: Microsoft's AI boom collides with its climate goals (Jul 2026)",'url':'https://axios.com/2026/07/09/microsoft-ai-data-centers-climate-goals'},
 'sp_netzero':{'title':"S&P Global: AI build-out tests tech sector's emissions trajectory (Sep 2026)",'url':'https://www.spglobal.com/energy/en/news-research/latest-news/electric-power/092326-path-to-net-zero-ai-build-out-tests-tech-sectors-emissions-trajectory'},
 'ewk_emis':{'title':'eWeek: Big Tech carbon emissions rise as AI data center expansion accelerates (2026)','url':'https://www.eweek.com/news/big-tech-emissions-ai-data-centers/'},
 'fortune_clim':{'title':"Fortune: Big Tech's climate goals meet AI data centers and fossil fuels (Mar 2026)",'url':'https://fortune.com/2026/03/29/big-tech-climate-change-goals-data-centers-ai-fossil-fuels/'},
 'ewaste_nat':{'title':'Wang et al.: E-waste challenges of generative artificial intelligence (Nature Computational Science, 2024)','url':'https://doi.org/10.1038/s43588-024-00712-6'},
 'ewaste_ieee':{'title':'IEEE Spectrum: Generative AI has a massive e-waste problem (2024)','url':'https://spectrum.ieee.org/e-waste-2669544726'},
 'ewaste_scimex':{'title':'Scimex: Generative AI could create 1,000 times more e-waste by 2030 (news release, 2024)','url':'https://www.scimex.org/newsfeed/generative-ai-could-create-1-000-times-more-e-waste-by-2030'},
})
save('data/sources.json',S,raw)
t,raw=load('data/threads/energy.json'); N={n['id']:n for n in t['nodes']}
t['name']='"AI is bad for the environment"'
e0=N['e0']
e0['t']='AI is bad for the environment'
e0['x']="AI's footprint goes beyond electricity: rising company emissions, new gas plants, local air pollution, water use and electronic waste. Data-center electricity use is set to more than double by 2030, and AI is the main driver."
e0['by']="Climate and environmental advocates; many researchers who study data centers"
e0['body']=[
 "People who make this argument usually mean several different things. The first is electricity and climate: data centers are using more power, and some of it comes from new gas plants. The second is local harm: air pollution from power plants and backup generators, water for cooling, and land. The third is the hardware itself, which is made from mined and manufactured materials and becomes waste when it is replaced.",
 "Defenders usually grant that the build-out is real. They say one prompt uses very little, that most of the harm comes from how power is made and where facilities are built, and that regulation can change both. They also point to clean-energy purchases and to possible climate benefits.",
 "The replies below follow those threads. The data-center water question has its own debate. A useful way to read each claim is to ask whether it is about one person's use, the industry's total, or a particular place."]
e0['n']=['e1','e2','e3','e4','e5','e6']
e0['xr']=[{'to':'w0','note':'Water use has its own debate.'}]+e0.get('xr',[])
new=[
{"id":"e4","w":"d","s":2,"t":"Big tech is buying record amounts of clean power","x":"Tech companies bought record amounts of clean energy in 2024 and 2025, and Google says its Mesa, Arizona data center ran on 86% clean electricity. Solar, wind, geothermal, hydro and nuclear deals are being signed to power the build-out.","by":"Tech companies; many energy analysts","src":["fortune_clim","axios_google","sp_netzero"],"n":["e4a"],"checked":"2026-11"},
{"id":"e4a","w":"c","s":2,"t":"Their emissions are still rising","x":"Google reported that its greenhouse gas emissions rose 18% in 2025, its largest annual increase, and Microsoft's rose 25%. Google's average share of carbon-free electricity slipped to 65% from 66%. Google's own report says its AI build-out is growing faster than the grid is getting cleaner. All of these are company-reported figures.","by":"Climate advocates and sustainability researchers","src":["axios_google","axios_ms","sp_netzero","ewk_emis"],"n":["e4a1"],"checked":"2026-11"},
{"id":"e4a1","w":"d","s":2,"t":"The electricity side is improving; the rise is in building","x":"Google says its electricity-related emissions fell 3% from 2024. Its supply-chain emissions, from making hardware and building data centers, rose about 25%, and that is where most of the increase came from.","by":"Tech companies; some energy analysts","src":["axios_google","ewk_emis","google_env26"],"n":[],
 "cx":"Whether the companies are on track to cut AI's climate impact, or only to offset their own growth.",
 "tk":"Both are true at once: clean-power buying is real and record-sized, and total emissions still rose. The question that matters is the trend over the next few years, and for now the companies' own reports are the main evidence.","kind":"prediction","checked":"2026-11"},
{"id":"e5","w":"d","s":2,"t":"Pollution comes from how power is made, not from AI itself","x":"Data centers add to air pollution mainly through the power plants that feed them and the backup generators on site, which usually burn diesel. Cleaner power and tighter rules on generators address the source.","by":"Energy economists; AI companies","src":["lung_dc","unpaid_toll"],"n":["e5a"],"checked":"2026-11"},
{"id":"e5a","w":"c","s":2,"t":"The health costs are real, uneven and mostly unpriced","x":"An MIT study estimated that extra air pollution from the electricity US data centers used in 2023 caused about 650 premature deaths, many of them far from the sites. A Caltech and UC Riverside preprint projects a US public health cost above $20 billion a year by 2028 and says low-income communities near power plants and backup generators are hit hardest.","by":"Public health researchers; environmental justice groups","src":["mit_aq","unpaid_toll","caltech_aq"],"n":["e5a1"],"checked":"2026-11"},
{"id":"e5a1","w":"d","s":2,"t":"Those are modeled estimates, and rules can address them","x":"The figures come from models with wide assumptions. The preprint's authors recommend reporting standards for air pollution and payments to the hardest-hit communities, which are policy fixes rather than reasons to avoid AI.","by":"Energy economists; policy analysts","src":["caltech_aq","unpaid_toll"],"n":[],
 "cx":"How much weight modeled health costs deserve, and who should pay them.",
 "tk":"The numbers are uncertain, but the pattern holds across studies: the costs land on particular communities and are rarely counted when data centers are approved. That points to disclosure and who-pays rules.","kind":"values","checked":"2026-11"},
{"id":"e6","w":"d","s":2,"t":"AI's electronic waste is small next to the total","x":"One modeling study estimates generative AI could add 1.2 to 5 million tonnes of e-waste in total by 2030. The world produced about 62 million tonnes of e-waste in 2022 alone.","by":"AI developers; some sustainability researchers","src":["ewaste_nat","ewaste_ieee"],"n":["e6a"],"checked":"2026-11"},
{"id":"e6a","w":"c","s":2,"t":"It could grow about a thousandfold in seven years","x":"The same study estimates generative-AI e-waste could rise from about 2,600 tonnes in 2023 to as much as 2.5 million tonnes a year in 2030. Fast chip advances make older hardware obsolete quickly. The authors call their numbers gross estimates from modeling.","by":"Sustainability researchers","src":["ewaste_nat","ewaste_ieee"],"n":["e6a1"],"checked":"2026-11"},
{"id":"e6a1","w":"d","s":2,"t":"Reuse and recycling could cut most of it","x":"The authors say reducing, reusing, repairing and recycling data-center equipment could cut e-waste by as much as 86%.","by":"Circular-economy researchers","src":["ewaste_scimex"],"n":[],
 "cx":"Whether AI's hardware waste is a new problem or one that existing e-waste rules can handle.",
 "tk":"The waste figures are projections from one modeling study, so treat them as a rough scale. Recycling and reuse rules for data-center hardware look like the right lever.","kind":"prediction","checked":"2026-11"},
]
t['nodes']+=new
save('data/threads/energy.json',t,raw)
t,raw=load('data/threads/water.json'); w0=[n for n in t['nodes'] if n['id']=='w0'][0]
w0['xr']=w0.get('xr',[])+[{'to':'e0','note':'Energy, pollution and waste are covered in the environment debate.'}]
save('data/threads/water.json',t,raw)
