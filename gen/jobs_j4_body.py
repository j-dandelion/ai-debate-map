# Applied Dec 2, 2026 (jobs depth: j4 body with 2026 Challenger counts). Do not re-run.
import json
f='data/threads/jobs.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['j4']
n['body']=[
 "The claim is that a company's stated reason for a layoff isn't proof of its cause. Firms that overhired during the pandemic, or face weak demand, may find it easier to tell investors the cuts come from AI efficiency than to admit a mistake.",
 "In 2025 the numbers looked small. Challenger, Gray & Christmas counted about 55,000 AI-cited cuts in the first 11 months, 4.5% of all announced cuts, while market and economic conditions were cited about four times as often. A January 2026 Oxford Economics briefing found little sign that firms were replacing workers with AI on a significant scale and suspected some were recasting layoffs as good news. Wharton's Peter Cappelli has pointed to research suggesting that because markets cheer job cuts, some firms announce cuts that never happen. Forrester predicts half of AI-attributed layoffs will be quietly reversed.",
 "2026 complicates the picture. Through October, employers cited AI for 121,401 announced cuts, about 20% of the 617,189 total and more than double all of 2025, peaking at about 40% of May's cuts. These are still employers' stated reasons, and a Lightcast economist said the wider labor data doesn't show mass replacement, in line with Yale Budget Lab's tracking.",
 "The move claims that AI-cited layoffs overstate AI's role. It doesn't show that AI isn't costing jobs, and the reply below argues that a cut made on a hunch still costs one.",
]
n['src']=['challenger25','oxford_fortune','forrester26','hcamag_challenger','yale_track']
n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in n['body']))

# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): "overhired in the past",
# Cappelli's "phantom layoffs" reworded, May record stated as a count and share, Yale finding dated and
# narrowed, 2026 totals down 44% and October's <3% share added, closing claim narrowed, reply wording
# no longer copies j4a. Kept "on a significant scale" as Oxford's finding (NewsNation attributes it to them).
