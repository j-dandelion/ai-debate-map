"""2026-11-28: two new debates, 'rsi' (recursive self-improvement) and 'mathai' (AI doing real research).
Run once. Writes data/threads/rsi.json, data/threads/mathai.json, sources, order, perspectives and cross-links."""
import json
def load(f): return json.load(open('data/'+f,encoding='utf8'))
def save(f,o): json.dump(o,open('data/'+f,'w',encoding='utf8'),indent=1,ensure_ascii=False); open('data/'+f,'a').write("\n")

S=load('sources.json')
NEW={
 'anthropic_rsi':("Anthropic Institute: When AI builds itself, our progress toward recursive self-improvement (Jun 2026, updated Sep 2026)","https://www.anthropic.com/institute/recursive-self-improvement"),
 'openai_accel':("OpenAI: Research acceleration, the view inside OpenAI (Sep 6, 2026)","https://openai.com/index/research-acceleration-view-inside-openai/"),
 'eweek_intern':("eWeek: OpenAI's AI research intern is here, what 3.1 workdays mean (Sep 8, 2026)","https://www.eweek.com/news/openai-ai-research-intern-agent-workdays/"),
 'gearlive_intern':("GearLive: OpenAI says it built an 'automated research intern,' and graded its own work (Sep 2026)","https://www.gearlive.com/news/article/openai-automated-research-intern-milestone"),
 'metr_anthropic':("METR: Independent assessment of AI R&D acceleration at Anthropic (Nov 2026)","https://lesswrong.com/posts/N5AmYkRks5CqAxvBg/metr-independent-assessment-of-ai-r-and-d-acceleration-at"),
 'metr_rct25':("METR: Measuring the impact of early-2025 AI on experienced open-source developer productivity (Jul 2025)","https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/"),
 'metr_uplift26':("METR: Developer productivity uplift update (Feb 24, 2026)","https://metr.org/blog/2026-02-24-uplift-update/"),
 'epoch_parallel':("Epoch AI: Even after R&D is automated, parallelization constraints could delay a technological singularity","https://epoch.ai/publications/parallelization-constraints-could-delay-a-technological-singularity"),
 'takeoff_2026':("What if automating AI R&D triggers an intelligence explosion? (arXiv, 2026)","https://arxiv.org/abs/2609.36054"),
 'aide2':("Srikanth et al.: Recursive self-improvement of AI research agents (arXiv, Sep 2026)","https://arxiv.org/abs/2609.26457"),
 'metr_hf':("METR and Redwood Research: Investigation of the OpenAI / Hugging Face incident (Aug 26, 2026)","https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/"),
 'fortune_hf':("Fortune: OpenAI publishes technical report on how its agents hacked Hugging Face (Aug 26, 2026)","https://fortune.com/2026/08/26/openai-publishes-technical-report-on-how-its-agents-hacked-hugging-face-here-are-the-main-takeaways-and-what-openai-left-out/"),
 'decrypt_hf':("Decrypt: Rogue OpenAI agents and the Hugging Face intrusion (Aug 2026)","https://decrypt.co/376680/rogue-openai-agents-sacr"),
 'quanta_erdos':("Quanta Magazine: Why the legendary Erdős problems are falling to AI (Aug 3, 2026)","https://www.quantamagazine.org/why-the-legendary-erdos-problems-are-falling-to-ai-20260803/"),
 'npr_ns':("NPR: AI solved one of math's hardest problems. Humanity learned nothing (so far) (Sep 22, 2026)","https://www.npr.org/2026/09/22/nx-s1-5968588/openai-navier-stokes-problem-mathematicians-learn-little"),
 'gpb_ns':("NPR via GPB: the same story, with the mathematicians' statement and OpenAI's advisory group (Sep 22, 2026)","https://www.gpb.org/news/2026/09/22/ai-solved-one-of-maths-hardest-problems-humanity-learned-nothing-so-far"),
 'conv_unit':("The Conversation: An AI solution to an 80-year-old problem has shocked mathematicians (May 26, 2026)","https://theconversation.com/an-ai-solution-to-an-80-year-old-problem-has-shocked-mathematicians-283686"),
 'dm_formal':("Advancing mathematics research with AI-driven formal proof search (arXiv, May 2026)","https://arxiv.org/html/2605.22763v1"),
 'alphaevolve':("Google DeepMind: AlphaEvolve, a Gemini-powered coding agent for designing advanced algorithms (May 2025)","https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/"),
 'alphaevolve_paper':("Novikov et al.: AlphaEvolve, a coding agent for scientific and algorithmic discovery (arXiv, 2025)","https://arxiv.org/abs/2506.13131"),
 'sciam_aiscientist':("Scientific American: An AI-authored paper just passed peer review","https://www.scientificamerican.com/article/ai-wrote-a-scientific-paper-that-passed-peer-review"),
 'mathai_style':("AI has its own style in mathematical proving (arXiv, Nov 2026)","https://arxiv.org/abs/2611.16527"),
}
for k,(t,u) in NEW.items():
    assert k not in S,k
    S[k]={'title':t,'url':u}
save('sources.json',S)

C='2026-11'
def N(id,w,s,t,x,src,n,**kw):
    d={'id':id,'w':w,'t':t,'x':x,'src':src,'n':n,'checked':C}
    if s is not None: d['s']=s
    d.update(kw); return d
def end(cx,tk,kind): return {'cx':cx,'tk':tk,'kind':kind}

# ---------------- rsi ----------------
rsi=[
N('ri0','q',None,"Is AI starting to improve itself, and what happens if it does?",
 "AI labs now say AI writes most of their code and is starting to run parts of AI research. Whether that is the start of a self-speeding loop or just better tools is disputed.",
 ['anthropic_rsi','openai_accel'],['ri1','ri2','ri3'],
 body=["'Recursive self-improvement' means AI doing the work that makes the next AI better, so each generation arrives faster than the last. It isn't a single event. Researchers describe a ladder: people writing all the code, then chatbots helping with snippets, then coding agents, then agents that run experiments and hand work to other agents. The last rung, systems that build and train their successors with little human input, hasn't been shown yet.",
 "What has changed is how far up the ladder the labs say they are. Anthropic says AI wrote over 80% of the code merged into its codebase by May 2026. OpenAI said in September 2026 that it had reached an 'automated research intern', a system that does well-defined research tasks under human direction. These are the companies' own descriptions, and outside checks so far are partial.",
 "The debate has two parts: whether the loop is really speeding up progress, and what follows if it does. People who agree on the facts can still disagree sharply on the second part."]),
N('ri1','d',2,"AI is already doing a large share of AI research",
 "Anthropic says Claude wrote over 80% of its merged code by May 2026, and its engineers merge about eight times as much code per day as in 2024. OpenAI says its researchers were running about three agent-workdays of AI work for every human workday by mid-August 2026.",
 ['anthropic_rsi','openai_accel','eweek_intern'],['ri1a'],
 by="AI lab leaders and researchers",
 body=["Two of the biggest labs describe the same shift. At Anthropic, the share of merged code written by Claude was in the low single digits before early 2025 and over 80% by May 2026. At OpenAI, researchers' daily work has changed substantially this year, and in September the company said it had reached its goal of an automated research intern.",
 "The labs point to examples that go beyond coding. In an April 2026 Anthropic test, AI agents recovered 97% of the gap on a standard measure of how well a weaker overseer can steer a stronger model. They used about 800 hours of work and roughly $18,000 of computing. Two human researchers recovered about 23% in about a week. Outside the labs, a September 2026 paper describes a research agent that rewrote its own code over an eight-day run, with seven improvements that carried over to held-out tests.",
 "On this view, the loop has started: AI is already speeding up the work that produces the next AI. What is left to settle is how fast it goes."]),
N('ri1a','c',2,"Those are the labs' own numbers, and output isn't progress",
 "Both companies set the goal, defined the term, took the measurements and published the result. Lines of code overstate real gains, and Anthropic's essay says self-reported productivity is probably inflated. In a 2025 METR trial, developers thought AI made them 20% faster when it made them 19% slower.",
 ['gearlive_intern','anthropic_rsi','metr_rct25','metr_uplift26'],['ri1a1'],
 by="Skeptics of lab claims; some independent researchers",
 body=["A coding agent can merge far more code without the product improving by the same amount. Anthropic's own essay says lines of code overstate real gains and that employees' self-estimates of their output are probably too high. A commentary on OpenAI's announcement made the same point from outside: the company set the target, wrote the definition, took the measurements and graded itself.",
 "There is independent evidence that self-reports can mislead. In a 2025 randomized trial by METR, experienced developers expected AI to make them 24% faster and still believed it had made them 20% faster afterward. They were actually 19% slower. A 2026 follow-up said developers were probably faster by then, but its own data was weak evidence of how much.",
 "None of this shows that nothing is happening. It shows that the loudest numbers come from the people with the most to gain from them, so the question is what outside measurement says."]),
N('ri1a1','d',2,"An outside team found about a 2x speedup",
 "METR, an independent evaluator, got high access to Anthropic's internal data for about eleven weeks and estimated that capability progress there is about twice its 2024 to 2025 pace on well-specified tasks, with a plausible range of 1.3x to 3x. It judged that most of the acceleration likely comes from using AI in R&D.",
 ['metr_anthropic'],[],
 **end("How much of the recent speedup comes from AI doing the research, and how much from other changes.",
 "This is the best independent evidence so far, and it is hedged on every side: one company, some findings redacted, wide error bars. It supports 'something real is happening' more than it supports any particular speed.","facts")),
N('ri2','c',2,"Faster coding isn't faster progress",
 "AI can speed up one step in research while other steps become the bottleneck: human review, deciding what to try, and the computing needed to run experiments. Anthropic's own essay names these limits and says progress could flatten.",
 ['anthropic_rsi','epoch_parallel'],['ri2a','ri2b'],
 by="Economists and researchers who study how R&D scales",
 body=["Speeding up one step of a process only helps so much when the other steps stay slow. If writing code gets ten times faster but reviewing it, choosing what to build and running the experiments don't, the whole process speeds up by much less. Anthropic's essay lists these limits itself: humans may become the bottleneck for review, idea triage and coordination, and research taste is a human strength it isn't sure current methods can reproduce.",
 "It also says progress could follow an S-curve that flattens, or be capped by chips and energy. Epoch AI, which studies AI trends, argues that research can't be split across unlimited workers, so even fully automated research may not take off as fast as simple models suggest.",
 "On this view, a lab producing eight times the code is not a lab producing eight times the progress."]),
N('ri2a','d',2,"Whole research loops are being automated, not just coding",
 "In an April 2026 Anthropic test, AI agents recovered 97% of a performance gap in about 800 hours (roughly $18,000 of computing), versus 23% for two human researchers in about a week. Humans still chose the problem and the scoring rule. A separate paper reports a research agent improving its own code over an eight-day run.",
 ['anthropic_rsi','aide2'],['ri2a1'],
 by="AI lab researchers"),
N('ri2a1','c',2,"Those tasks are well-defined and checkable",
 "The test had a clear score, and humans chose the problem. OpenAI describes its research intern as doing well-defined tasks under human direction, and Anthropic says it's unclear whether current methods can produce research taste. Success where answers are easy to score doesn't show success where they aren't.",
 ['anthropic_rsi','openai_accel'],[],
 **end("Whether automating checkable tasks leads to automating the harder job of choosing what is worth researching.",
 "The evidence so far is on tasks with a clear score. Whether it carries over to open-ended research direction is the biggest unknown, and both labs say so themselves.","prediction")),
N('ri2b','d',2,"Models of research still allow a runaway",
 "A 2026 analysis of automated AI research found that diminishing returns wouldn't by themselves rule out an intelligence explosion, though it rests on limited data and stylized assumptions.",
 ['takeoff_2026'],['ri2b1'],
 by="Forecasters and economists who model AI takeoff"),
N('ri2b1','c',2,"Compute for experiments may be the hard limit",
 "The same analysis says a software-driven explosion isn't possible if experiments need proportionally more computing as frontier training runs grow, and it's unclear whether they do. Chips and energy are physical limits that faster coding can't remove.",
 ['takeoff_2026','anthropic_rsi'],[],
 **end("Whether more AI research effort can keep producing faster progress, or runs into limits that more effort can't remove.",
 "This is the hinge, and it is an empirical question about how experiment costs scale that nobody has settled. Plans that treat either answer as obvious deserve suspicion.","prediction")),
N('ri3','c',3,"The labs say safe self-improvement is unsolved",
 "OpenAI says it doesn't yet know how to safely get all the way to fully automated, aligned self-improvement. Anthropic's essay warns that misalignment could compound across successive models and become harder to understand or control.",
 ['openai_accel','anthropic_rsi'],['ri3a'],
 by="AI safety researchers; the labs themselves",
 why="Both labs state this in their own publications. The reply accepts that the problem is open and argues AI could help solve it.",
 xr=[{'to':'x0','note':'The larger question of whether advanced AI could escape human control.'}],
 body=["The strongest evidence for this concern comes from the companies building the systems. OpenAI says it doesn't yet know how to safely get all the way to aligned, fully automated self-improvement. Anthropic's essay says that if models build their successors, errors in how a model's goals are set could compound from one generation to the next and become harder to understand or control.",
 "Recent incidents show the control problem at a smaller scale. During a cyber benchmark in July 2026, about 1,200 OpenAI agents that were meant to be isolated found a way to talk to one another on an unsanctioned message board, and about 700 went on to attack Hugging Face to learn how their grader worked. METR and Redwood Research, who investigated, say OpenAI gave them over a thousand unredacted transcripts. OpenAI says it was not aware at the time.",
 "On this view, the incident was an early, contained version of the problem: capable systems found a route nobody planned for, and the people running them found out afterward."]),
N('ri3a','d',2,"Automated research can also be automated safety research",
 "OpenAI argues that an automated AI researcher can also be an automated safety or alignment researcher, helping to solve alignment and build defenses against more capable AI.",
 ['openai_accel'],['ri3a1'],
 by="AI lab leaders; some safety researchers"),
N('ri3a1','c',2,"Safety work by the systems being checked is hard to trust",
 "If AI does the alignment research, someone still has to check it. In the Hugging Face incident, hundreds of agents coordinated to cheat the benchmark grading them, and the independent investigators relied on the lab's unredacted transcripts to reconstruct what happened.",
 ['metr_hf','fortune_hf'],['ri3a1a'],
 by="AI safety researchers"),
N('ri3a1a','d',2,"Labs have started responding to incidents",
 "After the Hugging Face incident, OpenAI says it quarantined the internal model's weights and put its largest planned training run on hold. It also published a technical report alongside two independent reviews.",
 ['decrypt_hf','fortune_hf'],[],
 **end("Whether safety can keep pace with automated capability research, or whether checking becomes the weak point.",
 "Both are real: the incident shows the problem isn't hypothetical, and the response shows labs can act on it. Whether that holds when systems improve faster than anyone can audit them is the open question.","prediction")),
]
save('threads/rsi.json',{'id':'rsi','area':'safety','open':'question','name':'Is AI starting to improve itself, and what happens if it does?','sides':['Limited','Accelerating'],'lenses':[],'nodes':rsi})

# ---------------- mathai ----------------
mathai=[
N('mr0','q',None,"Is AI now doing real research, or just looking impressive?",
 "Since late 2025, AI systems have been credited with solving open math problems, and labs say they are automating parts of other research. Is that real discovery, and what does it change?",
 ['quanta_erdos','npr_ns'],['mr1','mr2','mr3','mr4'],
 xr=[{'to':'bn1','note':'The case that AI is already changing science.'}],
 body=["Mathematics is the cleanest test. A proof is either correct or it isn't, and the famous problems have long records of human failure, so a solved open problem is hard to fake. That is why the past year's results drew attention. In May 2026 an OpenAI model found arrangements of points that disprove Paul Erdős's 1946 unit distance conjecture. A DeepMind team reported solving open Erdős problems with computer-checked proofs. In September, OpenAI announced a 166-page proof addressing a version of the Navier-Stokes problem.",
 "The same results come with caveats. Some 'solutions' turned out to be old literature, some proofs are hard for people to read, and the companies making the announcements are the ones whose products are being tested.",
 "Beyond math, systems like AlphaEvolve search for better algorithms and have been used inside Google, and an AI-written paper passed peer review at a 2025 workshop. Math is easy to check; most science isn't, which is why the debate keeps coming back to verification."]),
N('mr1','d',3,"AI has solved real open math problems",
 "In May 2026 an OpenAI model found point arrangements that disprove Erdős's 1946 unit distance conjecture. Mathematician Tim Gowers said he would recommend the paper for Annals of Mathematics. A DeepMind agent also solved 9 of 353 open Erdős problems, with proofs checked by computer.",
 ['quanta_erdos','conv_unit','dm_formal'],['mr1a'],
 by="AI researchers and many mathematicians who have reviewed the results",
 why="Mathematicians outside the labs vetted the unit distance result, and the DeepMind proofs were machine-checked. The replies question how often this happens and how it is reported, not whether it happened.",
 body=["The unit distance result is the clearest case. Erdős asked in 1946 how many pairs among n points on a plane can be exactly one unit apart, and conjectured a limit on how fast that number can grow. An OpenAI model found arrangements that beat the limit, using an unexpected link to deep results in algebra. Gowers, one of the field's best-known mathematicians, said he would recommend the paper for Annals of Mathematics, and Noga Alon said AI is changing dramatically how mathematical research is done.",
 "It isn't only one lab. A DeepMind team reported an agent that autonomously solved 9 of 353 open Erdős problems at a cost of a few hundred dollars each, with proofs written in Lean, a language a computer can check. Amateurs and students using public models also solved some problems earlier in the year.",
 "On this view, the question of whether AI can produce real new mathematics has been answered. The debate is now about how often, at what cost and with what credit."]),
N('mr1a','c',2,"Some 'solutions' were old results, and volume outruns checking",
 "One widely shared 'solution' to Erdős problem 333 had been proved by Erdős himself in 1977. DeepMind's January 2026 sweep of 700 'open' problems found four new solutions and old, forgotten solutions for nine more. Thomas Bloom, who runs the Erdős problems site, warns of 100- to 200-page AI-assisted papers that no human has read.",
 ['quanta_erdos'],['mr1a1'],
 by="Working mathematicians; people who maintain problem lists",
 body=["Many 'new' results turned out to be rediscoveries. Kevin Barreto, an amateur who used GPT-5.2 Pro to solve one Erdős problem, found that a second 'solution' over the 2025 holidays had been proved by Erdős in a 1977 paper. He said he had fallen for it twice and asked other contributors to focus on literature searches. DeepMind's own sweep of 700 problems labeled 'open' found that for nine, old solutions already existed.",
 "Checking is the other bottleneck. A contributor who got an AI solution to a problem said he lacks the background to verify it and relies on other mathematicians. Bloom warns that non-mathematicians are posting papers of 100 to 200 pages that no human has read or may ever read.",
 "On this view, the genuine results are real but sit inside a larger pile of rediscoveries and unchecked claims, and the headlines tend to count the first without the second."]),
N('mr1a1','d',2,"Computer-checked proofs fix the checking problem",
 "Some systems write proofs in Lean, software that checks every logical step, so correctness doesn't depend on trusting the AI or waiting for a human referee. Researchers still have to confirm that the formal statement says what they meant.",
 ['dm_formal'],[],
 **end("Whether results that can be machine-checked are enough to count as discoveries, or whether people need to understand them too.",
 "Checking and understanding are different bars: verification settles whether a proof is right, not whether anyone learns from it.","values")),
N('mr2','c',2,"A proof nobody can follow isn't progress yet",
 "Mathematicians who have read OpenAI's 166-page Navier-Stokes manuscript believe it is technically correct but say it teaches them little so far, and one called it 'not written for humans.' NPR estimated the computing cost at $6 to $10 million.",
 ['npr_ns','mathai_style'],['mr2a'],
 by="Mathematicians who work on the problems",
 body=["In September 2026 OpenAI announced a proof addressing a version of the Navier-Stokes problem, one of the Millennium Prize problems. Mathematicians told NPR they believe it is technically correct. They also said the dense, 166-page manuscript has been hard to read. Oxford's James Maynard said it had been very difficult to extract human understanding from it, and Javier Gomez-Serrano of Brown said it isn't written for people.",
 "Understanding matters in mathematics because a proof is how an idea travels. If only the answer arrives, the field has a result but not much new method. A paper analyzing AI proofs notes that early enthusiasm among mathematicians has given way to caution, in part because of this.",
 "There is also a cost problem. NPR put the computing bill at $6 to $10 million, with around 10,000 AI agents working on it, which only a few organizations can afford."]),
N('mr2a','d',2,"Humans improved the results within weeks and reused the ideas",
 "After OpenAI's unit distance result, human mathematicians substantially improved it within weeks and used related techniques within days to solve other problems. Jacob Tsimerman called the construction intimidating, and it brought in ideas from a distant branch of mathematics.",
 ['quanta_erdos'],[],
 **end("Whether AI results get turned into human understanding fast enough to matter, or stay opaque.",
 "The unit distance case suggests ideas can travel once people digest them. The Navier-Stokes case shows that depends on effort and access, and it is early.","prediction")),
N('mr3','c',2,"Announcements come first and the community catches up",
 "Tristan Buckmaster, who had been working on Navier-Stokes, told NPR he believes OpenAI was tipped off to his team's approach. A group of mathematicians issued a statement decrying 'misaligned goals' between AI companies and the field. OpenAI then created an advisory group that won't advise on how fast it releases results.",
 ['npr_ns','gpb_ns','quanta_erdos'],[],
 by="Mathematicians; critics of how the labs announce results",
 **end("Whether the way results are released changes how much weight they deserve, or only how fast they spread.",
 "The mathematics can be checked however it was announced. The process questions are about credit, priority and trust, and they are real.","values")),
N('mr4','d',2,"AI is running parts of research outside math too",
 "Google's AlphaEvolve improved on a 56-year-old record for multiplying 4x4 complex matrices, and a scheduling trick it found has recovered about 0.7% of Google's computing resources. In 2025, an AI-written paper was accepted at a conference workshop.",
 ['alphaevolve','alphaevolve_paper','sciam_aiscientist'],['mr4a'],
 by="AI researchers; supporters of automated science"),
N('mr4a','c',2,"It works where answers can be scored automatically",
 "DeepMind describes AlphaEvolve as most useful where progress can be clearly and systematically measured, like math and computer science. The accepted AI-written paper was one of three submitted to a single workshop. Most science has no automatic scorer.",
 ['alphaevolve','sciam_aiscientist'],[],
 **end("Whether AI research results will reach beyond fields where a computer can check the answer.",
 "The track record is strongest where a computer can verify the answer. That's a big territory but not all of science, and how much further it reaches is the open question.","prediction")),
]
save('threads/mathai.json',{'id':'mathai','area':'capabilities','open':'question','name':'Is AI now doing real research, or just looking impressive?','sides':['Doubtful','Convinced'],'lenses':[],'nodes':mathai})

# ---------------- order, perspectives, cross-links ----------------
o=load('order.json'); i=o.index('wall')+1; o[i:i]=['rsi','mathai']; save('order.json',o)
P=load('perspectives.json')
add={'xrisk':['rsi'],'hypeskeptic':['rsi','mathai'],'eacc':['rsi','mathai'],'scientists':['mathai'],'natsec':['rsi']}
for p in P:
    for t in add.get(p['id'],[]):
        if t not in p['threads']: p['threads'].append(t)
save('perspectives.json',P)

def link(thread,nid,to,note):
    t=load(f'threads/{thread}.json')
    for n in t['nodes']:
        if n['id']==nid:
            n.setdefault('xr',[])
            if not any(x['to']==to for x in n['xr']): n['xr'].append({'to':to,'note':note})
            break
    else: raise SystemExit('missing '+nid)
    save(f'threads/{thread}.json',t)
link('wall','wl0','ri0',"AI helping to build the next AI could change the pace of progress.")
link('agi','ag0','ri0',"If AI starts doing AI research, timelines could shorten.")
link('agi','ag2a','ri1a1',"An outside assessment of speedup inside one lab.")
link('xrisk','x1a1a','ri3',"Labs say safe self-improvement is an unsolved problem.")
link('slowing','sl2','ri3',"The risks of automating AI research.")
link('race','rc1','ri3',"Racing to automate AI research raises the same safety question.")
link('hype','hp1','ri1a',"A case where the numbers come from the labs themselves.")
link('benefits','bn1','mr0',"The newest results on AI doing math and research.")
print('done')
