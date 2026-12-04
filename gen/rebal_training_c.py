# Applied 2026-12-04 (rebalance run): second reply under training tn1a ("two courts found training
# transformative"), critic side: tn1a2, a German court held that lyrics memorized in a model's weights are
# copies. Forks a straight line and keeps the last-word balance. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['tw_gema25']={'title':'Taylor Wessing: GEMA v OpenAI, Regional Court of Munich I, 11 November 2025, case 42 O 14139/24 (Nov 2025)','url':'https://www.taylorwessing.com/de/insights-and-events/insights/2025/11/gema-v-openai'}
S['cms_gema25']={'title':'CMS: GEMA vs. OpenAI, Munich Regional Court I issues landmark copyright decision (Nov 2025)','url':'https://cms.law/en/deu/legal-updates/gema-vs.-openai-munich-regional-court-i-issues-landmark-copyright-decision'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/training.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m={'id':'tn1a2','w':'c','s':2,
 't':'A German court found memorized lyrics in a model are copies',
 'x':"US rulings aren't the only ones. In November 2025 a Munich court held that song lyrics memorized in the weights of OpenAI's models were reproductions, that Europe's text-and-data-mining exception didn't cover that, and that OpenAI was responsible for outputs repeating them. The ruling is not final.",
 'src':['tw_gema25','cms_gema25','gema_wipo'],'checked':'2026-12',
 'body':[
 "This reply answers the point that two US courts found training transformative and therefore fair use. It says that result depends on US law and on the records in those cases, and that a European court looking at memorization reached the opposite conclusion.",
 "In GEMA v OpenAI, decided on 11 November 2025, the Regional Court of Munich I ruled for GEMA, the German society that collects royalties for songwriters, over the lyrics of nine well-known German songs. According to summaries by the law firms Taylor Wessing and CMS, the court held that lyrics a model can reproduce in recognizable form are copied into the model itself, even though they exist only as numbers spread across its parameters. It found that the EU exception for text and data mining permits analyzing works but not memorizing them or repeating them in outputs, held OpenAI rather than its users responsible for those outputs, and granted injunctions, information and damages. A related claim about wrongly attributed altered lyrics was rejected.",
 "This shows the legal question is open across borders, and that memorization, not training as such, can decide it. It doesn't show US courts will follow: the ruling is not final and was expected to be appealed, and US fair use works differently from German copyright law."],
 'cx':'Whether training on works is a lawful use of them, or becomes copying when a model can reproduce what it learned.',
 'tk':'Courts are splitting along the line between learning patterns and storing works. Where a given model falls may depend on how much it can repeat.',
 'kind':'values','n':[]}
by['tn1a']['n'].append('tn1a2')
i=[x['id'] for x in N].index('tn1a1'); N.insert(i+1,m)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): all 6 (title "said" and "ChatGPT";
# "different", not "opposite"; "nine well-known German authors"; GEMA's description; "essentially upheld" and a
# plainer word for injunction; take no longer says courts are "splitting").
