import json,glob
B={
'd1a1':[
"This reply answers the claim that elections were never the main harm from AI fakes. The parent says the damage showed up somewhere else: recorded deepfake fraud losses reached about $3.7 billion, and 89% of that came in 2025 and 2026.",
"The reply says fraud existed before AI. It says scammers used phones and email long before deepfakes, and that AI is just a new tool for an old crime.",
"The reply below says that making a crime cheaper matters. A convincing clone of your boss's or your child's voice used to be out of reach for small-time scammers, and it says making a harm cheap and easy to scale is a real moral responsibility for whoever makes the tool."],
'ar2':[
"This reply answers the claim that AI-assisted art is real art. The parent says art has always used new tools, from photography to Photoshop, that what makes something art is the human choices behind it, and that directing an AI involves choices.",
"The reply says the 'human choices' still lean on artists who weren't asked. It says the choices made when directing an AI are choices among outputs from tools trained on work by artists who didn't consent and weren't paid, so the work isn't wholly the human's own, and it adds that the tools now compete with those same artists.",
"The reply below says to fix the training, not the art form. It says models trained only on licensed or opted-in work exist and more are coming, and that whether AI-assisted work can be art is a separate question from how today's models were trained."],
'j1a1':[
"This reply answers the claim that automation hasn't created enough new work lately, and not for the same people. The parent says the research behind a 1940 figure also finds that since 1980, automation has displaced work faster than new work has been added, and that the new jobs went to high-paid professionals and low-paid service workers, which hollowed out the middle.",
"The reply says overall employment is fine so far, and that the AI era hasn't repeated that pattern. It says Yale's Budget Lab found the mix of US jobs stable for 33 months after ChatGPT came out, and that Stanford finds no sign of job loss across the whole economy.",
"The reply below says to look at young workers. It says employment for 22- to 25-year-olds in the jobs most exposed to AI is about 19% below where it would otherwise be, with the gap widening since 2025, and that it shows up as fewer hires rather than layoffs."],
'n2a1':[
"This reply answers the claim that AI was built on theft, and that can't be undone. The parent says models trained on scraped and pirated work already exist, and that using them benefits from the wrong whatever rules come later, the way buying stolen goods does.",
"The reply says much of modern life has tainted origins. Its examples are medicine built partly on unethical experiments, land taken by force, and industries built on exploited labor, and it says we usually respond with acknowledgment, compensation and better rules, not by refusing the benefits forever.",
"The reply below says that, unlike those cases, the scraping is still going on. It says most creators haven't been paid and the companies are still racing to collect more, and that it's easier to justify 'never' against a harm that's still going on than against one in the past."],
'kd1':[
"This reply answers the question of whether kids should use AI. The parent says about 64% of US teens use chatbots, and that many parents don't know it: only 51% of parents think their teen does.",
"The reply says companion chatbots aren't safe for kids. It says lawsuits allege chatbots harmed teenagers, Kentucky sued a chatbot company, and Character.AI and Meta barred minors from their AI chatbots after the scrutiny.",
"The reply below says to restrict companions, not all AI. It says homework help, coding practice and creative tools are different from bots designed to act like a friend or partner, and that rules can target the riskiest designs."],
'n3a1':[
"This reply answers the claim that 'never use AI' is a picket line, not a philosophy. The parent says that in many creative communities it works like a strike, which only has leverage if nobody crosses the line, and that the line is absolute because it's a group's bargaining position, not because each use was weighed and judged evil.",
"The reply says strikes have demands and an end date. A picket line says what would bring it down, like better wages or conditions, while it says 'never' sets no conditions, so it can't win anything.",
"The reply below says many critics do have demands: consent before training, payment for creators, opt-in data, labels on AI content, and protections for workers. It says that when a product meets them, plenty of critics soften, and that 'never' is shorthand for the demands."],
'd1':[
"This reply answers the claim that AI floods the world with fakes. The parent lists deepfake scams, fake news, cloned voices and nonconsensual sexual images.",
"The reply says the election fear hasn't materialized. It says the 'fake news' part of the worry has not shown up where it was most feared, that in 2024 AI's measurable effect on elections was small, and that changing many minds at once is hard, with cheap edits and ordinary lies doing more damage than deepfakes.",
"The reply below says elections were never the main harm. It says the damage showed up somewhere else: recorded deepfake fraud losses reached about $3.7 billion, and 89% of that came in 2025 and 2026."],
'e1a1':[
"This reply answers the claim that a typical text prompt isn't the whole picture. The parent says reasoning models, image and video generation and agents running for hours use far more, and that per-prompt figures leave out training and the huge total number of prompts.",
"The reply says the total is still small worldwide. It says even in 2030, data centers come to just under 3% of the world's electricity, and that the International Energy Agency (IEA) calls the emissions increase small for the energy sector and says it could be offset by efficiency gains that AI makes possible.",
"The reply below says 'could be offset' is carrying a lot. It says those offsets depend on adoption choices that haven't been made yet, that natural gas is expanding now to meet data-center demand, and that a small share that grows about 15% a year is still a real addition."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
