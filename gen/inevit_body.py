import json
f='data/threads/inevit.json'; t=json.load(open(f))
B={
"in0":[
"The strongest form of this argument is about incentives, not destiny. Generative AI reached about one in six people worldwide by the second half of 2025, by Microsoft's estimate, and the price of a given level of performance keeps falling fast. Models anyone can download trail the best closed ones by about four months, so what one lab builds is available to everyone else not long after.",
"That makes unilateral restraint expensive and often pointless. A company that holds back loses customers to one that doesn't. A country that holds back can buy the same tools from abroad. A person who abstains still meets AI inside search, email, maps and the software they use at work. On this view the realistic fights are over rules, standards and who gets the gains, and time spent on whether AI should exist is time not spent on those.",
"What the argument does and doesn't claim: it's about whether AI as a whole can be stopped, not about whether any particular use is good. The replies that follow ask whether 'inevitable' hides choices, whether it serves the people selling AI, and whether past technologies were really stopped."],
}
for n in t['nodes']:
    if n['id'] in B:
        n['body']=B[n['id']]
        for k in ['boycott']:
            if k not in n['src']: n['src'].append(k)
json.dump(t,open(f,'w'),indent=1,ensure_ascii=False)
