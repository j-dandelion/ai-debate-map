# Applied Dec 2, 2026 (agi depth: ag0, ag1a, ag2a; ag1a's source replaced). Do not re-run.
import json
f='data/threads/agi.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
D['ag0']['body']=[
 "The argument rests on three signals that point the same way: what the people building these systems say, what forecasters predict, and what measurements show.",
 "Lab leaders have shortened their own estimates. In a January 2026 essay, Anthropic's chief executive, Dario Amodei, wrote that what he calls powerful AI, smarter than a Nobel Prize winner across most fields, could be one to two years away, though it could also take considerably longer. At Davos that month, Google DeepMind's Demis Hassabis put human-level AGI five to ten years out and said one or two more breakthroughs may be needed; in October, The Wall Street Journal reported that he now expects it within two to three years.",
 "Forecasters have moved too. A review by 80,000 Hours, a nonprofit focused on careers and AI risk, found that every group it tracked had shortened its estimates. On Metaculus, a forecasting site, the expected date fell from about 50 years away in 2020 to a 50% chance by 2033, as of February 2026. Measured capability compounds as well: METR, an independent evaluator, finds that the length of software tasks AI agents can complete about half the time doubled roughly every seven months from 2019 to 2025, and faster since 2023.",
 "The move claims a few years is a serious possibility. It doesn't claim certainty: the same review says none of these forecasts is especially reliable, the leaders define AGI differently, and METR's tasks are mostly software work. The replies take up the track record and the incentives behind the leaders' claims.",
]
D['ag0']['src']=['agi_80k','metr_th','agi_leaders_4wk','agi_davos']
D['ag0']['checked']='2026-12'
a=D['ag1a']
a['x']="As of February 2026, Metaculus forecasters put a 25% chance on general AI by 2029 and 50% by 2033. You don't need a precise date to prepare."
a['body']=[
 "The reply accepts that no AGI forecast has a track record, and argues that uncertainty cuts both ways. If the date can't be pinned down, it could come sooner as easily as later, and preparing for a risk doesn't require knowing exactly when it arrives.",
 "Forecasting groups give a sense of the range. On Metaculus, a forecasting site, the community put a 25% chance on general AI by 2029 and 50% by 2033, as of February 2026, according to a review by 80,000 Hours. The review notes that the site's definition is strict about robotics and loose about long tasks, and that its forecasters may be unusually interested in AI. A 2023 survey of thousands of published AI researchers put a 50% chance of machines doing all tasks better than humans at 2047, 13 years earlier than the same survey a year before.",
 "The move claims timelines are uncertain but not necessarily distant, which it says is enough to justify preparing now. It doesn't claim any of these dates is reliable.",
]
a['src']=['agi_80k']
a['checked']='2026-12'
b=D['ag2a']
b['body']=[
 "The reply answers the charge of hype by pointing to measurements made outside the companies.",
 "METR, a nonprofit that tests AI systems, measures how long a software task, in human working time, an AI agent can complete about half the time. In its January 2026 update, that length had doubled about every seven months from 2019 to 2025, and about every four months since 2023. The International AI Safety Report 2026, written by more than 100 experts led by Yoshua Bengio, found that capabilities kept improving rapidly, with reasoning models gaining in math, coding and science.",
 "These evaluators aren't fully separate from the labs. METR tests models with the companies' cooperation, and in June 2026 OpenAI's communications and legal team reviewed METR's report on one of its models before publication; METR says its evaluation shouldn't be treated as robust formal oversight. METR also says few of its tasks are still beyond the newest models, and the safety report finds progress uneven, with agents still unreliable on long, multi-step work.",
 "The move claims that fast progress is documented by groups that don't sell AI. It doesn't show that the trend will continue, or that it leads to human-level AI.",
]
b['src']=['metr_th','iasr_ip','metr_sol']
b['checked']='2026-12'
# ag1's body restates ag1a
for k,p in enumerate(D['ag1']['body']):
    if 'about 1,900 people' in p:
        D['ag1']['body'][k]="The reply below says uncertain isn't the same as far off. It says Metaculus forecasters, as of February 2026, put a 25% chance on general AI by 2029 and 50% by 2033, and that you don't need a precise date to prepare."
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
S=json.load(open('data/sources.json'))
S['agi_leaders_4wk']={'title':"FourWeekMBA: Hassabis's AGI clock falls to 2-3 years; how rivals compare (Oct 2026; WSJ and Amodei essay)",'url':'https://fourweekmba.com/ai-hassabiss-agi-clock-falls-to-2-3-years-how-rivals-compare/'}
S['agi_davos']={'title':'Fortune: Hassabis, Amodei and LeCun on AGI at Davos (Jan 2026)','url':'https://fortune.com/2026/01/23/deepmind-demis-hassabis-anthropic-dario-amodei-yann-lecun-ai-davos/'}
S['iasr_ip']={'title':'Inside Privacy (Covington): International AI Safety Report 2026 examines capabilities, risks and safeguards','url':'https://www.insideprivacy.com/artificial-intelligence/international-ai-safety-report-2026-examines-ai-capabilities-risks-and-safeguards/'}
S['metr_sol']={'title':'METR: GPT-5.6 Sol evaluation (Jun 2026)','url':'https://metr.org/blog/2026-06-26-gpt-5-6-sol/'}
open('data/sources.json','w').write(json.dumps(S,indent=1,ensure_ascii=False)+'\n')

# Reviewer fixes applied afterwards in place (see commit message).
