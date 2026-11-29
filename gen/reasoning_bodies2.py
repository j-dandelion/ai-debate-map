import json
B={
'use':{
'o0':[
"The argument is about responsibility, not about whether AI is useful. It says that using a product is a form of participation in how it was made: each prompt adds to demand for computing capacity, the data the models were trained on and the work of the people who label that data. If those are harmful, the user shares in them, however small the share.",
"People already accept this logic in other places, such as avoiding goods from exploitative supply chains. The strength of the claim depends on two things: whether the underlying harms are real and tied to the product (other debates take those up: training data, labor, energy), and whether an individual's use meaningfully adds to them.",
"The replies split on exactly those points. One says refusing AI also means refusing its benefits. The other says one person's use changes nothing, and the reply to that is that the same reasoning excuses every shared harm. Complicity arguments tend to be strongest when the harm is concentrated and the user's link to it is direct, and weaker when it is spread thin."],
'o2':[
"The reply says an individual's marginal contribution is negligible: one person's prompts are a rounding error next to the energy, data and revenue involved, so refusing would not reduce harm and using does not cause it.",
"This is an argument from causal impact. It does not say the harms are imaginary; it says responsibility for them lies with decisions made by companies and governments, and a single user's choice does not move those decisions. Defenders usually add that effort is better spent on rules, pressure and informed choices about how to use the tools.",
"The next reply gives the standard answer: 'my part is too small to matter' excuses every shared harm, because everyone can say it. Whether that persuades depends on whether responsibility comes from causal impact alone, or also from taking part in a practice with others, and philosophers disagree. A defender can also reply that avoiding participation is not the only way to respond to a harm."]},
'xrisk':{
'x1a1':[
"The claim separates ability from motive. A system can be very capable at tasks and still have no aims of its own beyond the ones it is given. In that picture the danger lies with the people who direct it, which is a familiar kind of risk, and the reply says the fear of a machine that wants to survive or take power borrows from fiction and does not describe how these systems are built.",
"The critic's strongest answer, in the next reply, is that systems are being trained to pursue objectives over long tasks, so goal-directed behavior is a design choice and not a movie plot. On that view it does not matter whether the system 'wants' anything in a human sense; what matters is whether it reliably does what people intend once it is capable enough.",
"The disagreement is partly about how systems are built and partly about what counts as having a goal. Many participants on both sides accept that misuse by people is a real risk; they differ on whether there is a second, separate risk."],
'x5':[
"This reply attacks the path, not the destination. For a smarter AI to harm humanity at scale it would need power, resources and physical reach, and the reply argues that institutions, supply chains and logistics are far messier and more guarded than extinction scenarios assume. Being able to imagine the sequence does not make it plausible.",
"The argument rests on a general principle: each step in a scenario has to be possible in the real world, not just in a story. Critics answer that a system smarter than us might find routes we have not thought of, and that people have already connected AI to the real economy by choice. The two replies below take up slower ways control could be lost without any single AI taking over, and routes that need no physical robots.",
"Underneath is a burden-of-proof question. The defender says a scenario should be shown plausible before it drives policy. The critic says that when the stakes are this large, uncertainty is a reason for caution, not for dismissal."]},
'jobs':{
'j2':[
"The claim is the standard economic one. When machines make something cheaper to produce, people can buy more of it or spend the savings elsewhere, and that spending creates demand for other work, so total employment need not fall even if some tasks disappear. Cheaper services and new products are the examples given.",
"It is an argument about the economy as a whole, not about any one worker. It says nothing about whether the people who lose a job are the ones who get the new ones, how long the shift takes, or how well the new work pays. The reply to it presses on a related point: who gains from the extra output.",
"It also rests on a pattern from past automation that may or may not hold for AI, which can do many different kinds of tasks. Defenders say the pattern has held through earlier waves; skeptics say a technology that substitutes for thinking is different. Evidence from the first years of AI use is still limited."]}}
for th,d in B.items():
    f=f'data/threads/{th}.json'; raw=open(f).read(); t=json.loads(raw)
    for n in t['nodes']:
        if n['id'] in d:
            n['body']=d[n['id']]; print(n['id'],sum(len(p.split()) for p in d[n['id']]))
    open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
