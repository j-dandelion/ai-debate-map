import json
def edit(th,nid,pi,old,new):
    f=f'data/threads/{th}.json'; raw=open(f).read(); t=json.loads(raw)
    for n in t['nodes']:
        if n['id']==nid:
            p=n['body'][pi]; assert old in p,(nid,old); n['body'][pi]=p.replace(old,new,1)
    open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
def setp(th,nid,pi,new):
    f=f'data/threads/{th}.json'; raw=open(f).read(); t=json.loads(raw)
    for n in t['nodes']:
        if n['id']==nid: n['body'][pi]=new
    open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
edit('xrisk','x3',0,"grants the critic's premise","grants the premise of those warning about takeover")
setp('xrisk','x3',1,"The argument matters because it changes who ends up building. If the careful developers pause and the less careful ones do not, the systems that exist are built under fewer checks. The claim depends on rivals actually continuing, which is a factual question about their behavior that can be checked case by case.")
setp('xrisk','x3a1',0,"This reply asks a narrower question: could a ban like the one called for in 2025 be enforced against states or labs that don't sign? A statement asking for restraint has no way of checking who complies, and a rival that stays out gains an edge.")
setp('xrisk','x3a1',1,"Enforcement is the core of the point. Critics of a ban argue that without a way to verify compliance, the developers most likely to follow it are the careful ones, which leaves the field to those who do not.")
setp('xrisk','x4',0,"This reply does not argue that extinction is impossible. It argues that the scenario rests on untested assumptions about future systems having goals of their own, unlike harms such as bias, job disruption and deepfakes that are already documented.")
setp('xrisk','x4',1,"It also makes a claim about motive: that talk of takeover can flatter the industry by making its products sound world-changing. A motive to exaggerate is compatible with a real risk, so the incentive point does not settle whether the risk is real. The reply's further point is about priorities: a risk can be taken seriously without displacing work on harms that are already documented.")
setp('xrisk','x4',2,"The strongest reply is that the two concerns are not rivals and can be worked on at the same time. Read charitably, this move is a claim about priorities and evidence, not about whether the scenario is possible. Whether attention really works as a fixed budget is something readers can weigh for themselves.")
setp('never','n4a',0,"This reply accepts part of the charge and defends the practice. Refusing to reargue a question case by case is how many people hold serious commitments, and the examples given (vegetarianism, not crossing a picket line, not buying from a brutal regime) are positions many people respect. A bright line saves effort and resists the pressure to explain away one exception after another.")
setp('never','n4a',1,"It also moves the question. If bright lines can be legitimate, calling one 'moral purity' settles nothing; what matters is whether the line is in the right place. A line against all AI use might sit in the wrong place, but showing that takes an argument about AI's specific harms, not a general objection to lines.")
setp('never','n4a1',0,"There are two different claims inside 'never use AI'. One is a personal commitment: a person chooses not to use it. The other is a rule for everyone: nobody should, and people who do are doing wrong.")
setp('never','n4a1',1,"The first needs only the person's own reasons, and it can be respected like any other conscience-based refusal. The second has to show that ordinary use is itself wrong, for instance through complicity in harms, and others dispute that case. Critics can say that some alleged harms, such as the use of creators' work without consent, are tied to the product itself.")
setp('never','n5a',0,"This reply separates explaining a view from answering it. Showing that a belief is held for reasons of group identity says why people hold it, not whether it is false. The same test applied to pro-AI views would also find identity, so identity alone would discredit neither side.")
setp('never','n5a',2,"A defender can answer that, in one study, most opponents said their view would not change even if AI proved beneficial, which bears on how much weight the view deserves in public debate. The reply's claim is only that describing a view as identity is not a rebuttal.")
edit('xrisk','x1a1',2,"Many participants on both sides accept that misuse by people is a real risk; they differ on whether there is a second, separate risk.","The replies below dispute whether, beyond misuse by people, there is a second, separate risk.")
