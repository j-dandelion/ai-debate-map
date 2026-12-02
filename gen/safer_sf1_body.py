# Applied 2026-12-02: body for safer sf1 (who measures). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['axios_iihs_waymo']={'title':'Axios: Waymo robotaxis show lower crash rates, IIHS (Jul 23, 2026)','url':'https://axios.com/2026/07/23/waymo-robotaxis-av-crash-study'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/safer.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['sf1']
n['body']=[
"This reply answers the claim that driverless cars are already safer than people. It says the company is grading itself: most of the evidence comes from Waymo, measured against human benchmarks that Waymo builds.",
"Even the outside check leans on the company. Waymo is the only major robotaxi operator that voluntarily publishes how far its driverless cars travel, Axios reported, and the insurance-funded IIHS study relied on Waymo for that mileage. Without it, no one can turn crash counts into crash rates. IIHS also had to clean up the federal crash reports first, discarding roughly a quarter as duplicates, incidents off public roads or events that weren't really crashes, and it used the study to call for better federal reporting standards.",
"The point isn't that the numbers are false. It is that a claim about public safety should rest on data the public can check, collected the same way for every company, and that today it doesn't.",
"The reply shows the evidence depends heavily on one company's disclosures. It doesn't show the results are wrong, and the reply below notes that the outside study reached a similar conclusion.",
]
n['src']=['waymo','axios_iihs_waymo','waymo_iihs']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 5 in substance (Waymo's own mileage from the company, human-driver mileage from federal data).
