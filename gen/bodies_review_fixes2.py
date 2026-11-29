import json
def load(th):
    f=f'data/threads/{th}.json'; t=json.load(open(f)); return f,t,{n['id']:n for n in t['nodes']}
def save(f,t): json.dump(t,open(f,'w'),indent=1,ensure_ascii=False); open(f,'a').write('\n')
def rep(n,i,old,new):
    assert old in n['body'][i],(n['id'],i,old); n['body'][i]=n['body'][i].replace(old,new)
f,t,D=load('xrisk'); c=D['x2']
c['t']="Experts are split on how likely it is"
c['x']="Half of the surveyed researchers put the chance of extinction or permanent disempowerment at 5% or more, so estimates are spread out, and many prominent researchers think extinction talk is overblown."
rep(c,1,"The defender's reading is that a typical estimate of 5% means most researchers think the outcome is unlikely, and that the poll shows a split instead of a consensus for alarm.","The defender's reading is that the typical respondent still puts the chance well below certainty, and that the poll shows a split instead of a consensus for alarm.")
rep(c,1,"may skew toward researchers with a strong wish to be heard.","may skew toward junior researchers with more time or a stronger wish to be heard.")
save(f,t)
f,t,D=load('wealth')
rep(D['wr1a'],0,"so most of that ownership is through funds.","so much of that ownership is through funds.")
rep(D['wr2a'],0,"and reports that AI assistance increased employee retention.","and reports higher employee retention.")
save(f,t)
f,t,D=load('copy')
rep(D['c4'],0,"naming Llama 1 and Llama 2 7B as the comparison.","naming Llama 1 and 2 7B as examples.")
save(f,t)
