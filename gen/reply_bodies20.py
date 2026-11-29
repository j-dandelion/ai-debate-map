import json,glob
B={
'mr4':[
"This reply answers the question of whether AI is now doing real research, or just looking impressive. The parent says that since late 2025 AI systems have been credited with solving open math problems, and that labs say they are automating parts of other research.",
"The reply says AI tools are finding results in computing and machine learning too. It says Google reports that its AlphaEvolve system found a scheduling trick that has recovered about 0.7% of Google's computing resources, and a faster way to multiply 4x4 complex matrices, the first improvement in that setting in 56 years, and that in 2025 an AI-written paper received passing reviewer scores at a conference workshop.",
"The reply below says it works where answers can be scored automatically. It says DeepMind describes AlphaEvolve as most useful where progress can be clearly and systematically measured, like math and computer science, and that the AI-written paper was one of three submitted to a workshop that accepted about 70% of papers, with humans picking the topic and the three papers, and it was withdrawn afterward."],
'su2a':[
"This reply answers the claim that nobody asked the other 8 billion people. The parent says a small group of technologists is openly discussing handing the future to AI, and cites Vox's 2026 report on an invite-only 'Worthy Successor' symposium attended by people from major AI labs and policy think tanks.",
"The reply says it's a philosophical view, not a plan. It says asking what a good future without humans would look like isn't the same as causing one, and that most advocates argue it's coming anyway and should go well.",
"The reply below says calling it inevitable argues against stopping it. It says Sutton says the biggest risk to succession is fear and 'trying to control everything', and that a belief that replacement is inevitable becomes a reason to oppose safety controls."],
'op2':[
"This reply answers the question of whether the most powerful AI models should be open for anyone to download. The parent says that in 2026 a coalition of more than 270 companies argued that open-weight models are essential, and that Anthropic's CEO argued the most powerful ones carry risks that can't be undone once they're released.",
"The reply says closed models concentrate power. It says keeping the best AI behind a few companies' walls gives them enormous control, and that even Geoffrey Hinton, who has concerns, says the fight over open models is already lost.",
"The reply below says open models just move the power. It says Dario Amodei argues that releasing open weights shifts power to whoever has the most chips rather than spreading it out."],
'cr1':[
"This reply answers the opening question, 'Will AI take my job, and should I still learn skills like coding?' The parent calls it a practical question many people are asking, especially students and people early in their careers.",
"The reply says ways into many careers are shrinking. It says employment for 22- to 25-year-olds in the jobs most exposed to AI is about 19% below where it would otherwise be, that recent computer science graduates had about 7% unemployment, among the highest of any major, and that computer science enrollment fell in 2025.",
"The reply below says skilled people who use AI are still in demand. It says computer science graduates still earn some of the highest starting salaries and rarely end up in jobs that don't need their degree, that freelancers with AI skills earn more, and that the skill isn't worthless, the bar has moved."],
'hp1':[
"This reply answers the claim that AI doom talk is marketing. The parent says warnings that AI could end the world make the technology sound more powerful, help big labs argue only they can be trusted with it, and distract from harms happening now.",
"The reply says many of the worried have nothing to sell. It says Geoffrey Hinton left Google to speak freely about the risks, and that hundreds of scientists and public figures signed a 2025 call to ban superintelligence until it can be made safe, which the heads of the biggest labs didn't sign.",
"The reply below says sincere worry can still serve big companies. It says researchers have documented how appeals to danger and national interest get used to justify rules that favor big companies, and that good intentions don't prevent that."],
'b1a':[
"This reply answers the claim that humans are biased too, and AI can be audited. The parent says you can test a model on thousands of cases and fix it, and that you can't audit a hiring manager's gut.",
"The reply says it could be audited, but mostly isn't. It says that apart from one New York City law, there's no requirement for independent audits of hiring AI, and that in one study people given an AI's recommendations copied its biases.",
"The reply below says to require audits: it says the fix is rules, not giving up a tool that could end up fairer than people."],
'm2a':[
"This reply answers the claim that AI really is unlike most nuanced issues. The parent says four things come together here: harm imposed on people who didn't agree to it, a very fast rollout, a focus on work people tie to who they are, and control held by a few companies, and that people tend to draw hard lines when all four show up together.",
"The reply says accepted technologies had all four too. It says cars brought pollution and road deaths on people who didn't choose them, spread fast, wiped out the carriage trades and were dominated by a few firms, and that we regulated cars instead of refusing them.",
"The reply below says regulating is what most critics want. It says most critics aren't asking for a ban but for rules like the ones cars got, that about half of Americans are more concerned than excited and 37% are equally both, and that the hard line comes mostly from a loud online minority."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
