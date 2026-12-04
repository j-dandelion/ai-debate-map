# Applied 2026-12-04 (hour run): critic second reply under race rc3a ("the differences are real: censorship rules,
# required cooperation and independent courts"): rc3a2, the US government also sets content principles for the
# AI it buys. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['lawfare_omb_woke']={'title':"Lawfare: OMB Releases Guidance on Trump's 'Woke AI' Executive Order (Dec 12, 2025)",'url':'https://www.lawfaremedia.org/article/omb-releases-guidance-on-trump-s--woke-ai--executive-order'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/race.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m={'id':'rc3a2','w':'c','s':1,
 't':'The US government also sets content rules for the AI it buys',
 'x':"The gap is narrower than it looks on one point. Under a July 2025 executive order and December 2025 guidance, US agencies must buy only language models that meet 'truth-seeking' and 'ideological neutrality' principles, and must ask vendors for documents and a way to report violations. The rules cover federal purchases, not private use.",
 'src':['lawfare_omb_woke'],'checked':'2026-12',
 'body':[
 "This reply answers the claim that the US and China differ sharply in how the state shapes what AI says, with China requiring models to follow core socialist values. It says the US government has also started setting content principles for AI, through what it buys.",
 "A July 2025 executive order titled Preventing Woke AI in the Federal Government set two principles for language models used by federal agencies: truth-seeking, which stresses historical accuracy, scientific inquiry and objectivity, and ideological neutrality, under which models should be neutral, nonpartisan tools that don't slant answers toward ideological dogmas. Guidance from the Office of Management and Budget in December 2025, reported by Lawfare, told agencies to request acceptable-use policies, model cards and a way for users to report outputs that break the principles, and for some uses system prompts and bias evaluations. It applies to new purchases, with agency policies due by March 11, 2026; national security systems are exempt.",
 "This shows that a democratic government is also using its power to shape what AI models say, which blurs one line in the slogan. It doesn't show the two systems are alike. The US rules apply to what the government buys, not what companies sell to everyone, and they don't require cooperation with intelligence services or remove court review, the other differences the parent names."],
 'cx':'Whether the political differences between the US and China make the race a contest of values, or whether those differences are narrowing.',
 'tk':"The US rules are much narrower than China's, and courts still check the US government. Whether procurement rules stay narrow is the open part.",
 'kind':'values','n':[]}
by['rc3a']['n'].append('rc3a2')
j=max(k for k,x in enumerate(N) if x['id'].startswith('rc3a1'))
N.insert(j+1,m)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): all 9 (rated solid; "apply" principles,
# not "buy only"; private use "isn't addressed"; crux on degree; principles reworded; existing contracts
# "where practicable"; jargon glossed and sentence split; the parent's other differences stated as not covered;
# tk about US firms).
