import json
B={
'xrisk':{
'x3':[
"This reply grants the critic's premise and disputes the remedy. It does not say loss of control is impossible. It says that if the risk is real, a developer or country that holds back alone does not remove it, because the others are free to carry on.",
"The argument matters because it changes who ends up building. If the careful developers pause and the less careful ones do not, the systems that exist are built under fewer checks. Supporters of this view often add that leading is worth something in itself, since the leader gets to set norms and tests. The claim depends on rivals actually continuing, which is a factual question about their behavior that can be checked case by case.",
"The strongest reply is that the same logic can justify racing past every safeguard, and that 'they'll do it anyway' is not a reason to speed up. That reply is the next move. A defender can accept it and still hold that the real choice is between restraint that is shared and restraint that is not, and that only the first does any good. Whether shared restraint can be achieved is what the following replies argue about."],
'x3a1':[
"This reply concedes that arms-race reasoning can go wrong and asks a narrower question: would a ban like the 2025 call change what rivals do? A statement asking for restraint has no way of checking who complies. A state or lab that doesn't sign, or one that signs and carries on privately, gains an edge.",
"Enforcement is the core of the point. Agreements between rivals tend to work when each side can verify the others, and critics of a ban argue that verification is hard here. Without it, each party has to trust the rest, and the careful ones are the most likely to hold back, which leaves the field to those who do not.",
"The strongest reply is that hard is not impossible, and that treating the race as fixed helps make it so. Supporters of a ban point out that the alternative to coordination is not safety but the same race without limits, so an imperfect agreement may still be better than none. The disagreement is partly about feasibility and partly about whether the cost of an imperfect ban, holding back the careful, is worth its chance of binding the others."],
'x4':[
"This reply does not argue that extinction is impossible. It argues that attention and money are limited, and that the loudest warnings concern a scenario resting on untested assumptions about future systems, while people are already affected by bias, job disruption and deepfakes.",
"It also makes a claim about motive: that talk of takeover can flatter the industry by making its products sound world-changing. That is a claim about incentives, not evidence about the risk itself, and the critic can fairly answer that a motive to exaggerate is compatible with a real risk. The sturdier part of the reply is the priority argument, that a risk can be taken seriously without displacing work on harms that are already documented.",
"The strongest reply is that the two concerns are not rivals and can be worked on at the same time; the next move takes that up. Read charitably, the reply is a claim about priorities, not about whether the scenario is possible. Whether attention really works as a fixed budget is something readers can weigh for themselves."]},
'never':{
'n4a':[
"This reply accepts part of the charge and defends the practice. Refusing to reargue a question case by case is how many people hold serious commitments, and the examples given (vegetarianism, not crossing a picket line, not buying from a brutal regime) are positions many people respect. A bright line saves effort, resists the pressure to explain away one exception after another, and tells others what the person will not do.",
"It also moves the question. If bright lines can be legitimate, calling one 'moral purity' settles nothing; what matters is whether the line is in the right place. A line against all AI use could be drawn too wide, which the next reply presses, but that takes an argument about AI's specific harms, not a general objection to lines.",
"A skeptic of bright lines can answer that a line can be principled and still wrong, because it is only as good as the facts behind it. The reply does not deny that. It asks for the debate to be about where the line sits."],
'n4a1':[
"There are two different claims inside 'never use AI'. One is a personal commitment: 'I won't use it.' The other is a rule for everyone: nobody should, and people who do are doing wrong.",
"The first needs only the person's own reasons, and it can be respected like any other conscience-based refusal. The second has to show that ordinary use is itself wrong, not just that parts of the industry are, and the other replies in this debate dispute that at each step (training data, labor, energy). Critics of this reply can say that some harms, such as using creators' work without consent, are tied to the product itself.",
"Either way, separating the two claims makes the disagreement easier to handle: people can respect a personal refusal while still arguing about whether it should be a universal rule."],
'n5a':[
"This reply separates explaining a view from answering it. Showing that a belief is held for reasons of group identity says why people hold it, not whether it is false. The same test applied to the other side finds identity there too, and pro-AI identity runs just as hot. If identity discredited a view, it would discredit both.",
"It adds a practical point: describing the objection as identity lets a reader skip the strongest version of it, the boycott argument that using a product pays for and normalizes practices the person objects to. Testing a view against its best form says more than testing it against its loudest form.",
"A defender can answer that the study in the parent suggests many opponents would not change their minds with evidence, which bears on how much weight the view deserves in public debate. The reply allows that, and grants that the loud version is often described accurately. Its claim is only that the description is not a rebuttal."]}}
for th,d in B.items():
    f=f'data/threads/{th}.json'; raw=open(f).read(); t=json.loads(raw)
    for n in t['nodes']:
        if n['id'] in d:
            n['body']=d[n['id']]; w=sum(len(p.split()) for p in d[n['id']]); print(n['id'],w)
            if n['id']=='n5a': n['tk']=n['tk'].replace("than against the fear.","than against the caricature.")
    open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
