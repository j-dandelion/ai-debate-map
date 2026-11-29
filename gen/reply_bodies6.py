import json,glob
B={
'ab2a':[
"This reply answers the question of who gets the gains by pointing to what reaches people through prices. The reply says that even if owners capture the profits, cheaper services reach everyone, the way cheap computing and phones did.",
"The argument is about the benefit that comes from lower prices, separate from who earns the profits. If AI makes services cheaper to produce, buyers gain whether or not they own any of the companies.",
"The parent argues that industrialization raised living standards only after decades of upheaval and political fights over wages and hours, and that without similar policies the gains could pool with owners. The reply concedes that owners may capture profits and says cheaper services still reach everyone."],
'ar2a':[
"This reply answers the claim that AI-assisted work leans on artists who were not asked or paid by pointing to a way to change the training. The reply says models trained only on licensed or opted-in work exist, and more are coming.",
"It also separates two questions. Whether AI-assisted work can be art is one question; how today's models were trained is another. On this view, fixing the training would address the parent's objection without ruling out the art form.",
"The reply does not say today's models were trained fairly. It says the objection is about training, and that training can change."],
'ac2a':[
"This reply answers the worry that cheap AI will be used to cut human support by redirecting it. The reply says the danger is in budget decisions, not in assistive technology, and that disabled people should have both options.",
"On this view, the tool and the funding decision are separate things. The same AI that someone could use as an excuse to cut interpreters or caregivers can also give disabled people help on demand, so the response is to fight the cuts and keep the tool.",
"The reply does not deny that cuts are a risk. It places the risk in how organizations spend money."],
'e2a':[
"This reply answers the claim that AI could help cut emissions elsewhere by comparing what is certain with what is hoped for. The reply says the emissions are certain and happening now, while the climate benefits are hoped for and depend on who uses AI for what.",
"It adds a point about how the computing is used today: most computing power goes to chat, code and media, not climate work. On this view, the climate uses named in the parent, such as grid optimization, new materials and better weather forecasts, are a small share of current use.",
"The reply does not say those climate uses are impossible. It says they are a promise, and the footprint is already on the books."],
'hp2a':[
"This reply answers the claim that present and future risks are not rivals by splitting them by how well they are understood. The reply says concrete harms like fraud and deepfakes can be handled with existing law, while speculative extinction scenarios are a poor basis for sweeping rules.",
"On this view, rules should follow the harms that can be seen. The reply accepts the parent's point that present harms deserve action and applies it to the concrete ones.",
"The parent argues that testing, audits and liability help with both kinds of risk, and points to a state-backed group using an AI agent for cyber-espionage as evidence that the capabilities are already dangerous."],
'kd1a':[
"This reply answers the claim that companion chatbots are not safe for kids by narrowing the target. The reply says homework help, coding practice and creative tools are different from bots designed to act like a friend or partner, and that rules can target the riskiest designs.",
"On this view, the evidence in the parent, lawsuits over harm to teenagers, a state suit against a chatbot company and the two companies that barred minors, is about companion bots, not about AI used for schoolwork or practice.",
"The reply does not dispute the parent's evidence. It argues for restricting companions without restricting all AI."],
'ok2':[
"This reply answers the question of whether it is okay to use AI for school, work or art by taking the workplace case. The reply says that using AI for routine drafting or analysis is like using spellcheck or a calculator, as long as you take responsibility for the result and follow your employer's rules.",
"The reply sets two conditions. The first is responsibility: the person stays accountable for what they deliver. The second is the employer's rules, which may allow, limit or forbid AI use.",
"The reply below says this fails if the AI's judgment is passed off as yours: if clients or colleagues are paying for your expertise, quietly substituting AI's output for your own judgment can mislead them."],
'ok2a':[
"This reply adds a condition to the claim that using AI at work is like using any other tool. The reply says that if clients or colleagues are paying for your expertise, quietly substituting AI's output for your own judgment can mislead them.",
"The concern is honesty about what is being provided. A calculator or spellcheck does not replace the judgment people are paid for, while an AI answer can, and the reply says passing it off as your own misleads the person relying on you.",
"The parent already requires taking responsibility for the result. The reply says that responsibility is not enough if the person receiving the work believes the judgment is yours."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
