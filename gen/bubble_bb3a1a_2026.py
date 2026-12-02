# Applied Dec 2, 2026 (2025-source sweep: bubble bb3a1a body with 2026 GPU rental prices). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['aim_a100_26']={'title':'Analytics India Magazine: Why Nvidia’s six-year-old GPU is still making money (Silicon Data rental prices, 2026)','url':'https://analyticsindiamag.com/ai-features/why-nvidias-six-year-old-gpu-is-still-making-money'}
S['fwm_h100_26']={'title':'FourWeekMBA: Nvidia H100 rent hits $2.88 an hour (Silicon Data index, Oct 2026)','url':'https://fourweekmba.com/ai-nvidia-h100-rent-hits-2-88-an-hour-up-44-since-december/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/bubble.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['bb3a1a']
n['body']=[
 "This reply answers the claim that chips age in years while fiber lasts decades, so overbuilt AI hardware would lose its value fast and companies' long depreciation schedules flatter their profits.",
 "It says older chips don't stop earning when newer ones arrive; they shift to cheaper work such as running models rather than training them. Nvidia says A100s it shipped six years ago are still fully used.",
 "Rental prices in 2026 point the same way. On Silicon Data's index of H100 rentals from smaller cloud providers, the hourly price rose from $2.00 in December 2025 to $2.88 in October 2026, and its tracking shows A100 rental prices up about 20% since the start of 2026. A chip launched in 2020 commanding higher rents six years later doesn't fit a fast write-off.",
 "The move claims that today's chips keep their earning power longer than critics assume. It doesn't show that this would survive a bust: rents are high because demand is strong, and the bubble debate is about what happens if demand falls.",
]
n['src']=['a100_util','aim_a100_26','fwm_h100_26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 4 of 5 (Nvidia line reworded,
# "inference" instead of "cheaper work", Burry's view attributed, unsourced causal clause dropped). JSON note
# was a diff artifact.
