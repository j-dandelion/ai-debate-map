import json,glob
B={
'hy2':[
"This reply answers the claim that AI companies are hypocrites about safety. The parent says labs warn their technology could be catastrophic while racing to build it faster, and that OpenAI restructured from a nonprofit into a for-profit public benefit company in 2025 and served subpoenas on groups that opposed the change.",
"The reply says hypocrisy would mean hiding the risks, and that the labs instead publish evidence of them. It points to research showing their own models misbehaving in tests and to shared incidents like cyberattacks, and says that is not what a cover-up looks like.",
"The reply below says self-reporting isn't oversight: companies choose what to publish, and independent testing with real access and real consequences is a different thing."],
'cr2':[
"This reply answers the question of whether AI will take a person's job and whether they should still learn skills like coding. It says most jobs are bundles of tasks, and that AI usually takes over some of the tasks in a job, not the whole job.",
"It adds that where AI works alongside people, employment is flat or rising.",
"The reply below says losing the easy tasks can still cost jobs. If AI does the routine half of five people's work, a company may only need three of them, and thinking task by task can hide job cuts."],
'm4a1':[
"This reply answers the claim that pro-AI views at least come from using the tools. The parent says enthusiasts tend to be heavy users who have seen the benefits firsthand, while many critics have never seriously tried them.",
"The reply says users overrate AI too. In METR's controlled trial, experienced developers believed AI had made them about 20% faster, and it had actually made them 19% slower, so firsthand experience comes with its own bias.",
"The reply below says larger studies do show real gains. In a study of over 5,000 customer-support agents, AI help raised issues resolved per hour by 14% on average and 34% for newer, less-skilled workers, and it says one small trial of experts on their own code doesn't settle the question."],
'su3':[
"This reply answers the claim that it's fine if AI eventually replaces us. The parent says some AI researchers argue that handing the future to smarter AI is the next step in evolution, and that Richard Sutton says we should embrace this 'succession' and not resist it.",
"The reply asks how anyone would know an AI is worthy. It says no one can currently tell whether an AI has experiences or values at all, so handing it the future would bet everything on a question nobody can answer.",
"The reply below says that is why the question needs work now. It cites Dan Faggella in IEEE Spectrum, who says the aim of his 'worthy successor' project is to widen the range of futures that AI builders and policymakers consider, including what a successor would need, before anyone builds one."],
'au2':[
"This reply answers the claim that AI is just fancy autocomplete. The parent says language models predict the next word from patterns in text, that there is no understanding behind it, only statistics, and that talk of 'intelligence' is hype.",
"The reply says the label doesn't change the impact. If the system writes working code, finds real security bugs and passes professional exams, then calling it 'autocomplete' doesn't change what it does to jobs, science or safety.",
"The reply below says labels shape how much we trust it. Calling it 'intelligent' makes people defer to it, and the 2026 International AI Safety Report warns about 'automation bias', the habit of trusting AI output without checking it."],
'a1':[
"This reply answers the claim that AI is gutting creative livelihoods. The parent says illustrators, writers, translators and voice actors are losing paid work to cheap generated content.",
"The reply says photography didn't kill painting. It says each new medium, from photography to recorded music to digital art, displaced some work but also created new forms and more creative work overall.",
"The reply below says the speed and the price are different this time. Photography took decades to spread and still needed a skilled operator, while generative tools turn out passable work in seconds for almost nothing, and they were trained on the work of the same artists they now compete with."],
'l1':[
"This reply answers the claim that AI runs on exploited workers. The parent says labeling and content moderation are outsourced to places like Kenya, and that a Time investigation found workers screening disturbing material for an OpenAI contractor for under $2 an hour.",
"The reply says those wages are good locally. It says many young people seek out these jobs because unemployment is high, and that the pay can beat local alternatives.",
"The reply below says the issue is trauma and protection, not pay rates. Workers describe lasting psychological harm, weak mental-health support, sudden layoffs and retaliation for organizing, and it says Kenya has no law regulating data-labeling work and workers have formed unions such as the Data Labelers Association."],
's1a1':[
"This reply answers the claim that writing and reasoning aren't arithmetic. The parent says writing is how people figure out what they think, and cites an MIT study in which ChatGPT users showed the weakest engagement and the worst recall of what they had written.",
"The reply says it depends how you use it. In the same MIT study, people who wrote on their own first and then used AI to revise showed strong engagement, so the reply recommends using AI as support, not as a substitute.",
"The reply below says that in practice many students use AI as a substitute. It says students hand in AI-written work, teachers can't reliably tell, and grades become a weaker signal of what students know."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
