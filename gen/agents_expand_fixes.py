import json
S=json.load(open('data/sources.json'))
S['openai_atlas']={"title":"OpenAI: Continuously hardening ChatGPT Atlas against prompt injection attacks (Dec 22, 2025)","url":"https://openai.com/index/hardening-atlas-against-prompt-injection"}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False)
f='data/threads/agents.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
D['aq1']['x']=D['aq1']['x'].replace("had doubled about every seven months since 2019.","had doubled about every seven months since 2019 (METR's own page now says this reflects the data at publication and points to a newer task suite).")
D['aq3']['x']=D['aq3']['x'].replace("warned that such attacks may never be totally mitigated.","warned that such attacks may never be fully mitigated, advising professionals to reduce risk and impact instead.")
D['aq3']['src']=["tc_openai_inj","openai_atlas"]
D['aq3a']['x']="Phishing and fraud are never fully solved either, and people still use email and online banking. OpenAI describes layered safeguards: an automated attacker that probes its own agent, a rapid-response loop for patching, a logged-out mode, and advice to give agents specific instructions instead of broad access. It says its aim is to materially reduce real-world risk over time and raise the cost of exploitation. The argument is that the goal is a risk smaller than the benefit, not zero."
D['aq3a']['src']=["openai_atlas","tc_openai_inj","aol_inj"]
D['aq3a1']['x']="OpenAI says wide latitude makes it easier for hidden or malicious content to influence an agent. Its own advice is to limit access, avoid vague 'do whatever is needed' instructions and use logged-out modes. One summary of that guidance (Unite.AI) says following it reduces the product's appeal, though OpenAI also says narrow tasks make attacks harder, not impossible. The more an agent can do, the more one hidden instruction can cost."
D['aq3a1']['src']=["openai_atlas","aol_inj","unite_inj"]
D['aq3a1']['tk']="Narrower, more closely scoped agents expose less to a hidden instruction but do less for the user; broader ones do more and expose more. Where the right point sits depends on the task: low-stakes errands tolerate more risk than anything touching money or private data."
json.dump(t,open(f,'w'),indent=1,ensure_ascii=False)
