import json,glob
B={
'cn2':[
"This reply answers the question of whether AI could be conscious and whether it would matter. The parent says that if an AI could have experiences, how we build and use it would become a moral question about the AI itself, not just about us.",
"The reply says treating AI as conscious has its own risks. It says research finds the public increasingly willing to credit AI with feelings, even as the science leans the other way, and that this can deepen emotional dependence on AI and be exploited by companies.",
"The reply below says dismissing it has risks too: if some future systems can suffer, it says building them carelessly at enormous scale would be a moral disaster we'd struggle to notice."],
'e6a':[
"This reply answers the claim that AI's electronic waste is small next to the total. The parent says one modeling study, covering only large language models, estimates generative AI could add 1.2 to 5 million tonnes of e-waste in total from 2020 to 2030, while the world produced about 62 million tonnes of e-waste in 2022 alone.",
"The reply says it could grow hundreds of times over in seven years. It says the same study estimates generative-AI e-waste could rise from about 2,600 tonnes in 2023 to between 400,000 and 2.5 million tonnes a year in 2030, if no waste-reduction steps are taken, that fast chip advances make older hardware obsolete quickly, and that the authors present their numbers as modeled estimates of the potential scale, not measurements.",
"The reply below says reuse and recycling could cut a large share of it. It says the authors say keeping data-center equipment in use longer, reusing parts and recycling could cut e-waste by 16% to 86%, depending on how many of these steps are adopted."],
'n2b':[
"This reply answers the question 'Which harm justifies never?'. The parent says every specific harm on this map (energy, water, bias, jobs, deepfakes) has a fix that stops short of never using AI, such as pricing, siting rules, audits, liability and help for displaced workers, and that 'never' needs a harm that no fix can reach.",
"The reply says the catastrophic risk can't be fixed later. It says that if advanced AI could become uncontrollable, the cautious move is to not fuel the race at all, and that every user is demand that justifies building the next, bigger model.",
"The reply below says caution argues for rules on building AI, not on using it. It says the risk comes from training ever more powerful systems, which a few labs and governments decide, that one person skipping a chatbot doesn't slow that down, and that supporting safety rules might."],
'fa4':[
"This reply answers the claim that freeing people from drudgery is humane. The parent says machines took over backbreaking and repetitive labor before, and that if AI does the same for tedious mental work, people get more time for relationships and meaningful work.",
"The reply says that in one Japanese care home, robots added work and cut hands-on contact. It says automating tasks doesn't always free time, that Japan has pushed care robots for two decades, and that a researcher's field study of one care home found the robots added work for staff and cut into the hands-on contact that made the job meaningful.",
"The reply below says that, used well, machines give carers more time for people. It says a study of about 860 Japanese nursing homes found that adopting robots came with more care workers and nurses, not fewer, and that in the US, AI note-taking cut the share of clinicians reporting burnout from about 52% to 39% in a month."],
'tr2':[
"This reply answers the claim that you can't trust what AI says. The parent says AI states false things with confidence, that courts worldwide have issued about 700 decisions dealing with AI-invented citations, most of them in 2025, and that more than 220 US federal cases involving them appeared in the first three months of 2026 alone.",
"The reply says it's getting better at checking itself. It says newer systems search the web, link their sources and reason before answering, that invented answers have become less common on many tests, and that some models now say 'I don't know' instead of guessing.",
"The reply below says links can be wrong too. It says models sometimes cite real pages that don't say what they claim, and that in a 2025 test of eight AI search tools, more than 60% of answers about news articles were wrong, usually delivered with confidence and a citation."],
'h1a':[
"This reply answers the claim that AI companions help lonely people. The parent says that for some people, a responsive companion is better than isolation.",
"The reply says some products are designed to hook vulnerable users. It says that by the end of 2025 there were at least 10 lawsuits against OpenAI and Character.AI, including wrongful-death claims involving teenagers, and that Kentucky became the first state to sue a chatbot company, alleging its bots were deliberately built to foster emotional attachment.",
"The reply below says companies and lawmakers are responding. It says Character.AI and Meta have barred minors from their AI chatbots, and that California and New York have passed laws on companion chatbots."],
'bb3b1':[
"This reply answers the claim that it's mostly paid for with profits, not debt. The parent says that unlike 2008, a pop wouldn't cascade through lenders, and that the biggest AI spenders are among the most profitable companies in history, paying mostly from their own cash flow.",
"The reply says the borrowing is growing fast. It says bond issuance by the biggest cloud companies jumped from about $20 billion in 2024 to $109 billion in 2025, and that more is going through off-balance-sheet deals (borrowing arranged so it stays off the companies' own books) with private credit funds, which the Bank for International Settlements has called 'shadow borrowing'.",
"The reply below says these are some of the safest borrowers there are. It says the big spenders mostly carry A to AA credit ratings, so the bond part of this borrowing is mostly investment-grade, not the shaky lending that brought down banks in 2008, and that off-balance-sheet private-credit deals are not covered by those ratings."],
'hp2':[
"This reply answers the claim that AI doom talk is marketing. The parent says warnings that AI could end the world make the technology sound more powerful, help big labs argue only they can be trusted with it, and distract from harms happening now.",
"The reply says present and future risks aren't rivals. It says testing, audits and liability help with both today's harms and tomorrow's, and that real incidents, like a state-backed group using an AI agent for cyber-espionage, show the capabilities are already dangerous.",
"The reply below says to regulate the harms we can see. It says concrete harms like fraud and deepfakes can be handled with existing law, and that speculative extinction scenarios are a poor basis for sweeping rules."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
