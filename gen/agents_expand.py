import json
S=json.load(open('data/sources.json'))
S.update({
 "tc_openai_inj":{"title":"TechCrunch: OpenAI says AI browsers may always be vulnerable to prompt injection attacks (Dec 22, 2025)","url":"https://techcrunch.com/2025/12/22/openai-says-ai-browsers-may-always-be-vulnerable-to-prompt-injection-attacks/"},
 "aol_inj":{"title":"Fortune via AOL: OpenAI says AI browsers like ChatGPT may never be fully secure from prompt injection (Dec 2025)","url":"https://www.aol.com/finance/openai-says-ai-browsers-chatgpt-161050241.html"},
 "unite_inj":{"title":"Unite.AI: OpenAI admits AI browsers may never be fully secure (Dec 2025)","url":"https://www.unite.ai/?p=230264"},
 "metr_horizon":{"title":"METR: Measuring AI ability to complete long tasks (Mar 2025)","url":"https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/"},
})
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False)
f='data/threads/agents.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
D['aq1']['x']+=" Measured capability is rising too: in METR's March 2025 analysis, the length of software tasks agents can complete at 50% reliability, measured by how long humans take, had doubled about every seven months since 2019. That is a measure of task difficulty, not of how long an agent works unattended, and 50% reliability means failing half the time."
D['aq1']['src'].append("metr_horizon")
D['aq0']['n'].append('aq3')
C="2026-11"
t['nodes'].extend([
 {"id":"aq3","w":"c","s":2,"t":"Agents can be hijacked by what they read","x":"Agents act on content they read, and that content can hide instructions in web pages, documents or emails. In December 2025 OpenAI wrote that prompt injection is unlikely to ever be fully solved, comparing it to scams and social engineering on the web, and the UK's National Cyber Security Centre warned that such attacks may never be totally mitigated.","src":["tc_openai_inj"],"n":["aq3a"],"checked":C},
 {"id":"aq3a","w":"d","s":2,"t":"Scams are managed, not eliminated, and people still use the web","x":"Phishing and fraud are never fully solved either, and people still use email and online banking. OpenAI describes a layered approach: an automated attacker that probes its own agent, fast patching, a logged-out mode, and advice to give agents specific instructions instead of broad access. The argument is that the goal is a risk smaller than the benefit, not zero.","src":["tc_openai_inj","aol_inj"],"n":["aq3a1"],"checked":C},
 {"id":"aq3a1","w":"c","s":2,"t":"The safe settings remove much of the point","x":"OpenAI says wide latitude makes it easier for hidden or malicious content to influence an agent. Following its own advice (limit access, avoid vague 'do whatever is needed' instructions, use logged-out modes) cuts the convenience that makes agents attractive, which one summary of its guidance says reduces the product's appeal. The more an agent can do, the more one hidden instruction can cost.","src":["aol_inj","unite_inj"],"n":[],"cx":"Whether agents can be made safe enough without giving up the broad access that makes them useful.","tk":"Narrow, supervised agents are safer and less useful; broad ones are the reverse. Where the right point sits depends on the task: low-stakes errands tolerate more risk than anything touching money or private data.","kind":"values","checked":C},
])
json.dump(t,open(f,'w'),indent=1,ensure_ascii=False)
