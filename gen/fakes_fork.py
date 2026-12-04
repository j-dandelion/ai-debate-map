# Applied 2026-12-04 (hour run): critic second reply under fakes d2a ("one reckless company is at fault, and AI
# isn't"): d2a2, nudify apps are an industry sold through the main app stores. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['ttp_nudify_apr26']={'title':'Tech Transparency Project: Apple and Google Are Steering Users to Nudify Apps (Apr 15, 2026)','url':'https://techtransparencyproject.org/articles/apple-and-google-are-steering-users-to-nudify-apps'}
S['engadget_nudify_jan26']={'title':"Engadget: Apple and Google reportedly still offer dozens of AI 'nudify' apps (Jan 27, 2026)",'url':'https://www.engadget.com/ai/apple-and-google-reportedly-still-offer-dozens-of-ai-nudify-apps-192712446.html'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/fakes.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m={'id':'d2a2','w':'c','s':2,
 't':"It's an industry, sold through the biggest app stores",
 'x':"Grok was one case among many. In April 2026 an advocacy group found that about 40% of the apps Apple's and Google's stores showed for related searches could undress photos of women; those apps had been downloaded 483 million times, by an app-analytics estimate. Both companies removed some after being told.",
 'src':['ttp_nudify_apr26','engadget_nudify_jan26'],'checked':'2026-12',
 'body':[
 "This reply answers the claim that the harm in the Grok case came from one reckless company, since most major labs block sexual images of real people. It says making these images is a business with many sellers, and that some of the largest technology companies distribute it.",
 "The Tech Transparency Project, a nonprofit advocacy group, searched Apple's App Store and Google Play in April 2026. Of 46 apps Apple surfaced, 18 could nudify or undress women; of 49 on Google Play, 20 could. Using estimates from the analytics firm AppMagic, it put those apps at 483 million downloads and more than $122 million in lifetime revenue, and 31 were rated suitable for minors. After the findings were shared, Apple removed 15 apps and Google seven; Google said many had been suspended and enforcement was ongoing. The group's January report had found dozens of similar apps, and Apple said then that it removed 24.",
 "This shows the abuse doesn't depend on one company's choices: many small developers build these tools and mainstream stores have carried them. It doesn't show the major labs' own models are used, and the stores did remove apps once flagged. The figures come from an advocacy group using third-party estimates."],
 'cx':'Whether nonconsensual sexual deepfakes are mainly a problem of a few reckless companies or of widely available tools.',
 'tk':"The Grok case was one company, but the app findings show a wider market. How much the major labs' safeguards matter depends on how many abusers use other tools.",
 'kind':'facts','n':[]}
by['d2a']['n'].append('d2a2')
j=max(k for k,x in enumerate(N) if x['id'].startswith('d2a1'))
N.insert(j+1,m)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): all 7 (neutral "design choices" in the
# body and crux; no "small" developers or "sellers"; "surfaced ... nudify or undress"; report date, not search
# date; the AppMagic figures scoped to the apps the group reported).
