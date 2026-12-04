# Applied 2026-12-04 (branching run): second reply under training tn0 ("training is no different from human
# learning"), so the branch forks: tn1 (scale and replacement) and tn0b (models can store and replay whole
# works). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['extract_books26']={'title':'Ahmed, Cooper, Koyejo and Liang: Extracting books from production language models (arXiv preprint 2601.02671, Jan 2026)','url':'https://arxiv.org/abs/2601.02671'}
S['reg_extract26']={'title':'The Register: Boffins probe commercial AI models, find an entire Harry Potter book (Jan 2026)','url':'https://www.theregister.com/2026/01/09/boffins_probe_commercial_ai_models/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/training.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
tn0b={'id':'tn0b','w':'c','s':2,
 't':'A reader can\'t recite the book back',
 'x':"Models don't only pick up patterns; they can store long stretches of their training text. In a January 2026 preprint, researchers got large parts of the first Harry Potter book out of commercial chatbots from Anthropic, Google and xAI, though some needed a jailbreak and OpenAI's model gave up little.",
 'src':['extract_books26','reg_extract26'],'checked':'2026-12',
 'body':[
 "This reply answers the claim that training is no different from human learning, because models pick up patterns from what they read the way people do. It says the comparison misses memorization: a model can hold large parts of a work word for word and reproduce them on request, which a human reader can't.",
 "Its evidence is a January 2026 preprint by researchers at Stanford and Yale, who tested four commercial models: Anthropic's Claude 3.7 Sonnet, OpenAI's GPT-4.1, Google's Gemini 2.5 Pro and xAI's Grok 3. They asked each to continue the opening of Harry Potter and the Sorcerer's Stone, again and again, and measured how much of the book came back nearly word for word. Gemini and Grok reproduced about 77% and 70% without any jailbreak, a prompt designed to get around safety rules. Claude needed one, after which it reproduced about 96% of the book. GPT-4.1 needed many more attempts and stopped at about 4%. Earlier work had found the same in open models such as Meta's Llama 3.1. The researchers told the companies; they say their method still worked on some systems after 90 days.",
 "This shows models can carry copies, not only patterns, which weakens the 'just like reading' comparison. It doesn't show that most training data is memorized: a bestseller that appears many times online is a likely case, and the results varied widely by model. Whether memorization matters for copyright is a separate legal question."],
 'cx':'Whether storing and replaying works, rather than learning from them, is the norm or the exception in how models use their training data.',
 'tk':'The finding is hard to square with "no different from human learning" for famous works. How far it reaches beyond them is not yet known.',
 'kind':'facts','n':[]}
by['tn0']['n'].append('tn0b')
i=[x['id'] for x in N].index('tn1a1'); N.insert(i+1,tn0b)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in tn0b['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): all 7 in substance (each company's
# result stated on the same terms in the summary; the recall score described as long near-exact runs; Claude's
# 96% as "in some cases"; Llama 3.1 70B "claimed"; Anthropic's withdrawal of Claude 3.7 Sonnet noted; the
# bestseller point marked as untested; "generally can't").
