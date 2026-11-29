import json
S=json.load(open('data/sources.json'))
S["hcamag_challenger"]={"title":"HCA Mag (HRD America): AI blamed for 121,401 job cuts, but the labor data isn't buying it (Nov 2026)","url":"https://www.hcamag.com/us/specialization/transformation/ai-blamed-for-121401-job-cuts-but-the-labor-data-isnt-buying-it/594129"}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False)
f='data/threads/jobs.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
D['j0']['body']=[
 "Two kinds of evidence support the worry. The first is expectation: in a Pew survey of 3,488 US adults in June 2026, 71% said AI will lead to fewer jobs in the US over the next 20 years, up from 64% in 2024. That measures what people expect, not what has happened.",
 "The second is what employers say. Outplacement firm Challenger, Gray & Christmas counted 121,401 announced US job cuts through October 2026 that employers attributed to AI, more than double the 54,836 attributed to it in all of 2025. That is about 20% of the 617,189 total cuts announced through October, and total announced cuts were down 44% from the same period in 2025. AI citations peaked at 38,579 in May, about 40% of that month's cuts, and fell to 1,265 in October.",
 "The caveat is that the count reflects the reasons employers give in their announcements, not an independent measure of what drove each cut. A Lightcast economist told HRD America that stories of AI replacing workers en masse are not showing up in the labor data, though the article gives no figures for that claim. Andy Challenger doesn't dispute the counts and suggests asking employees directly. The replies ask whether new technology has always created more jobs, whether productivity gains make everyone richer, and whether AI helps workers more than it replaces them."]
D['j0']['src']=D['j0'].get('src',[])+["hcamag_challenger"]
json.dump(t,open(f,'w'),indent=1,ensure_ascii=False); open(f,'a').write('\n')
