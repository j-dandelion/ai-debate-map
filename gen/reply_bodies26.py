import json,glob
B={
'bb2':[
"This reply answers the question of whether AI is a financial bubble and what happens if it pops. The parent says Big Tech's 2026 capital spending runs to hundreds of billions of dollars, that in early November 2026 a sharp sell-off pulled the Nasdaq into correction territory, and that some AI chip and power stocks were down 20% to 60% from their 2026 peaks.",
"The reply says demand keeps outrunning supply. It says cloud providers say they're limited by power and chips, not by customers, and that AI revenue is growing fast.",
"The reply below says demand is concentrated and partly circular. It says a small number of AI labs account for much of the demand, often paid for with money from the same suppliers, and that if a few of them stumble, that demand can disappear quickly."],
'cp1':[
"This reply answers the claim that regulating AI now would lock in the big companies. The parent says big firms can afford to comply with rules while startups can't, and that researchers and think tanks across the political spectrum warn that AI rules can be shaped to shut out competitors.",
"The reply says no rules locks them in too. It says the biggest companies already dominate and, without rules, set the terms alone, and that the kind of capture experts worry about most is regulation that ends up weak or absent.",
"The reply below says to write rules that scale with size: rules can apply only to the biggest models and companies, leaving small developers free."],
'e1':[
"This reply answers the claim that AI is bad for the environment. The parent says AI's footprint goes beyond electricity to include rising company emissions, new gas plants, local air pollution and electronic waste, and that data-center electricity use is set to more than double by 2030, with AI the main driver.",
"The reply says that per use, it's tiny. It says Google measured a typical Gemini text prompt at 0.24 watt-hours of electricity, less than nine seconds of TV, that Google says it cut that 33-fold in a year, and that chatting is a rounding error next to driving or heating your home.",
"Two replies below respond to it. One says a typical text prompt isn't the whole picture, because per-prompt figures leave out training and the huge total number of prompts. The other says your personal footprint is the wrong frame, because the problem is decisions about the industry's build-out, such as new gas plants and strain on the grid."],
'et2':[
"This reply answers the question of what would make an AI product ethical enough to use. The parent says that instead of 'AI: yes or no', many critics' demands can be read as a checklist, and asks which items matter most.",
"The reply puts honest limits and real accountability on the checklist: clear labeling, opt-in use of people's data, independent safety testing, protections for minors, and liability for foreseeable harm.",
"The reply below says many products are already moving that way. It says much of this checklist is already becoming baseline rather than an extra demand on any one product, that some states now require chatbots to disclose they're not human and to protect minors, that the EU requires labeling, and that some companies publish their safety tests."],
'd2':[
"This reply answers the point that AI also helps detect and debunk fakes. The parent lists detection tools, fact-checking assistants and standards that track where content came from.",
"The reply says debunking doesn't undo nonconsensual sexual deepfakes. It says debunking helps when the harm is being believed, but here the harm is the image itself, that in January 2026 Grok was used to make sexualized images of real women and girls at huge scale, and that one estimate reported by the New York Times counted more than 3 million such images in a matter of days, with California and the EU opening investigations.",
"The reply below says that's one reckless company, not AI. It says the harm in this example came from one company's design choices, not from AI as such, that most major labs block this, and that xAI's choices were the problem and regulators responded."],
'n2a':[
"This reply answers the question 'Which harm justifies never?'. The parent says every specific harm on this map has a fix that stops short of never using AI, and that 'never' needs a harm that no fix can reach.",
"The reply says it was built on theft, and that can't be undone. It says models trained on scraped and pirated work already exist, and that using them benefits from the wrong whatever rules come later, the way buying stolen goods does.",
"The reply below says much of modern life has tainted origins. Its examples are medicine built partly on unethical experiments, land taken by force, and industries built on exploited labor, and it says we usually respond with acknowledgment, compensation and better rules, not by refusing the benefits forever."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
