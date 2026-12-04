# Applied 2026-12-04 (branching run): second reply under career cr1 ("ways into many careers are shrinking"),
# so the branch forks: cr1a (skilled people are still in demand) and cr1b (part of the drop isn't AI). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['census_early26']={'title':'Tucker: You’re (not) hired, AI and early career hiring in the Quarterly Workforce Indicators (US Census Bureau, CES Working Paper 26-27, Apr 2026)','url':'https://www.census.gov/library/working-papers/2026/adrm/CES-WP-26-27.html'}
S['canaries_rates26']={'title':'Brynjolfsson, Chandar and Chen: Canaries, interest rates, and timing (Stanford Digital Economy Lab, Feb 2026)','url':'https://digitaleconomy.stanford.edu/news/canaries-interest-rates-and-timinga-more-on-recent-drivers-of-employment-changes-for-young-workers'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/career.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
cr1b={'id':'cr1b','w':'d','s':2,
 't':'Part of the drop has other causes',
 'x':"The same researchers who found the decline say AI isn't its only cause. With stricter controls, the drop for young workers in AI-exposed jobs shows up only from 2024, and a Census study puts up to a quarter of it down to interest-rate rises.",
 'src':['canaries_rates26','census_early26'],'checked':'2026-12',
 'by':'Labor economists and many people in careers forums',
 'body':[
 "This reply answers the claim that ways into many careers are shrinking because of AI. It accepts that young workers in AI-exposed jobs are being hired less, and argues that some of that drop comes from other forces: higher interest rates, the hiring correction after the pandemic, and young workers being cut first in any slowdown.",
 "It draws on the researchers behind the main finding. In a February 2026 note, Stanford's Erik Brynjolfsson, Bharat Chandar and Ruyu Chen wrote that AI is not the sole cause. When they compared workers inside the same firms over time, the relative decline became significant only in 2024, not right after ChatGPT's release, so they judge earlier declines partly due to other factors. An April 2026 US Census Bureau working paper found that up to a quarter of the relative fall in early-career employment through mid-2025 may trace to interest-rate shocks, saw some trends shifting around the start of the pandemic, and found the hiring rate had largely recovered by early 2025.",
 "This shows the decline is not all AI's doing. It does not show AI plays no part. Both sources say rates do not explain why AI-exposed jobs fell more than others: the Stanford note finds those jobs are less sensitive to rates than average, and the Census paper finds an immediate drop in young hires in the most exposed industries after ChatGPT's release."],
 'cx':'How much of the entry-level slump is AI, and whether it grows or fades as rates and hiring settle.',
 'tk':'The other causes are real and the authors themselves stress them. The same studies still find a gap that rates do not explain, so the reply narrows the claim more than it overturns it.',
 'kind':'facts','n':[]}
by['cr1']['n'].append('cr1b')
i=[x['id'] for x in N].index('cr1a'); N.insert(i+1,cr1b)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in cr1b['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): 5 of 6 (summary scope of the Census
# quarter and "significant only from 2024"; opening paragraph limited to the wider decline, with NPR added for
# "junior roles often cut first"; "shocks through 2023"; recovery "partly because the base had shrunk"; by line
# trimmed to "Labor economists"). Not applied: dropping first names (Erik Brynjolfsson, Bharat Chandar, Ruyu
# Chen are named on the Stanford page's author section).
