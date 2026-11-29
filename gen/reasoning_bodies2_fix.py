import json
def setb(th,nid,paras):
    f=f'data/threads/{th}.json'; raw=open(f).read(); t=json.loads(raw)
    for n in t['nodes']:
        if n['id']==nid: n['body']=paras; print(nid,sum(len(p.split()) for p in paras))
    open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
setb('use','o0',[
"The argument is about responsibility, not about whether AI is useful. It says that using a product is a form of participation in how it was made: each prompt adds to demand for computing capacity, the data the models were trained on and the work of the people who label that data. If those are harmful, the user shares in them, however small the share.",
"Some people apply similar reasoning to goods from supply chains they consider exploitative. The claim depends on two things: whether the underlying harms are real and tied to the product (other debates take those up: training data, labor, energy), and whether an individual's use meaningfully adds to them. How much responsibility a user carries is disputed: some say it depends on how directly the user is tied to the harm, others that any link counts.",
"The replies raise different objections. One says refusing AI also means refusing its benefits. The other says one person's use changes nothing, and the reply to that is that the same reasoning excuses every shared harm."])
setb('use','o2',[
"The reply says one person's use is a rounding error next to the energy, data and revenue involved, so, on this view, one person's refusal would barely change how much harm occurs.",
"This argument does not need to deny the harms; it claims only that a single user's choice makes almost no difference to how much of them occurs.",
"The next reply gives the standard answer: 'my part is too small to matter' excuses every shared harm, because everyone can say it. Whether that persuades depends on whether responsibility comes from the difference one person's use makes, or also from taking part in a practice with others, and philosophers disagree. A defender can also reply that avoiding participation is not the only way to respond to a harm."])
setb('xrisk','x1a1',[
"The claim separates ability from motive. A system can be very capable at tasks and still have no aims of its own beyond the ones it is given. In that picture the danger lies with the people who direct it, which is a familiar kind of risk, and the reply says the fear of a machine that wants to survive or take power borrows from fiction and does not describe how these systems are built.",
"A reply argues that labs are training systems to pursue objectives over long tasks, so an AI acting toward goals would be a design choice, not a movie plot. On that view it does not matter whether the system 'wants' anything in a human sense.",
"The disagreement is partly about how systems are built and partly about what counts as having a goal. The reply below disputes the claim that the only danger is human misuse, arguing that labs are deliberately building AI that pursues goals."])
setb('xrisk','x5',[
"This reply attacks the path, not the destination. For a smarter AI to harm humanity at scale it would need power and resources, and the reply argues that institutions, supply chains and logistics are far messier than the scenarios assume. Being able to imagine the sequence does not make it plausible.",
"The argument rests on a general principle: each step in a scenario has to be possible in the real world, not just in a story. Critics answer that a system smarter than humans might find routes people have not anticipated. The two replies below argue that humans could lose control without any single AI taking over, and that dangerous routes need no physical robots.",
"Underneath is a burden-of-proof question. The defender says a scenario should be shown plausible before it drives policy. The critic's side says that when the stakes are this large, uncertainty is a reason for caution, not for dismissal."])
setb('jobs','j2',[
"The claim draws on an argument economists make about past automation. When machines make something cheaper to produce, people can buy more of it or spend the savings elsewhere, and that spending creates demand for other work, so total employment need not fall even if some tasks disappear. Cheaper services and new products are the examples given.",
"It is an argument about the economy as a whole, not about any one worker. It says nothing about whether the people who lose a job are the ones who get the new ones, how long the shift takes, or how well the new work pays. The reply presses on who gains from the extra output, for example the owners of the businesses and equipment involved, rather than workers.",
"It also rests on a pattern from past automation that may or may not hold for AI, which can do many different kinds of tasks. How well this applies to AI is still debated."])
