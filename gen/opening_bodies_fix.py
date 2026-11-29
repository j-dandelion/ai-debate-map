import json,glob
B={
'tl0':[
"This opening says responsibility belongs to the people who use a technology, not to the technology itself. The hammer example makes the point: the same object can build a house or injure someone, and we judge the person. On this view, the people who misuse AI should be blamed, not the technology or the people who use it well.",
"The claim has a practical side. If misuse is the problem, the remedy is to catch and punish misusers, and to leave ordinary users and builders alone. Supporters see it as keeping responsibility with whoever made the choice.",
"The replies add to the picture rather than replace it. One says the people who design and release a tool shape what others can easily do with it. The other says AI agents can act on their own for hours at a time, which a hammer cannot."],
'tn0':[
"This opening compares training a model to the way people learn. A person reads books, looks at art and picks up styles without paying every author or artist whose work shaped them, and people do not usually call that theft. On this view, a model that learns patterns from many works is doing the same kind of thing at a different speed.",
"The comparison matters because it frames training as learning, not copying. If it holds, the objection that models were 'built on stolen work' loses much of its force, because defenders hold that ideas and styles are not something anyone owns.",
"Critics accept that people learn from others' work and argue the comparison breaks down when the learner can absorb millions of works and then turn out competing work on demand. The reply raises the difference in scale and the harm to the original creators' market, which fair-use law also weighs."],
'hp0':[
"This opening says warnings about AI ending the world are partly a sales and positioning tactic. It makes three points: talk of world-ending power makes the technology sound more powerful, it supports the argument that only big labs can be trusted to handle it, and it pulls attention from harms happening now.",
"Each point is a claim about incentives. It does not by itself say the risk is zero; a motive to exaggerate can exist alongside a real risk. Supporters say that because the warnings can help large labs argue that only they can be trusted, the motives behind them are fair to question.",
"The replies push back in two ways. One says many worried people have nothing to sell: Geoffrey Hinton left Google to speak freely, and hundreds of scientists and public figures signed a 2025 call to ban superintelligence until it can be made safe. The other says present and future risks are not rivals, since testing, audits and liability help with both, and a reported state-backed cyber-espionage case shows the capabilities are already dangerous."],
'sm0':[
"This opening is a prediction about what happens when many people lean on the same tools. If millions of people draft, design and compose with the same few models, their work may start to converge on the same styles and ideas, and the variety that makes culture interesting may thin out.",
"The worry is about the sum, not any one piece of work. Each output can be fine and the overall effect still narrower, in the way a few dominant chains can make every town look alike. Supporters say tools that favor common patterns could pull work toward the typical.",
"The one reply argues that AI can lift individual creativity, so sameness is not a given. It cites an experiment in which writers given AI ideas produced stories rated more creative and better written, especially less experienced writers. That evidence is about individual stories, not about how varied culture is overall."],
'ar0':[
"This opening argues that using new tools has never disqualified art. Photography and Photoshop were both doubted once, and both are now accepted. On this view, what makes something art is the human choices behind it, and directing an AI involves choices: what to ask for, what to keep, what to change and when to stop.",
"The claim separates the medium from the maker. If the test is human intention and selection, then a person who shapes an AI-assisted work can be an artist in the same sense as a photographer who frames a shot.",
"The replies do not mainly dispute that choices are involved. The first points to US copyright law, where choosing among outputs is treated as different from making the work, and courts have refused to register an image an AI made on its own. The second says the choices are made among outputs from tools trained on work by artists who did not consent and were not paid."],
'au0':[
"This opening says language models only predict the next word from patterns in text, and that nothing resembling understanding sits behind that, so talk of 'intelligence' is hype. The claim is partly about how the systems work and partly about how they should be described.",
"Language models are first trained to predict the next piece of text, and supporters treat that as the whole story. They say statistics alone cannot amount to understanding, and that words like 'reasoning' and 'intelligence' mislead the public.",
"The two replies take different routes. One says that to predict well a system may have to keep track of what is going on, so the training goal does not settle what it does internally. The other says that whatever the label, working code, real security bugs found and passed exams do not change what the systems do to jobs, science or safety."],
'tu0':[
"This opening starts from a long-standing observation: one-on-one tutoring is widely described as one of the most effective ways to teach, and its cost has kept it out of reach for most students. If AI can supply a patient tutor to every student, the cost barrier falls.",
"The argument is about potential, not current use. It says the means to deliver individual attention at scale now exists.",
"The replies ask whether that potential is what is actually happening. One says a sizable share of students use chatbots to get the work done, not to learn from it; about 1 in 10 teens say they do all or most schoolwork with AI's help. The other says learning needs struggle, and that tools which remove it may weaken memory and engagement."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
