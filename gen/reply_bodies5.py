import json,glob
B={
'p2':[
"This reply answers the claim that AI collects your private data by pointing to precedent. The reply says big tech has collected data for decades, through social media and search, and that AI is not unique in doing so.",
"On this view, the concerns raised about AI are the same concerns people already have about other online services, so they call for the same responses: the privacy rules and habits already in use, not a separate approach for AI.",
"The reply below says AI is different in one respect: people tell chatbots more. It lists health worries, relationship problems and work secrets, and says chats are more personal than searches, and that AI agents can now read your email and files."],
'b1':[
"This reply answers the claim that AI bakes in discrimination by pointing out that people are biased too. The comparison is not with a perfectly fair process but with the human decisions AI would replace.",
"The reply adds an advantage specific to software: you can test a model on thousands of cases and fix it, while you cannot audit a hiring manager's gut. On this view, a biased model is easier to find and correct than a biased person.",
"The reply below says the advantage is mostly unused. Apart from one New York City law, there is no requirement for independent audits of hiring AI, and in a follow-up study people given an AI's recommendations copied its biases."],
'cp2':[
"This reply answers the claim that regulating now would lock in big companies by pointing to harms that are happening already. It names deepfake abuse, discrimination in hiring and unsafe chatbots for kids, and says that waiting for perfect rules means accepting those harms.",
"The reply does not deny that rules can be shaped to favor large firms. It says the cost of waiting is also real, and that people are being hurt in the meantime.",
"The reply below says existing laws already cover a lot: laws against fraud and discrimination, and product-safety laws, already apply to AI, and it argues for enforcing them before writing new ones."],
'cp2a':[
"This reply answers the claim that some harms need rules now by saying existing law may already reach them. Laws against fraud and discrimination, and product-safety laws, already apply to AI, and the reply argues for enforcing them before writing new ones.",
"On this view, enforcing existing law addresses the harms the parent lists without adding new rules that large firms are better placed to comply with, which was the worry in the opening.",
"The parent's side can answer that a law written for older technology may not cover everything a new technology does. The reply does not claim that existing law covers all cases; it says it covers a lot."],
'pd2a':[
"This reply answers the finding that most corporate AI pilots had no measurable effect on profits by pointing to earlier technologies. Electricity and computers took years to show up in productivity statistics, the reply says, because companies had to reorganize around them first.",
"On this view, weak results now do not show that the technology fails. They may show that the reorganization has not happened yet, which fits the parent's own note that the tools often did not fit how the work actually gets done.",
"The reply is a claim about timing. It does not show that AI will follow the same path, and the parent's evidence is a snapshot, so the two readings predict different things only as more time passes."],
'tl2a':[
"This reply answers the claim that AI agents are not like hammers by accepting that they act on their own and asking how to manage that. The reply says companies are already held responsible for industrial machinery and self-driving cars, and that AI agents can fit into the same frameworks.",
"On this view, a system that acts on its own is not a reason to drop the idea of responsibility. It is a reason to place responsibility on the companies that make and deploy it, supervised like any powerful system.",
"The reply does not say agents are just tools. It says the existing way of handling powerful machines can be extended to them."],
'gs2':[
"This reply answers the claim that AI is built on the Global South for the Global North by pointing out that most countries do not build their own infrastructure. The reply says few countries make their own chips or airplanes either, and that cloud access lets anyone use top models without building a data center.",
"On this view, using computing built elsewhere is how most countries use most advanced technology, and it does not by itself put a country at a disadvantage.",
"The reply below says renting means depending on someone else. Africa and Latin America together have about 3% of global AI computing capacity, so their data is mostly processed abroad, under foreign companies and laws, and a Kenyan startup building African-language models says it has to rent servers far away."],
'm1b':[
"This reply answers the claim that emotional reactions to AI can be informed by pointing to history. Novels, radio, comics, video games and the internet all set off moral panics, and the reply says most of those fears did not come true.",
"On this view, strong reactions to new technology have a poor record, so a strong reaction to AI is a reason for some caution about the reaction itself, not only about the technology.",
"The reply below says some panics were right: worries about social media were waved off as panic too, and its effects on attention, teens and misinformation are now mainstream concerns. It adds that how often panics have been wrong in the past does not settle any one case."]}
for f in sorted(glob.glob('data/threads/*.json')):
    raw=open(f).read(); t=json.loads(raw); ch=False
    for n in t['nodes']:
        if n['id'] in B: n['body']=B[n['id']]; ch=True; print(n['id'],sum(len(p.split()) for p in B[n['id']]))
    if ch: open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
