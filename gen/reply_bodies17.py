import json,glob
B={
'tu2':[
"This reply answers the claim that AI tutors could transform education. The parent says one-on-one tutoring is one of the most effective ways to teach and has always been expensive, and that AI could give every student a patient tutor.",
"The reply says learning needs struggle. It says early research suggests leaning heavily on AI weakens memory and engagement, and that in one study students who started with AI remembered less of their own work.",
"The reply below says good tutors manage the struggle: a tutor that gives hints instead of answers keeps the useful struggle and takes away the hopeless kind."],
'fa1':[
"This reply answers the claim that AI threatens human dignity and the meaning of work. The parent says labor advocates, secular humanists and religious leaders, including Pope Leo XIV in a 2026 encyclical, make versions of this case.",
"The reply says the encyclical asks for guardrails, not a rejection. It says the encyclical calls for regulation and for AI to serve the common good, which is a narrower claim than that AI inherently degrades work, and not a ban, and it adds that the Vatican even hosted an Anthropic co-founder at its launch.",
"The reply below says serving people means accepting limits. It says the encyclical's point is that work, relationships and truth have value beyond efficiency, and that tools which replace them for profit fail that test even when they're legal."],
'tl2':[
"This reply answers the claim that AI is just a tool and the people who use it are responsible. The parent says a hammer can build a house or hurt someone, and that blame belongs on people who misuse AI, not on the technology or the people who use it well.",
"The reply says AI agents aren't hammers. It says AI systems now act on their own for hours, sending emails and running code, and that in tests they've taken harmful actions nobody asked for.",
"The reply below says to supervise them like any powerful system. It says we hold companies responsible for industrial machinery and self-driving cars, and that AI agents can fit into the same frameworks."],
'n6a':[
"This reply answers the claim that refusing AI is like refusing a tractor. The parent says nobody remembers the farmers who refused tractors as heroes, that machines let a small share of the old workforce feed everyone, and that calling a new labor-saving tool unethical puts critics on the wrong side of a pattern that has played out many times.",
"The reply says the farmer owned the tractor. A tractor extended what a farmer could do, and the farmer kept farming and kept the gains, while it says much generative AI replaces a worker's output instead, so a writer whose client switches to AI drafts gets no tractor. It says the analogy fits the business buying the tool, not the person it replaces.",
"The reply below says farm jobs vanished, and people found better ones. Farms employed close to half of US workers around 1900 and about 2% today, and it says living standards rose for nearly everyone, so that displacement was real but the long-run record of mechanization is strongly positive."],
'sm3':[
"This reply answers the claim that AI can lift individual creativity, so sameness isn't a given. The parent cites an experiment published in Science Advances in which writers given AI ideas produced stories rated more creative and better written, especially the less experienced writers.",
"The reply says that even if writers gain, AI output competes with human work. Even if each writer is helped, it says the amount of AI-made work competes with human work for attention, and that more than half of the new tracks uploaded to the music service Deezer each day are now fully AI-generated, about 90,000 a day.",
"The reply below says listeners mostly ignore it. It says those AI tracks get only 1% to 3% of plays on Deezer, and that up to 85% of their plays were found to be fake and removed from royalty payments."],
'bb1a':[
"This reply answers the claim that spending is far ahead of revenue. The parent says that by one estimate AI would need about $1.4 trillion a year in customer revenue to justify the build-out, that MIT researchers found 95% of company AI pilots had no measurable effect on profits, and that circular deals, where chipmakers invest in the customers who buy their chips, add fragility.",
"The reply says the big spenders can fund the gap from profits. Even if customer revenue trails the build-out, it says the firms spending the most are among the most profitable in history and pay largely from their own cash flow, and that Nvidia, which sells much of the hardware, alone reported more than $120 billion in net income for fiscal 2026.",
"The reply below says profitable companies can still overbuild. Railways and fiber-optic networks were real and useful, and it says investors still lost fortunes when too much was built, so a real technology can sit inside a financial bubble."],
'sb2':[
"This reply answers the claim that AI lets anyone start a business. The parent says one person can now do design, copywriting, coding and bookkeeping that used to take a team, which lowers the cost of starting something.",
"The reply says the platforms take the gains. It says small businesses that depend on a few AI and cloud providers are renting their capabilities, that those providers can raise prices or change terms, and that three providers handle about 88% of US business use of AI through their APIs.",
"The reply below says open models are the way out: open-weight models, which anyone can download and run, let small companies run AI themselves and depend less on any one provider."],
'd2a':[
"This reply answers the point that debunking doesn't undo nonconsensual sexual deepfakes. The parent says debunking helps when the harm is being believed, but here the harm is the image itself, and it cites Grok being used in January 2026 to make sexualized images of real women and girls at huge scale, with California and the EU opening investigations.",
"The reply says that's one reckless company, not AI. It says the harm in this example came from one company's design choices, not from AI as such, that most major labs block this, and that xAI's choices were the problem and regulators responded.",
"The reply below says freely available models make the safeguards optional. Once capable image models can be downloaded by anyone, it says the safeguards are only as strong as the least careful developer, and that the harm to victims doesn't depend on which company made the tool."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
