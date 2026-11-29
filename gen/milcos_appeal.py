import json
S=json.load(open('data/sources.json'))
S["aiweekly_appeal"]={"title":"AI Weekly (summary of Bloomberg): DOJ appeals court ruling that lifted federal-agency ban on Anthropic (Oct 2026)","url":"https://aiweekly.co/alerts/doj-appeals-court-ruling-that-lifted-trump-administrations-federal-agency-ban"}
S["aichatdaily_appeal"]={"title":"AI Chat Daily: Justice Department appeals ruling that lifted federal ban on Anthropic AI (Oct 2026)","url":"https://www.aichatdaily.com/ai-security/justice-department-appeals-ruling-lifted-federal-ban-anthropic"}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False)
f='data/threads/milcos.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
old="The government was expected to challenge the ruling, and an earlier appeal of the March injunction was stayed pending the D.C. case."
assert old in D['mc2']['x']
D['mc2']['x']=D['mc2']['x'].replace(old,"The Justice Department filed a notice of appeal to the Ninth Circuit on October 26, according to Bloomberg as summarized by AI Weekly, and an earlier appeal of the March injunction was stayed pending the D.C. case.")
D['mc2']['src']=[k for k in D['mc2']['src']]+["aiweekly_appeal","aichatdaily_appeal"]
old2="Further review was still being sought as of late November 2026."
assert old2 in D['mc2a1a']['tk']
D['mc2a1a']['tk']=D['mc2a1a']['tk'].replace(old2,"Anthropic's rehearing petition at the D.C. Circuit and the government's Ninth Circuit appeal of the California ruling were both pending in the sources found as of late November 2026.")
json.dump(t,open(f,'w'),indent=1,ensure_ascii=False)
