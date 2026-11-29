import json,glob
B={
'o1a':[
"This reply answers the claim that refusing AI means refusing its benefits too. The parent says AlphaFold won a share of the 2024 Chemistry Nobel, that an Anthropic-run AI security project reported over 10,000 serious software vulnerabilities in about a month, and that treating all AI use as complicity means turning those down as well.",
"The reply says those benefits don't come from your chatbot use. Protein folding and security scanning don't depend on anyone generating images, and it says a critic can support AI for science and still object to consumer uses that carry the harms without the big payoffs.",
"The reply below says consumer use pays for the research: money from everyday products funds the computing power and the labs that produce the breakthroughs."],
'cn1':[
"This reply answers the question of whether AI could be conscious and whether it would matter. The parent says that if an AI could have experiences, how we build and use it would become a moral question about the AI itself, not just about us.",
"The reply says today's models almost certainly aren't conscious. It cites a 2026 analysis by the research group Rethink Priorities, which weighed many theories of consciousness and found the evidence points against language models from 2024 being conscious, and it says a model saying 'I feel' is just predicted text.",
"The reply below says 'almost certainly' isn't 'certainly'. It says the same analysis found the evidence isn't decisive and that the case against language models is much weaker than the case against simpler AI, and that scientists have no agreed theory of consciousness."],
'sp3':[
"This reply answers the claim that AI slop is ruining the internet. The parent says cheap AI-made articles, videos and images are flooding search results and feeds and burying work by people, and that Merriam-Webster named 'slop' its 2025 word of the year.",
"The reply says junk content is nothing new. The web was full of low-quality 'content farm' articles long before AI, and Google's 2011 Panda update was built to push them down and affected almost 12% of searches.",
"The reply below says it now costs almost nothing to make. Content farms had to pay writers, and within a year of ChatGPT's launch, mostly AI-written articles were about 36% of new web articles, and around half since 2025."],
'e2':[
"This reply answers the claim that AI is bad for the environment. The parent says AI's footprint goes beyond electricity to include rising company emissions, new gas plants, local air pollution and electronic waste, and that data-center electricity use is set to more than double by 2030, with AI the main driver.",
"The reply says AI could help cut emissions elsewhere, offsetting some of its own footprint. It names grid optimization, discovering new materials and better weather forecasts as examples.",
"The reply below says that's a promise, not a balance sheet. It says the emissions are certain and happening now, while the climate benefits are hoped for and depend on who uses AI for what, and that most computing power today goes to chat, code and media, not climate work."],
'a2':[
"This reply answers the claim that illustrators, writers, translators and voice actors are losing paid work to cheap generated content.",
"The reply says AI opens creativity up to everyone. It says some of the lost paid work is offset by new creators, because people who can't draw, or can't afford an illustrator, can now make things.",
"The reply below says getting an output isn't the same as creating. It says many artists say the value is in the making, and that opening up a skill by training on the unpaid work of skilled people moves value from them to everyone else."],
'e1b':[
"This reply answers the claim that per use, AI is tiny. The parent says Google measured a typical Gemini text prompt at 0.24 Wh, less than nine seconds of TV, that Google says it cut that 33-fold in a year, and that chatting is a rounding error next to driving or heating your home.",
"The reply says your personal footprint is the wrong frame. It says nobody serious says one prompt is the problem, and that the problem is decisions about the industry's build-out: new gas plants, strain on the grid, and costs that can land on household power bills.",
"The reply below says to fix energy policy and not refuse AI. It says data centers should pay their own grid costs and buy clean power, and that regulators have started: in June 2026 FERC ordered grid operators to justify or reform their rates for data centers and other very large users."],
'in1a1':[
"This reply answers the claim that the effort belongs in rules, not refusal. The parent says the practical choice is between working on how AI is governed and abstaining from it, and that someone who learns AI and pushes for limits plausibly has more say in how it's used at work, at school or in their field than someone who stays out.",
"The reply says collective action, strikes included, is how some rules got made. Hollywood writers struck for 148 days in 2023, mainly over pay and residuals, with AI one of the issues. It says the contract that ended the strike treats AI-generated material as not a writer's work or source material, so it can't cut a writer's credit or pay, and that a studio can't require a writer to use AI software.",
"The reply below says few workers have a union's leverage. Just 10.0% of US wage and salary workers belonged to a union in 2025, and 5.9% in the private sector, and it says a strike works when a group can stop production, which most people who refuse AI at work or school can't."],
'e6':[
"This reply answers the claim that AI is bad for the environment. The parent says AI's footprint goes beyond electricity to include rising company emissions, new gas plants, local air pollution and electronic waste.",
"The reply says AI's electronic waste is small next to the total. One modeling study, covering only large language models, estimates generative AI could add 1.2 to 5 million tonnes of e-waste in total from 2020 to 2030, while the world produced about 62 million tonnes of e-waste in 2022 alone.",
"The reply below says it could grow hundreds of times over in seven years. The same study estimates generative-AI e-waste could rise from about 2,600 tonnes in 2023 to between 400,000 and 2.5 million tonnes a year in 2030, if no waste-reduction steps are taken, and the authors present their numbers as modeled estimates of the potential scale, not measurements."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
