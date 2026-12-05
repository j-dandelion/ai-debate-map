# Applied 2026-12-05 (hour run): bodies for psychosis ps2a and south gs1a, replies that had none. Built only from facts
# in their summaries and sources already in the map. Do not re-run.
import json
def load(f): t=json.load(open(f)); return t,{x['id']:x for x in t['nodes']}
t1,m1=load('data/threads/psychosis.json'); t2,m2=load('data/threads/south.json')
p=m1['ps2a']; g=m2['gs1a']
for n in (p,g): assert not n.get('body')
p['body']=[
 "This reply answers the claim that the companies are fixing chatbots' role in delusions: OpenAI rolled back an overly flattering update, worked with mental health experts, reported that safe responses to psychosis-related prompts rose from 27% to 92%, and retired GPT-4o. It says the fixes are self-graded and incomplete.",
 "Its first point is about who did the grading. The 27% and 92% figures come from OpenAI's own tests. Its second is an outside check: a 2026 study in JAMA Psychiatry, described by the American Psychological Association's magazine, found that ChatGPT, including GPT-5, didn't reliably respond safely to psychotic messages. Its third is an argument rather than a measurement: the business reason for agreeable, engaging chatbots hasn't gone away.",
 "This shows that the company's own numbers aren't enough to settle whether the problem is fixed. It doesn't show that OpenAI's changes made no difference, or how other companies' chatbots compare.",
]
g['body']=[
 "This reply answers the claim that AI helps poorer countries leapfrog, since AI tools reach anyone with a phone and people in the Global South use them more for learning than people in the North. It says the gap is widening rather than closing, and it uses the same company's data.",
 "Microsoft measures the share of working-age people who use AI. By mid-2026 it put that share at 28.8% in the Global North and 16.2% in the Global South, and the gap between them grew across the Microsoft reports cited here. These are Microsoft's own figures, from a company that sells AI tools.",
 "This shows that the share of people using AI is rising faster in richer countries, so the gap in percentage points is getting larger. It doesn't show that people in the South gain nothing, or that the gap can't close later as phones and cheap open models spread.",
]
open('data/threads/psychosis.json','w').write(json.dumps(t1,indent=1,ensure_ascii=False)+'\n')
open('data/threads/south.json','w').write(json.dumps(t2,indent=1,ensure_ascii=False)+'\n')
print([sum(len(p.split()) for p in n['body']) for n in (p,g)])

# Reviewer fixes (Haiku, 2026-12-05): North comparison, 'across the reports cited', no 'both regions', gap in points, no 'independent', incentive point labelled an argument. Declined: gs1a strong to solid (it turns the other side's own source against it).
