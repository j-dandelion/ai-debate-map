import json,glob
B={
'sl2':[
"This reply answers the claim that slowing AI costs lives by adding a cost on the other side. If there is even a small chance of a catastrophe, then multiplying that chance by a very large loss can give an expected cost that outweighs the benefits of moving fast.",
"The reply also points to an asymmetry. A delay costs years of benefits that can later be recovered, while a catastrophe cannot be undone. Supporters say that when one error is reversible and the other is not, it is reasonable to accept the slower path even if the catastrophe is unlikely.",
"The step that does the work is the size of the chance, which nobody can measure well. Critics of this argument say that reasoning from tiny chances of enormous harms can justify almost anything, which the next reply takes up. The disagreement is partly about how likely catastrophe is, and partly about whether expected-cost arithmetic is a sound guide when the numbers are this uncertain."],
'sl2a':[
"This reply targets the method in the parent, not the conclusion. It says that if a tiny chance of extinction is enough to override large, certain benefits, the same reasoning can be used against any activity, because almost anything has some imaginable catastrophic tail.",
"The worry is paralysis. A rule that cannot be satisfied by evidence, since a small chance can never be shown to be zero, gives no way to decide when to stop worrying. Defenders of the reply say that decisions should weigh benefits we can observe against risks we have reason to think are real, and that estimates of tiny probabilities are often guesses.",
"Supporters of the parent can answer that the argument does not apply to every small chance, only to ones with irreversible, very large outcomes where there is some evidence the risk exists. The disagreement is over where to draw that line, and over how much weight to give estimates that experts themselves say are uncertain."],
'ok3':[
"This reply says the answer depends on what you want from the work. If art matters to you as your own expression, handing the making to AI may remove the thing you value, however good the output looks. The question is personal because the value is.",
"It adds a second consideration: many artists object to how the models were trained, so some people may decide against using the tools for reasons that go beyond their own expression.",
"The reply does not say using AI for art is wrong. It says the right choice differs by person and purpose. The reply below shows another side of that: many artists use AI as one tool among several, for reference, mockups or brainstorming, and do the final work themselves. The disagreement is about where assistance ends and handing over begins, and each person may draw that line differently."],
'rc2':[
"This reply questions what winning the race would actually deliver. Being ahead does not by itself guarantee that AI is used well at home, and the harms discussed elsewhere on this map, such as job loss, deepfakes and energy use, occur wherever the models are built.",
"The argument shifts attention from who leads to how AI is used. If the main problems come from deployment, then racing to lead addresses only part of what is at stake, and it can even crowd out the work of making use safer.",
"The reply below answers that leadership matters for another reason: the countries that lead set the norms on surveillance, speech and access, which is a reason to prefer democracies in front. The disagreement is whether the harms that matter most depend on who builds the systems, or on how any builder's systems are deployed."],
'sf2':[
"This reply grants that AI may be safer on average and points to what that average hides. Automated systems can make mistakes no human would, such as failing in situations a person would handle easily, and these failures can feel more alarming and less predictable than ordinary human errors.",
"It also raises accountability. When a person causes a crash, the legal and moral lines of responsibility are familiar. When an automated system fails, it is less clear whether the fault lies with the maker, the operator, the data or the user, and that unclarity can leave people without a remedy.",
"The reply below accepts the unusual-failure point and says total harm should count most, as long as each failure is investigated and fixed. The disagreement is whether people are right to weigh how a harm happens, and who answers for it, in addition to how many people are hurt."],
'hy1':[
"This reply answers the charge of hypocrisy with a reason. If the technology will be built anyway, it says, it is better for safety-focused labs to be among the leaders, because leaders set norms and show that careful practice is possible. The reply notes this is the reason several labs give for existing.",
"On this view, warning about risks while building is not contradictory. It is what someone would do who believes the risk is real and the alternative is to leave the field to developers who care less.",
"The reply below says that this logic can be used by anyone: every lab believes it is the careful one, and the result is a race, with safety claims hard to check from outside. The disagreement is whether the argument is a principled reason to build or a justification that fits every builder equally well."],
'ds2':[
"This reply argues that disclosure norms should follow what readers care about, and that many writing aids have always gone unmentioned. People do not note that a spellchecker fixed their typos or that a grammar tool reworded a sentence, and nobody expects them to.",
"On this view, labeling everything AI touched would make labels common and so uninformative, which is what the reply means by noise. A useful label has to separate cases that matter to the reader from cases that do not.",
"The reply below argues that the comparison fails because fixing typos is different from generating content, and notes that the EU now requires some AI-generated content to be labeled. The disagreement is where the line falls between a writing aid and a co-author, and who should decide it."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
