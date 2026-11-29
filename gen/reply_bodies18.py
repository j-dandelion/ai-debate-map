import json,glob
B={
'ar1':[
"This reply answers the claim that AI-assisted art is real art. The parent says art has always used new tools, from photography to Photoshop, that what makes something art is the human choices behind it, and that directing an AI involves choices.",
"The reply says the law says the machine's part isn't yours. It says that on the law's test, choosing among outputs isn't the same as making the work, that US copyright requires a human author, and that courts refused to register an image an AI made on its own, with the Supreme Court declining to hear the appeal in 2026.",
"The reply below says work a human directs still counts. It says the Copyright Office registers AI-assisted works case by case when human authorship is clear, and that the law draws its line at AI working on its own, not at using AI."],
'm3a':[
"This reply answers the claim that treating AI differently doesn't show it's emotion. The parent says accepting trade-offs on cars or meat but refusing AI isn't evidence of fear, because the objection may rest on reasons specific to AI, and that the fix might be to care more about meat, not less about AI.",
"The reply says inconsistency shows the real motive. It says that if someone happily uses other products that burn energy and rely on exploited labor, then energy and labor probably aren't their real objection to AI.",
"The reply below says to answer the real motive. It says the real reason is often about meaning: losing a craft, being replaced, being treated as raw material. It calls those claims about values, not mistakes, and says studies find the strongest bias against AI art in people who see creativity as uniquely human."],
'ag1':[
"This reply answers the claim that human-level AI is only a few years away. The parent says lab leaders talk about AGI within years, forecasters keep moving their dates earlier, and measured capabilities keep compounding.",
"The reply says these forecasts have no track record. It says there's no agreed definition of AGI and no history of settled AGI forecasts to check anyone's accuracy against, and that RAND notes the field lacks the basic tools to calibrate these predictions.",
"The reply below says uncertain isn't the same as far off. It says the Metaculus forecasting community, about 1,900 people, puts general AI around 2030, and that you don't need a precise date to prepare."],
'sv2':[
"This reply answers the claim that AI supercharges surveillance and policing. The parent says facial recognition has led to at least 14 documented wrongful arrests in the US, mostly of Black people, after police acted on bad matches.",
"The reply says to fix how police use it, not the tool. It says the wrongful arrests happened because police treated a match as proof, and that Detroit's settlement banned arrests based only on a facial-recognition lead plus a photo lineup.",
"The reply below says rules wear down under pressure. It says policies only work if officers follow them, that many wrongful arrests happened in departments that had policies, and that some cities have banned the tools outright."],
'j1a1a':[
"This reply answers the claim that overall employment is fine so far. The parent says Yale's Budget Lab found the mix of US jobs stable for 33 months after ChatGPT came out, and that Stanford finds no sign of job loss across the whole economy.",
"The reply says to look at young workers. It says employment for 22- to 25-year-olds in the jobs most exposed to AI is about 19% below where it would otherwise be, that the gap has kept widening since 2025, and that it shows up as fewer hires rather than layoffs, so the bottom rung of the ladder is disappearing.",
"The reply below says the cause isn't settled. It says Danish data shows early-career jobs falling in AI-exposed occupations, but not at the firms actually adopting AI, and that the Stanford authors also say their data can't prove how much of the decline is caused by AI."],
'wr4a':[
"This reply answers the claim that governments can share the gains on purpose. The parent says that in 2026 Congress saw a token tax, a robot tax, data center taxes, and a bill to put half the stock of the biggest AI firms into a public fund paying every American about $1,000 a year, and that Alaska has paid oil dividends to residents for decades.",
"The reply says proposals aren't policy. It says none of the 2026 AI tax bills has passed and the wealth fund bill is seen as unlikely to become law, and that voluntary limits are fragile too: OpenAI dropped its cap on investor profits in 2025, though its nonprofit kept a stake now worth about $130 billion.",
"The reply below says ideas become policy when pressure builds. It says Social Security, the minimum wage and the weekend all started as proposals that couldn't pass, and that interest in sharing AI's gains now crosses party lines, even though the two sides disagree about the form it should take."],
'bb3a1':[
"This reply answers the claim that busts leave useful infrastructure behind. The parent says that after the dot-com crash most of the fiber laid by bankrupt telecoms sat unused and then carried the streaming and cloud era, and that overbuilt AI capacity would get cheaper for everyone in the same way.",
"The reply says chips age in years and fiber in decades. Fiber in the ground lasts decades, while it says Nvidia releases a new chip generation every year or so and the biggest cloud companies spread chip costs over about six years, a gap that critics like investor Michael Burry say flatters their profits.",
"The reply below says older chips keep earning. It says chips don't stop working when a newer model comes out and instead move to cheaper tasks, and that Nvidia says A100s it shipped six years ago are still running at full use."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
