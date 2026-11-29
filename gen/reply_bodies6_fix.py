import json,glob
B={
'ab2a':[
"This reply answers the question of who gets the gains. The parent says industrialization raised living standards only after decades of upheaval and political fights over wages and hours, and that without similar policies AI's gains could pool with the people who own it.",
"The reply separates the benefit of lower prices from who earns the profits: it says cheaper services reach everyone even if owners capture the profits, the way cheap computing and phones did."],
'ar2a':[
"This reply answers the claim that AI-assisted work leans on artists who were not asked or paid. The reply says models trained only on licensed or opted-in work exist, and more are coming.",
"The reply says the question of whether AI-assisted work can be art is separate from how today's models were trained. The parent says the choices made when directing an AI are choices among outputs from tools trained on work by artists who did not consent and were not paid."],
'ac2a':[
"This reply answers the worry that cheap AI will be used to cut human support. The parent says disability advocates worry that cheap AI will be used to cut human support workers, interpreters and caregivers.",
"The reply says the danger lies in budget decisions rather than in assistive technology, and that disabled people should have both options."],
'e2a':[
"This reply answers the claim that AI could help cut emissions elsewhere by comparing what is certain with what is hoped for. The reply says the emissions are certain and happening now, while the climate benefits are hoped for and depend on who uses AI for what.",
"The reply adds that, in its words, most computing power today goes to chat, code and media rather than climate work. The parent names grid optimization, discovering new materials and better weather forecasts as the possible savings."],
'hp2a':[
"This reply answers the claim that present and future risks are not rivals. The parent says testing, audits and liability help with both today's harms and tomorrow's, and points to a state-backed group using an AI agent for cyber-espionage as evidence that the capabilities are already dangerous.",
"The reply says concrete harms like fraud and deepfakes can be handled with existing law, and that speculative extinction scenarios are a poor basis for sweeping rules."],
'kd1a':[
"This reply answers the claim that companion chatbots are not safe for kids. The parent says lawsuits allege chatbots harmed teenagers, Kentucky sued a chatbot company, and Character.AI and Meta barred minors from their AI chatbots after the scrutiny.",
"The reply contrasts homework help, coding practice and creative tools with bots designed to act like a friend or partner, and says rules can target the riskiest designs. Its title puts the point as restricting companions, not all AI."],
'ok2':[
"This reply answers the question of whether it is okay to use AI for school, work or art by taking the workplace case. The reply says that using AI for routine drafting or analysis is like using spellcheck or a calculator, as long as you take responsibility for the result and follow your employer's rules.",
"The reply sets two conditions. The first is taking responsibility for the result. The second is following the employer's rules.",
"The reply below adds that if clients or colleagues are paying for your expertise, quietly substituting AI's output for your own judgment can mislead them."],
'ok2a':[
"This reply adds a condition to the claim that using AI at work is like using any other tool. The reply says that if clients or colleagues are paying for your expertise, quietly substituting AI's output for your own judgment can mislead them.",
"The concern is honesty about what is being provided: the reply says quietly substituting AI's output for your own judgment can mislead those paying for your expertise.",
"The parent's condition is taking responsibility for the result and following employer rules. This reply adds a further condition about whose judgment the client or colleague believes they are getting."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
