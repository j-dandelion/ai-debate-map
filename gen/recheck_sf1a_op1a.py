# Applied 2026-12-05 (hour run): safer sf1a and open op1a rechecked against their sources' pages (IIHS release of
# Jul 23, 2026; WEF piece of Sep 4, 2026), as leads asked. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
f1='data/threads/safer.json'; t1,m1=load(f1)
f2='data/threads/open.json'; t2,m2=load(f2)
s=m1['sf1a']; assert s['t']=='Independent checks agree'
s['t']='An insurer-funded study finds fewer crashes'
s['x']=("IIHS, a research group funded by insurers, ran its own comparison. After cleaning up the crash reports that companies "
 "must file with federal regulators, it found Waymo's driverless cars were involved in 68% fewer likely police-reportable crashes "
 "per mile than human drivers in the same places and years. Waymo gave its mileage voluntarily.")
s['why']="An insurer-funded group ran its own analysis of federal crash reports against human drivers in the same places and found a large gap."
s['checked']='2026-12'
s['body']=[
 "This reply answers the objection that Waymo is grading itself, since most of the safety data comes from Waymo and is compared against human benchmarks Waymo builds. It says an outside study, built mainly on federal crash reports rather than Waymo's own analysis, reaches a similar answer.",
 "The Insurance Institute for Highway Safety, a research group supported by auto insurers, published the study in July 2026. It started from the crash reports that Waymo, Cruise, Zoox and others are required to file with federal regulators for 2021 to 2024. It removed about a quarter of them: duplicates, cases where the automated system wasn't engaged, crashes off public roads, and events that weren't real crashes. It kept only crashes likely to be reported to police, and compared Waymo's roughly 50 million driverless miles with about 222 billion miles driven by people in the same places over the same period.",
 "Per mile, Waymo's cars were involved in 68% fewer such crashes overall and 81% fewer injury crashes. The gap was 76% in Phoenix, 71% in Los Angeles and 35% in San Francisco; in Austin, with a small sample, Waymo's rate was 4% higher. Waymo gave its mileage voluntarily, since companies aren't required to report it.",
 "This shows that the safety finding doesn't rest only on Waymo's own analysis. It doesn't show that the result holds for other companies or other cities, and IIHS itself called the evidence limited in scale and said the federal reporting system isn't good enough for a large expansion.",
]
o=m2['op1a']
old="Three providers handle about 88% of US business use of AI through their APIs, and open models reduce that dependence."
assert o['x'].count(old)==1
o['x']=o['x'].replace(old,"A World Economic Forum opinion piece cites a Menlo Ventures estimate that three providers account for about 88% of US companies' production use of AI through APIs, and argues that open weights let organizations avoid that lock-in.")
assert o['s']==3
o['s']=2; o.pop('why',None); o['checked']='2026-12'
b=o['body'][1]
old2="Its third point is about power. A World Economic Forum piece on open-weight AI and tech sovereignty says three providers handle about 88% of US business use of AI through their APIs. It also says open models reduce that dependence."
assert b.count(old2)==1
o['body'][1]=b.replace(old2,"Its third point is about power. A September 2026 World Economic Forum opinion piece, by an AI governance lead at an open-model company, cites a Menlo Ventures estimate that three providers account for about 88% of production use of AI through APIs among US companies. It argues that open weights let organizations compete without depending on a single provider.")
open(f1,'w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open(f2,'w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in x['body']) for x in (s,o)])

# Reviewer fixes (Haiku, 2026-12-05): title, 'likely police-reportable', mileage given voluntarily (x and body), removal categories, 'compete'. op1a moved to solid because its evidence is a secondhand estimate in an opinion piece by an open-model company.
