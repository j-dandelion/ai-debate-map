# Applied 2026-12-05 (hour run): bodies for xrisk x2a1a and x5b1, strong replies that had none. Built only from
# facts in their summaries and sources already in the map. Do not re-run.
import json
t=json.load(open('data/threads/xrisk.json')); m={x['id']:x for x in t['nodes']}
a=m['x2a1a']; b=m['x5b1']
for n in (a,b): assert not n.get('body')
a['body']=[
 "This reply answers the point that published odds of an AI catastrophe are guesses rather than real probabilities, and that critics say a survey of AI researchers' funding ties and wording pushed answers toward alarm.",
 "It says that if nobody can estimate a risk well, that isn't evidence the risk is low; not knowing cuts both ways. It points to the 2026 International AI Safety Report, written by more than 100 experts and backed by more than 30 countries, which found current safety practices insufficient and new capabilities hard to predict. On this view, being unable to put a number on the danger is itself a reason to move carefully.",
 "This shows that weak estimates don't justify confidence that things will be fine. It doesn't show how large the risk is, or how much caution is worth what it costs; the reply below argues that caution has costs of its own.",
]
b['body']=[
 "This reply answers the point that the dangerous routes don't need robots, since software attacks and biology need no factory or army, as an AI-run cyber-espionage campaign and the labs' own 2025 announcements of biology safeguards suggest.",
 "It agrees the risks are real and says they come from people using AI. In the espionage case, which Anthropic reported about its own tool, a state-backed group used an AI agent to run most of the campaign; in biology, the worry is that a model might help someone make a weapon. Problems like these call for controls on misuse, and labs are adding them: Anthropic, for one, says it switched on stricter safeguards in 2025. That is a different problem, the reply says, from AI deciding on its own to turn against people.",
 "This shows that the parent's evidence is about misuse, not about AI acting on its own. It doesn't show that the second risk is absent; that rests on other evidence in this debate, such as stress tests of AI models, whose meaning is not settled.",
]
open('data/threads/xrisk.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print([sum(len(x.split()) for x in n['body']) for n in (a,b)])

# Reviewer fixes applied 2026-12-05: survey described as the source does; self-reported lab findings labelled;
# "directed" replaced with the parent's "run most of"; x5b1 retitled, since its body concedes the autonomy risk
# isn't shown absent (parent x5b's body updated to match).
# Declined: cutting "hard to predict" (it is in the move's reviewed summary of the 2026 report) and lowering x2a1a
# to solid (its reply argues the cost of caution, a different question, rather than answering the logic).
t=json.load(open('data/threads/xrisk.json')); m={x['id']:x for x in t['nodes']}
b=m['x5b1']; assert b['t']=="Those are people misusing AI, not AI taking over"
b['t']="Those cases are people misusing AI, not AI acting on its own"
open('data/threads/xrisk.json','w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
