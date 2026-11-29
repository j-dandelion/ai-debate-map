import json,glob
B={
'sl2':[
"This reply answers the claim that slowing AI costs lives by adding a cost on the other side. If there is even a small chance of a catastrophe, then multiplying that chance by a very large loss can make the cost of the catastrophe outweigh the benefits of moving fast.",
"The reply also points to an asymmetry: a delay postpones benefits, while a catastrophe could not be undone. Some people argue that when one mistake can be reversed and the other cannot, it is reasonable to accept the slower path even if the catastrophe is unlikely, though the parent notes that delay also costs lives.",
"How likely a catastrophe is cannot be pinned down precisely, and the next reply argues that reasoning from tiny chances of huge harms can justify almost anything."],
'sl2a':[
"This reply targets the method in the parent, not the conclusion. It says that if a tiny chance of extinction can override large, certain benefits, the same reasoning could be used against almost any activity, since nearly anything could cause some imaginable disaster.",
"A small chance can never be proven to be zero, so the reply argues there is no clear point at which to stop worrying, and calls the result paralysis.",
"The parent's side holds that the chance of a catastrophe is not negligible and that the harm could not be undone. The replies differ on whether such estimates are firm enough to act on."],
'ok3':[
"This reply says the answer depends on what you want from the work. If art matters to you as your own expression, handing the making to AI may remove the thing you care about, however good the output looks.",
"It adds a second consideration: many artists object to how the models were trained, so some people may decide against using the tools for reasons that go beyond their own expression.",
"The reply does not say using AI for art is wrong. It says the right choice differs by person and purpose. The reply below notes that some artists use AI as one tool among several, for reference, mockups or brainstorming, and do the final work themselves."],
'rc2':[
"This reply questions what winning the race would actually deliver. Being ahead does not by itself guarantee that AI is used well at home, and the harms listed elsewhere on this map happen wherever the models are built.",
"If the main problems come from how AI is used, then racing to lead addresses only part of them.",
"The reply below answers that leadership matters for another reason: the countries that lead set the norms on surveillance, speech and access, which is a reason to prefer democracies in front. The replies differ on whether the harms that matter most depend on who builds the systems or on how they are used."],
'sf2':[
"This reply says that even if AI crashes less often overall, automated systems can make mistakes no human would. It also says it is harder to know who is accountable when they do, since fault could lie with the maker, the operator or the user.",
"The reply below accepts the point about unusual failures and says the total number of people hurt should count most, as long as each failure is investigated and fixed. The replies differ on how much weight to give the way a harm happens, and who answers for it, compared with how many people are hurt."],
'hy1':[
"This reply answers the part of the charge about warning of danger while racing to build. It does not address the OpenAI restructuring or the subpoenas. It says that if the technology will be built anyway, it is better for safety-focused labs to lead and set norms, which it notes is the reason several labs give for existing.",
"On this view, warning about risks while building is consistent: it is what someone would do who believes the risk is real and the alternative is to leave the field to developers who care less.",
"The reply below says this logic can be used by anyone: every lab believes it is the careful one, and the result is a race, with safety claims hard to check from outside."],
'ds2':[
"This reply says writing aids such as spellcheck have not usually been mentioned, so labeling everything AI touched would produce so many labels that they stop being useful.",
"The reply below says fixing typos is different from generating content, and cites EU rules that require some AI-generated content to be labeled.",
"The replies differ on where a writing aid ends and generating content begins."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
