import json,glob
B={
'fa3':[
"This reply answers the claim that AI threatens human dignity and the meaning of work. The parent says work gives many people purpose, skill and a place in their community, and that treating all of that as costs to automate away makes life less human.",
"The reply says most people don't find meaning in their jobs. Only about one in five employees worldwide is engaged at work, according to Gallup's 2026 report, and it says that for many people a job is a paycheck, with meaning coming from family, community and pursuits outside it.",
"The reply below says losing work hurts far more than losing pay. Decades of research find that unemployment lowers life satisfaction several times more than the lost income alone explains, through lost structure, status and contact with other people."],
'n1a1':[
"This reply answers the claim 'Fine: never use generative AI'. The parent says that, read charitably, this means chatbots and image generators built on scraped work and sold by a few companies, and that narrowing the claim makes it much easier to defend.",
"The reply says even generative AI has uses that are hard to call wrong: a blind person getting a photo described, a non-native speaker drafting a work email, a security team finding bugs before attackers do. It says 'never' still has to say all of those are wrong.",
"The reply below says the harm is in what your use supports. It says the claim isn't that describing a photo is evil, but that every use adds demand, data and revenue for companies whose practices are the problem, and that in a boycott the item you buy isn't what's wrong; who you're paying is."],
'au1a':[
"This reply answers the claim that predicting well can require real modeling. The parent says that to predict well you have to keep track of what's going on, that Anthropic's interpretability research found a model planning a rhyme several words ahead before writing the line, and that top systems now reach gold-medal level on Math Olympiad problems.",
"The reply says planning a rhyme isn't understanding the world. Models still make mistakes nobody who understood the topic would make, invent facts confidently, and fail on small variations of problems they otherwise ace, and it says a model can learn to score well on a test without the skill the test is meant to measure.",
"The reply below says people also fail in odd ways. Humans make predictable mistakes too, and we don't conclude they understand nothing, and it says the useful question is what a system reliably does, not whether its insides work like ours."],
'su2':[
"This reply answers the claim that it's fine if AI eventually replaces us. The parent says some AI researchers argue that handing the future to smarter AI is the next step in evolution, and that Richard Sutton says we should not resist this 'succession' but embrace it.",
"The reply says nobody asked the other 8 billion people. A small group of technologists is openly discussing handing the future to AI, and it cites Vox's 2026 report on an invite-only 'Worthy Successor' symposium attended by people from major AI labs and policy think tanks.",
"The reply below says it's a philosophical view, not a plan. Asking what a good future without humans would look like isn't the same as causing one, and it says most advocates argue it's coming anyway and should go well."],
'ac2':[
"This reply answers the claim that AI is an accessibility breakthrough. The parent says blind and low-vision people use apps like Be My AI to read mail, check labels and describe their surroundings on demand, without waiting for a human volunteer.",
"The reply says on-demand AI can become the excuse to withdraw human help. The same instant, cheap help can be used to justify cutting the human support it replaces, and it says disability advocates worry that cheap AI will be used to cut human support workers, interpreters and caregivers.",
"The reply below says to fight the cuts, not the tool. It says the danger is in budget decisions, not in assistive technology, and that disabled people should have both options."],
'gs1':[
"This reply answers the claim that AI is built on the Global South, for the Global North. The parent says poorer countries supply cheap labeling work and data, while the computing power, profits and decisions stay in a few rich countries, and cites a 2025 Oxford study finding only 32 countries host AI data centers, with US and Chinese companies running over 90% of them.",
"The reply says it helps poorer countries leapfrog. AI tools reach anyone with a phone, Microsoft's data shows people in the Global South use AI more for education and learning than people in the North, and it says cheap open models have helped it spread.",
"Two replies below respond to it. One says the gap is widening, not closing: by mid-2026, Microsoft measured AI use at 28.8% of working-age people in the Global North versus 16.2% in the South. The other says access doesn't answer consent, citing Māori groups who objected when OpenAI released its Whisper speech model with their language included, without their say."],
'a1a1':[
"This reply answers the point that photography took decades to spread and still needed a skilled operator, while generative tools turn out passable work in seconds for almost nothing, trained on the work of the artists they now compete with.",
"The reply says high-end work is doing fine. On Upwork, earnings for high-value writing contracts rose after generative AI arrived, and it says it's the cheap, repetitive work that dropped.",
"The reply below says cheap work is how artists get started. It says the small gigs are the apprenticeship, and that if they disappear, fewer people ever reach the high end."],
'hl2':[
"This reply answers the claim that AI catches cancers doctors miss. The parent says that where AI supports clinicians rather than overriding them it can help patients, so alleged misuse in one case is a case for oversight, not a ban, and it cites a Swedish trial of more than 100,000 women in which mammograms read with AI support found more cancers without more false alarms.",
"The reply says mental-health chatbots can do harm. Outside doctor-supervised screening there is often no such oversight, and health AI can do harm. In 2025, Illinois banned AI from providing therapy, following restrictions in Nevada and Utah, citing harmful advice given to vulnerable people.",
"The reply below says many people have no therapist at all. With long waitlists and high costs, some people find chatbots helpful between sessions or in place of them, and it says bans don't create more therapists."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
