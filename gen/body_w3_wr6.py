# Applied 2026-12-04 (hour run): bodies for water w3 and wealth wr6, first replies that had none. Built only from facts in
# their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
f1='data/threads/water.json'; t1,m1=load(f1)
f2='data/threads/wealth.json'; t2,m2=load(f2)
assert not m1['w3'].get('body') and not m2['wr6'].get('body')
m1['w3']['body']=[
 "This reply answers the claim that data centers drain water from the communities around them. It says that, counted on site, all US data centers together use far less water than golf courses or home lawns.",
 "Its numbers come from three sources. Lawrence Berkeley National Laboratory estimated that US data centers directly consumed about 17 billion gallons of water in 2023. The golf industry's own 2024 survey, released by its superintendents' association, puts US golf course irrigation at about 531 billion gallons a year, or about 1.45 billion a day. A 2021 EPA fact sheet puts residential outdoor use, mainly watering lawns and gardens, at 8 to 9 billion gallons a day.",
 "This shows that national on-site totals are small next to other familiar uses. It doesn't settle the local question, since a single site can strain one town's supply whatever the national total. It also leaves out the water used at power plants to make data centers' electricity, which the same lab put at about 211 billion gallons in 2023. The next reply presses on that gap.",
]
m2['wr6']['body']=[
 "This is one answer to whether AI will spread wealth around or concentrate it. Instead of taxing AI's gains afterward, it says, give everyone a stake in capital, so that ownership itself is spread more widely.",
 "Its example is a US program already running. Since October 2026 the Treasury has automatically opened investment accounts, called Trump Accounts, for eligible children, according to the IRS, which runs the program. US citizens born from 2025 through 2028 can get a one-time $1,000 government deposit if a parent elects it. The reply treats these accounts as a working start on spreading ownership, not a finished plan.",
 "This shows that a government can open ownership accounts automatically for eligible children. It doesn't show how large such stakes would need to be to matter if wages fall, or who would pay to make them larger. The next reply puts a number on how far $1,000 grows.",
]
open(f1,'w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open(f2,'w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in b) for b in (m1['w3']['body'],m2['wr6']['body'])])

# Reviewer fixes (Haiku, 2026-12-04): dropped the per-day data-center figure from the body (17bn/365 is ~47m; summary left as is pending a check of LBNL's exact total), dated the EPA figure, IRS runs the program, 'automatically for eligible children'.
