# Applied 2026-12-04 (hour run): plainer summaries for two dense moves queued by the wording sweep (mathai mr5b1,
# copy c4a). Same facts and sources; bodies unchanged. Do not re-run.
import json
X={
 ('mathai','mr5b1'):"Two ways a computer-checked proof can mislead were addressed here, according to a joint statement by the Lean FRO and Mathlib. The statement proved was compared, by two independent tools, with the definition of the Riemann hypothesis already in Mathlib, a shared library of checked mathematics, whose early flaw had been found and fixed. And Lean's official checker and several separate programs checked a frozen copy of the proof that cannot run code, out of reach of any malicious code in the Lean sources.",
 ('copy','c4a'):"Matching 2023 and 2024 models may not be enough. The openly licensed models matched budget-matched models from those years, such as Meta's Llama 1 and 2 at 7 billion parameters. Their builders treat Qwen3, trained on 18 to 36 times more data, as the current best and say recent models tend to do better. A 2023 study found models trained only on a smaller low-risk collection did significantly worse. So the disputed works may still have mattered for today's best models.",
}
for (f,i),new in X.items():
  p=f'data/threads/{f}.json'; t=json.load(open(p)); m={x['id']:x for x in t['nodes']}[i]
  m['x']=new; open(p,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print('ok')
# Reviewer fixes folded in before applying (Haiku review, Dec 4, 2026): mr5b1 "cannot run code" wording and the
# official checker named (the s != 1 detail and the two verified checkers stay in the body); c4a keeps every fact
# from the old summary, since it has no body. Declined: dropping "Meta's" (Llama is Meta's model family).
