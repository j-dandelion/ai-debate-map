# Applied 2026-12-04 (rebalance run): parent bodies that said "the reply below" and named only the first reply,
# after second and third replies were added. Each sentence now names every reply. Do not re-run.
import json
FIX={
 ('art','a1'):("The reply below says the speed and the price are different.","One reply below says the speed and the price are different; another says photography did kill miniature painting."),
 ('auto','au1a'):("The reply below says people also fail in odd ways.","The replies below say people also fail in odd ways, that partial understanding still counts, and that capability doesn't need human-like understanding."),
 ('career','cr1'):("The reply below says skilled people who use AI are still in demand.","One reply below says skilled people who use AI are still in demand; another says part of the drop has other causes."),
 ('faith','fa3'):("The reply below says losing work hurts far more than losing pay.","One reply below says losing work hurts far more than losing pay; another says not being engaged isn't the same as getting nothing from work."),
 ('fakes','d1'):("The reply below says elections were never the main harm.","The replies below say elections were never the main harm, that a fake can hurt a candidate even when people see through it, and that calling a real scandal report fake can pay off."),
 ('meta','m4a'):("The reply below says users overrate it too.","One reply below says users overrate it too; another says young adults use it most and also worry most."),
 ('race','rc1a'):("The reply below says the chip limits may be backfiring.","One reply below says the chip limits may be backfiring; another says labs loosened their pause pledges, citing the race."),
 ('skills','s1'):("The reply below says writing and reasoning are not like arithmetic: writing is how people figure out what they think.","One reply below says writing and reasoning are not like arithmetic: writing is how people figure out what they think. Another says heavier GPS use went with worse spatial memory."),
 ('slop','sp2a'):("The reply below says that if the sources wither, the answers get worse.","One reply below says that if the sources wither, the answers get worse; another says a fast answer is only better if it holds up."),
 ('training','tn1a'):("The reply below takes up another limit, how the books were obtained.","One reply below takes up another limit, how the books were obtained; another points to a German court that treated lyrics memorized by ChatGPT as copies."),
 ('trust','tr1'):("The reply below questions whether people do check.","One reply below questions whether people do check; another says that when pushed back on, the model defends its answer."),
 ('trust','tr2a'):("The reply below says the fix is known: reward 'I don't know'.","One reply below says the fix is known: reward 'I don't know'. Another says the best chatbots passed a 2026 news test."),
 ('xrisk','x2a'):("and the reply below says the numbers are made up.","and the replies below say the numbers are made up and that not building it is risky too."),
}
for (f,i),(a,b) in FIX.items():
  p=f'data/threads/{f}.json'; t=json.load(open(p)); m={x['id']:x for x in t['nodes']}[i]
  hits=[k for k,par in enumerate(m['body']) if a in par]; assert len(hits)==1 and m['body'][hits[0]].count(a)==1,(f,i)
  m['body'][hits[0]]=m['body'][hits[0]].replace(a,b)
  open(p,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print('ok',len(FIX))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): 12 of 12. The sentence after each new
# lead-in said "It says ...", which now pointed at the second reply (in skills it moved the MIT study onto the GPS
# reply), so it reads "The first says ..."; race and trust tr2a lead-ins match their replies' claims; training
# scoped to US judges and the GEMA ruling marked not final; xrisk "guesses" instead of "made up".
# Follow-up (Dec 4, 2026, same run): the auto au1a and fakes d1 lead-ins were split into shorter sentences, as the
# reviewer suggested, and auto au1a's "we don't conclude" (summary and body) became "no one concludes".
