import json,glob
B={
'bb3':[
"This reply answers the question of whether AI is a financial bubble and what happens if it pops. The parent says Big Tech's 2026 capital spending runs to hundreds of billions of dollars, that in early November 2026 a sharp sell-off pulled the Nasdaq into correction territory, and that some AI chip and power stocks were down 20% to 60% from their 2026 peaks.",
"The reply says that if it pops, people who never bet on AI pay too. It says the biggest cloud companies were set to spend about $800 billion in 2026, that one estimate puts tech investment at around a third of US economic growth this year, that tech stocks are a huge share of the index funds in retirement accounts, and that utilities are building power for data centers that may never come.",
"Three replies below respond to it. One says busts leave useful infrastructure behind, one says it's mostly paid for with profits, not debt, and one says ratepayers are getting protections."],
'ds1':[
"This reply answers the question of whether to tell people when you've used AI. The parent says disclosure sounds obviously right, but research shows it comes at a cost.",
"The reply says honesty means saying so. It says people care how a message was made, especially a personal one, and that studies find most people never suspect a personal message was written by AI, so staying quiet can mislead them.",
"The reply below says disclosing gets you punished. It says that across 13 experiments with more than 5,000 participants, people trusted those who disclosed AI use less, even when the use was appropriate, and that this pushes people to hide it."],
'b2':[
"This reply answers the claim that AI bakes in discrimination. The parent says models trained on human data repeat human bias in hiring, lending and policing.",
"The reply says models have gotten much better. It says labs test for bias now, and that newer models do better on those tests.",
"The reply below says they're better on the tests they're trained for. It says standard tests catch obvious bias, that subtler bias in one specific use, like a particular employer's screening process, only shows up when you test in that setting, and that every model in one 2025 benchmark showed some bias."],
'ab2b1':[
"This reply answers the claim that abundance breaks up power instead of feeding it. The parent says that when a capability gets cheap, it stops being a moat, that the price of a given level of AI performance has fallen about 13 times a year, and that open models anyone can download trail the best closed ones by about four months.",
"The reply says cheap tools can still come with concentrated ownership. It says the internet made information nearly free and a few platforms still came to dominate it, that running the newest, most capable AI models is getting more expensive, not less, and that historians of technology find gains were shared only where workers and voters forced it.",
"The reply below says open models keep up, so no one owns the frontier for long. It says open models have held roughly the same four-month gap behind the newest frontier models, and that once a capable model is released, anyone can run it, adapt it and build on it, permanently."],
'fa3a':[
"This reply answers the claim that most people don't find meaning in their jobs. The parent says only about one in five employees worldwide is engaged at work, according to Gallup's 2026 report, and that for many people a job is a paycheck, with meaning coming from family, community and pursuits outside it.",
"The reply says losing work hurts far more than losing pay. It says decades of research find that unemployment lowers life satisfaction several times more than the lost income alone explains, through lost structure, status and contact with other people.",
"The reply below says to replace the structure, not the job. It says income and security can be provided other ways, which covers part of the harm, while structure and status would have to be rebuilt elsewhere, and it cites Finland's national basic-income trial, in which recipients were more satisfied with their lives and felt less mental strain than the control group."],
'tr2a1':[
"This reply answers the point that links can be wrong too. The parent says models sometimes cite real pages that don't say what they claim, and that in a 2025 test of eight AI search tools more than 60% of answers about news articles were wrong, usually delivered with confidence and a citation.",
"The reply says the fix is known: reward 'I don't know'. It says confident wrong answers, citations included, are partly a training problem, and that OpenAI's researchers argue models make things up because training and tests reward guessing over admitting uncertainty. It says that on one hard quiz a model trained to hold back declined 52% of questions instead of guessing, while an older one declined 1%.",
"The reply below says models are better on tests but still wrong in the wild. It says that on a 2026 benchmark of hard real-world questions, the best setup tested, Claude Opus 4.5 with web search, still got about 30% wrong, and about 60% without search, and that court filings with invented citations kept rising into 2026."],
'wl1a':[
"This reply answers the claim that scaling is running out of steam. The parent says bigger models are paying off less, good training text is running out, and some big releases, like GPT-5 in 2025, brought only modest gains on benchmarks, and that Yoshua Bengio has warned the field could hit a wall nobody foresees.",
"The reply says the length of tasks AI can finish keeps doubling. It says METR measures how long a task, in human working time, AI agents can complete on their own, and that its 2026 update found that length doubling about every four months since 2024, faster than the earlier seven-month trend.",
"The reply below says one benchmark isn't the world. It says benchmarks max out and can be gamed, that METR's tasks are mostly software, and that real-world adoption lags far behind, with most company AI pilots still showing no measurable effect on profits."],
'e1a':[
"This reply answers the claim that per use, AI is tiny. The parent says Google measured a typical Gemini text prompt at 0.24 watt-hours of electricity, less than nine seconds of TV, that Google says it cut that 33-fold in a year, and that chatting is a rounding error next to driving or heating your home.",
"The reply says a typical text prompt isn't the whole picture. It says reasoning models, image and video generation and agents running for hours use far more, and that per-prompt figures leave out training and the huge total number of prompts.",
"The reply below says the total is still small worldwide. It says that even in 2030, data centers come to just under 3% of the world's electricity, and that the International Energy Agency calls the emissions increase small for the energy sector and says it could be offset by efficiency gains that AI makes possible."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
