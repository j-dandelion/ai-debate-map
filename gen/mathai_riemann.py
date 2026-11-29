import json
CK="2026-11"
S=json.load(open('data/sources.json'))
S.update({
 "alpoge_note":{"title":"Levent Alpöge: note announcing a proof of the Riemann hypothesis made with Claude (Nov 20, 2026)","url":"https://alpo.ge/remark.pdf"},
 "lean_rh":{"title":"Lean FRO and Mathlib Initiative: Lean verification of the Riemann Hypothesis, joint statement (Nov 21, 2026)","url":"https://leanprover-community.github.io/blog/posts/riemann-hypothesis"},
 "sutherland_rh":{"title":"Andrew Sutherland (MIT): RH Lean proof, verification files (Nov 2026)","url":"https://math.mit.edu/~drew/grh/"},
 "rubinstein_rh":{"title":"Michael Rubinstein (Waterloo): an independent check of the Lean proof of RH and GRH (Nov 21, 2026)","url":"https://mrubinst.github.io/grh-lean-verification/"},
 "nature_rh":{"title":"Nature: Mathematicians astounded by AI and human-written proofs of iconic Riemann hypothesis (Nov 20, 2026)","url":"https://www.nature.com/articles/d41586-026-03812-7"},
 "quanta_rh":{"title":"Quanta Magazine: As mathematicians race to verify AI Riemann proof, a human proof emerges (Nov 20, updated Nov 24, 2026)","url":"https://www.quantamagazine.org/update/169569/"},
 "conv_rh":{"title":"The Conversation: The riemann hypothesis, AI and a proof no human can read (Nov 23, 2026)","url":"https://theconversation.com/the-sacred-object-in-mathematics-the-riemann-hypothesis-ai-and-a-proof-no-human-can-read-297276"},
 "newsci_rh":{"title":"New Scientist: Mathematicians are amazed by 'holy grail' proof of Riemann hypothesis (Nov 20, 2026)","url":"https://www.newscientist.com/article/2600235-mathematicians-are-amazed-by-holy-grail-proof-of-riemann-hypothesis"},
 "ahm_statement":{"title":"Association for Human Mathematics: statement on the announced proof of the Riemann Hypothesis (Nov 20, 2026)","url":"https://www.ahmath.org/statements"},
 "sernau_grh":{"title":"Luke Sernau: short Lean 4 proof of the Generalized Riemann Hypothesis, README (Nov 25, 2026)","url":"https://github.com/lsernau/grh-lean"},
 "sutherland_short":{"title":"Andrew Sutherland (MIT): shorter GRH Lean proof, verification files (Nov 26, 2026)","url":"https://math.mit.edu/~drew/shortgrh"},
 "tao_polymath":{"title":"Terence Tao's blog: G.R.H. Polymath, guest post by Sahay, Sawin and Silberman (Nov 24, 2026)","url":"https://terrytao.wordpress.com/2026/11/24/g-r-h-polymath/"},
 "clay_rules":{"title":"Clay Mathematics Institute: rules for the Millennium Prize Problems","url":"https://www.claymath.org/millennium-problems/rules"},
 "vakil_masullo":{"title":"Ravi Vakil, Math 216 blog: Hurried announcement: Alessandro Masullo GRH (Nov 20, updated Nov 22, 2026)","url":"https://math216.wordpress.com/2026/11/20/hurried-announcement-alessandro-masullo-grh/"},
 "kcl_ns":{"title":"King's College London: OpenAI's Navier-Stokes proof called into question (Oct 27, 2026)","url":"https://www.kcl.ac.uk/news/openais-navier-stokes-proof-called-into-question"},
 "arxiv_ns":{"title":"Navier-Stokes lost in translation: why Lean verification of AI autoformalisation does not guarantee correct natural language proofs (arXiv 2610.08144, Oct 2026)","url":"https://arxiv.org/abs/2610.08144"},
 "loeffler_stoll":{"title":"David Loeffler and Michael Stoll: Formalizing zeta and L-functions in Lean (arXiv 2503.00959, 2025)","url":"https://arxiv.org/abs/2503.00959"},
})
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False)

def N(id,w,s,t,x,src,n,body,**k):
    d={"id":id,"w":w,"t":t,"x":x,"s":s,"src":src,"n":n}
    d.update(k); d["checked"]=CK; d["body"]=body; return d

new=[
N("mr5","d",3,"A computer-checked proof of the Riemann hypothesis was announced on Nov 20",
 "Levent Alpöge, a mathematician at Anthropic, announced on Nov 20, 2026 that he and Claude had found a proof of the Riemann hypothesis, released as about 17 million lines of Lean code. On Nov 21 the Lean FRO and the Mathlib Initiative, which develop Lean and its main math library, certified that both the statement and the proof are correct. (Anthropic makes Claude, and Claude helped draft this map; see the note on this debate.)",
 ["alpoge_note","lean_rh","sutherland_rh","nature_rh","clay_rules"],["mr5a","mr5b","mr5c"],
 [
 "On November 20, 2026, Levent Alpöge posted a four-page note and a library of about 17 million lines of Lean code. Lean is a programming language in which a computer checks every step of a mathematical proof. He wrote that he had, working with Claude, found a proof of the Riemann hypothesis, a long-standing claim about the zeros of the zeta function, which is tied to how prime numbers are spread out. Nature and Quanta describe him as a mathematician at Anthropic, which makes Claude. His note says a readable version does not exist yet, and that he chose to release only the Lean code.",
 "The next day the Lean Focused Research Organization, which develops Lean, and the Mathlib Initiative, which maintains Lean's main math library, issued a joint statement. It says dozens of people reproduced the build, that two independent tools confirmed the theorem proved is exactly Mathlib's own statement of the Riemann hypothesis, and that several separately written proof checkers accepted the exported proof. It says they certify that both the statement and the proof are correct. Andrew Sutherland of MIT published a log showing that all 175,187 modules compiled and that the main theorems depend only on three standard logical assumptions of the system. His page says the checks were run with Claude Code.",
 "Alpöge says he guided the direction and supplied analogies while Claude did much of the technical work. The Clay Mathematics Institute's rules for its prize problems require publication in a qualifying outlet, at least two years since publication, and general acceptance by mathematicians. The replies below ask what the checks leave out."],
 by="Alpöge; the Lean FRO and Mathlib Initiative; mathematicians who reran the checks",
 why="Dozens of people reported rebuilding the proof, several separately written checkers accepted it, and the statement was compared with a definition that already existed in Lean's math library. The replies concern what these checks leave out, not whether they passed."),

N("mr5a","c",2,"Nobody can yet say why it works",
 "The Lean code compiles, but no one has a readable explanation. Maksym Radziwill told Quanta that a Lean proof can be valid without answering why a result is true. Daniel Litt, quoted by The Conversation, said the proof is very likely correct and that no human understands it yet. Alpöge's note says a readable version does not exist, and the Association for Human Mathematics issued a critical statement.",
 ["quanta_rh","conv_rh","alpoge_note","sernau_grh","ahm_statement"],["mr5a1"],
 [
 "This reply answers the announcement of a computer-checked proof of the Riemann hypothesis. The parent says Alpöge released about 17 million lines of Lean code and that the Lean FRO and Mathlib Initiative certified the statement and the proof.",
 "The reply says a certified proof is not yet an explained one. It cites Maksym Radziwill of NYU, who told Quanta that a Lean proof is valid whenever its symbols follow the rules, and that mathematics is meant to answer the question of why. It cites Daniel Litt, quoted by The Conversation, who said the proof is very likely correct and that no human understands it yet. It notes that Alpöge's note says a readable version does not exist, and that the README of a shorter version, by Luke Sernau, says no mathematician has read it through.",
 "The Association for Human Mathematics, in a statement dated November 20, says no human can reasonably claim to be responsible for such a document or to understand it, and that no mathematician can confirm with full certainty that it is correct. That statement is about accountability and corporate control of research, and it does not report a check of the proof. The reply below says understanding can be built after the fact, pointing to a shorter version and a proposed public effort to produce a readable proof."],
 by="Mathematicians including Radziwill and Litt; the Association for Human Mathematics",
 xr=[{"to":"mr2","note":"The general case that a proof which teaches little isn't progress yet."},
     {"to":"k0","note":"The Association for Human Mathematics argues that AI companies need democratic oversight."}]),

N("mr5a1","d",2,"Understanding can be built after the fact",
 "Luke Sernau, who credits colleagues at Anthropic and Claude, published two shorter Lean versions on Nov 25, of about 300,000 and 76,000 lines, and Sutherland reported on Nov 26 that all checks of both had finished. On Nov 24 Anurag Sahay, Will Sawin and Lior Silberman proposed a public Polymath-style project, in a guest post on Terence Tao's blog, to obtain a human-readable proof.",
 ["sernau_grh","sutherland_short","tao_polymath"],[],
 [
 "This reply answers the point that no one can yet say why the proof works. The parent cites mathematicians who say a Lean check is not an explanation, Alpöge's note that no readable version exists, and a statement by the Association for Human Mathematics.",
 "The reply says understanding can follow the proof. It says Luke Sernau, who credits colleagues at Anthropic and Claude, published two shorter Lean versions on November 25, of about 300,000 and about 76,000 lines, and that Andrew Sutherland reported on November 26 that all of his checks of both had finished. It says Sernau's README describes the result as having passed machine checks only. It says that on November 24 Anurag Sahay, Will Sawin and Lior Silberman proposed a Polymath-style project, meaning an open collaboration with many contributors, whose goals include a human-readable and understandable proof of the Riemann hypothesis and its generalization.",
 "The question this leaves open is how long the explaining takes and who does it."],
 by="Supporters of the proof; people organizing the explanation effort",
 xr=[{"to":"mr2a","note":"Another case where an opaque result was followed by explanation."}],
 cx="Whether it matters that understanding arrives after the proof and not with it.",
 tk="The gap is short if the explaining projects succeed and lasting if they don't, and it is too early to say which.",
 kind="prediction"),

N("mr5b","c",2,"A passing Lean check can still mislead",
 "Researchers at King's College London and Cambridge reported in a preprint, not yet peer reviewed, that the Lean version of OpenAI's Navier-Stokes proof does not fully match the written proof. Their point is that a passing Lean check says the Lean version holds, not that the written claim does. Thomas Bloom told New Scientist that an AI could in principle exploit a subtle undiscovered bug.",
 ["kcl_ns","arxiv_ns","newsci_rh"],["mr5b1"],
 [
 "This reply questions what the certification covers. The parent says dozens of people reproduced the build, two tools compared the theorem to Mathlib's statement, and the Lean FRO and Mathlib Initiative certified the proof.",
 "The reply says a passing Lean check and a correct claim can come apart. It cites a preprint, not yet peer reviewed, by mathematicians at King's College London and Cambridge. It says the Lean version of OpenAI's Navier-Stokes proof does not fully match the proof written for human readers, and that in one example the written proof makes a stronger claim than the Lean one. The authors say this does not show OpenAI's proof is wrong, only that checking the Lean version does not settle whether the written one is correct. The reply also cites Thomas Bloom, who told New Scientist that even after independent checks it remains possible an AI could be exploiting a subtle undiscovered bug in the code, and that he would feel more confident once human experts discuss the big picture.",
 "The reply below says the Riemann case was set up to avoid both problems."],
 by="Mathematicians who study formal verification; Thomas Bloom",
 xr=[{"to":"mr3","note":"The Navier-Stokes proof whose Lean version did not match its written version."}]),

N("mr5b1","d",2,"Here the claim being checked was fixed in advance",
 "The Lean FRO and Mathlib statement says the theorem proved was compared with Mathlib's existing definition of the Riemann hypothesis by two independent tools, and that the exported proof was checked by Lean's official checker and several others, including two that come with a formal proof that they cannot accept a false proof. The checks ran on an inert export, out of reach of any malicious code in the Lean sources.",
 ["lean_rh","sutherland_rh","loeffler_stoll"],[],
 [
 "This reply answers the worry that a passing Lean check can mislead. The parent cites a King's College London and Cambridge preprint on OpenAI's Navier-Stokes proof, where the Lean and written versions differ, and Thomas Bloom's concern about a subtle undiscovered bug.",
 "The reply says the Riemann case was set up to avoid both problems. On the statement, it cites the joint statement from the Lean FRO and Mathlib Initiative: the claim being proved is Mathlib's existing definition of the Riemann hypothesis, which has been vetted by experts, and the community added a file that states it and imports only Mathlib. Two independent tools compared the theorem proved against that file. A 2025 paper by David Loeffler and Michael Stoll describes a formal statement of the hypothesis as part of the Mathlib work. On the checkers, the joint statement says the exported proof was checked by Lean's official checking program, by two checkers, con-leche and con-ron, that come with a formal proof that they cannot accept a false proof, and by independent checkers written in other programming languages. It says the checks ran on an inert export, out of reach of any malicious code in the Lean sources.",
 "The reply does not claim the mathematics is understood. It says only that these two specific failures, a mismatched statement and a flawed checker, were addressed."],
 by="The Lean FRO and Mathlib Initiative; people who reran the checks",
 cx="Whether comparing a proof's statement with a definition that already existed is enough to show the right thing was proved.",
 tk="The check is strongest where the target statement was fixed and vetted before the proof existed, and weakest where it is written alongside the proof.",
 kind="facts"),

N("mr5c","c",2,"The announcer is a party, and the prize rules take years",
 "Alpöge works at Anthropic, which makes Claude, and announced the result days after Anthropic's initial public offering. Andrew Granville told Nature the released write-up was garbled and linked the timing to the company's falling stock value; Alpöge's note rejects that cynical reading and calls the timing horrible. Some of the independent checks were run using Claude Code, Anthropic's coding tool. Clay's prize rules require publication, two years and general acceptance.",
 ["nature_rh","quanta_rh","sutherland_rh","rubinstein_rh","clay_rules"],[],
 [
 "This reply challenges the announcement of a computer-checked proof of the Riemann hypothesis. The parent says Alpöge released about 17 million lines of Lean code, that the Lean FRO and Mathlib Initiative certified it, and that Clay's prize rules require outside acceptance.",
 "The reply says the announcer is a party to the result. It says Alpöge works at Anthropic, which makes Claude, and that Nature reports the announcement came days after Anthropic's initial public offering and that the company's valuation dropped on November 19. It says Andrew Granville told Nature that Alpöge should have prepared a clearer write-up first, called the released document garbled, and linked the timing to the stock value. It adds that Alpöge's note calls the timing horrible and says the obvious cynical view about it is false. It also points out that both Sutherland's and Michael Rubinstein's verification pages say their checks were run with Claude Code, Anthropic's coding tool.",
 "The reply does not say the checks failed. It says that who announces a result, and when, bears on how it should be received, and that Clay's rules require publication in a qualifying outlet, two years since publication and general acceptance, so the certification above does not settle the prize."],
 by="Mathematicians critical of the announcement's timing; people who study how AI companies report results",
 cx="Whether who announces a result, and when, should change how much weight it gets once outsiders have checked it.",
 tk="The checks were done by outsiders and can be rerun, so the announcer's interests matter most for credit and trust, as in the Navier-Stokes dispute above.",
 kind="values",
 xr=[{"to":"mr3","note":"Another dispute about how an AI-made result was announced."}]),

N("mr1a2","d",2,"AI also speeds up vetting",
 "Ravi Vakil, president of the American Mathematical Society, posted a human-written 940-page manuscript by Alessandro Masullo claiming a proof of the generalized Riemann hypothesis. About eight hours later he added that several people had reported problems, identified with the help of different AI models, and that all issues must be resolved before the proof is accepted.",
 ["vakil_masullo","quanta_rh"],[],
 [
 "This reply answers the claim that AI results arrive faster than people can vet them. The parent gives the case of an AI 'solution' that Erdős had already proved in 1977, and warns of long AI-assisted papers that no human has read. A sibling reply says computer-checked proofs address the checking problem.",
 "The reply says AI also helps with vetting. It cites Ravi Vakil, who posted a 940-page manuscript by Alessandro Masullo claiming a proof of the generalized Riemann hypothesis, written without AI according to Vakil. Vakil wrote that about eight hours later several people had contacted him to report problems in the proof, identified with the assistance of different AI models, and that all issues would need to be resolved to the community's satisfaction before the proof would be accepted as true.",
 "The reply offers this as one example, in which reviewers used AI models to find problems quickly in a proof that no AI wrote."],
 by="Researchers who use AI to review mathematics",
 cx="Whether AI speeds up checking about as much as it speeds up claiming.",
 tk="The same tools that fill reviewers' inboxes can also help them, and which effect is larger is not yet known.",
 kind="prediction"),

N("mr1b","c",2,"Success rates are low: 9 of 353 attempted Erdős problems",
 "In DeepMind's paper the full agent was run on all 353 formal Erdős problem statements in a public collection and solved 9. On the OEIS, a catalog of integer sequences, it proved 44 of 492 open conjectures that Gemini had translated into Lean. Most of the open problems it tried stayed open.",
 ["dm_formal"],["mr1b1"],
 [
 "This reply answers the claim that AI has solved real open math problems. The parent cites OpenAI's unit distance result, Tim Gowers's comment on it, and DeepMind's report that its agent solved 9 of 353 open Erdős problems with computer-checked proofs.",
 "The reply says the rate is low. In the DeepMind paper the full agent was run on all 353 formal statements from a public collection of Erdős problems and solved 9, so it did not solve the other 344. On the OEIS, a catalog of integer sequences, the paper reports that the agent proved 44 of 492 open conjectures, which Gemini, Google's AI model, had translated into Lean. The reply says these counts show that most of the open problems the agent tried stayed open.",
 "The reply below says low rates matter less when each success is checked and cheap."],
 by="Mathematicians and researchers who stress base rates"),

N("mr1b1","d",2,"Low rates matter less when successes are checked and cheap",
 "The paper reports a cost of a few hundred dollars per solved Erdős problem. It says experts on the team checked that each Lean statement faithfully captured the original conjecture, and that a manual review found the 44 OEIS proofs correctly formalized and previously unproven. A simpler agent solved all nine Erdős problems too, at higher cost on the harder ones.",
 ["dm_formal"],[],
 [
 "This reply answers the point that DeepMind's success rate is low. The parent says the full agent solved 9 of 353 open Erdős problems and 44 of 492 OEIS conjectures, and that most of what it tried stayed open.",
 "The reply says the paper's other details change how to read those counts. The paper reports a cost of a few hundred dollars per solved Erdős problem. It says experts on the team checked after each solve that the Lean statement faithfully captured the original conjecture, and that for the OEIS results a manual review found the 44 proved conjectures correctly formalized and previously unproven. It says the agent found proofs of Erdős problems #125 and #741(i) under one reading of the word density, which led the team to amend those statements to lower density and upper density, and that the agent still solved them afterward. It says a simpler agent, which only alternated language-model generation with Lean checking, solved all nine as well, at higher cost on the harder ones.",
 "The parent's point that most attempts failed still stands. This reply is about how to weigh the successes."],
 by="Researchers who build formal-proof agents",
 cx="Whether a low solve rate matters when each success is machine-checked and each attempt is cheap.",
 tk="A low rate and cheap, checked successes are both true, and which one matters more depends on whether the question is about a few famous results or steady output.",
 kind="values"),
]

def load(fid): return json.load(open(f'data/threads/{fid}.json'))
t=load('mathai')
by={n['id']:n for n in t['nodes']}
def addchild(p,c):
    assert c not in by[p]['n']; by[p]['n'].append(c)
addchild('mr0','mr5'); addchild('mr1','mr1b'); addchild('mr1a','mr1a2')
for n in new: assert n['id'] not in by; t['nodes'].append(n)
# overview sentence and source
b=by['mr0']['body']
old="In September, OpenAI announced a 166-page proof addressing a version of the Navier-Stokes problem."
assert old in b[0]
b[0]=b[0].replace(old,old+" On November 20, a mathematician at Anthropic announced a Lean-checked proof of the Riemann hypothesis, made with Claude.")
by['mr0']['src'].append('lean_rh')
# reverse links
for tid,xr in (('mr2',("mr5a","The Riemann hypothesis proof, where checking came before understanding.")),
               ('mr2a',("mr5a1","The Riemann hypothesis proof, with explanation efforts under way.")),
               ('mr3',("mr5b","A passing Lean check that can mislead, with the Navier-Stokes example."))):
    by[tid].setdefault('xr',[]).append({"to":xr[0],"note":xr[1]})
t['balance']=("Anthropic, maker of Claude, employs the author of the Riemann hypothesis result discussed here and is credited with it, and Claude models helped draft this map. Results announced by AI companies, including OpenAI, Google DeepMind and Anthropic, are their own accounts unless outside checks are cited, and the Riemann moves rely on outside verification pages, news reports and statements from mathematicians. Both sides of each branch are shown, and the debate ends with points on each side.")
raw=open('data/threads/mathai.json').read()
open('data/threads/mathai.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
# reverse link on k0 not added: one-way link from mr5a
for n in new:
    print(n['id'],n['w'],n['s'],sum(len(p.split()) for p in n['body']))
