# Applied 2026-12-02: opening body for labor l0 (Time 2023; Data Labelers Association 2026; Kenya court 2026).
# Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['time_sama']={'title':'TIME: Exclusive, OpenAI used Kenyan workers on less than $2 per hour to make ChatGPT less toxic (Jan 2023)','url':'https://time.com/6247678/openai-chatgpt-kenya-workers/'}
S['bhrrc_sama']={'title':'Business & Human Rights Resource Centre: OpenAI and Sama hired underpaid workers in Kenya (summary of TIME, with Sama’s response, Jan 2023)','url':'https://www.business-humanrights.org/en/latest-news/openai-and-sama-hired-underpaid-workers-in-kenia-to-filter-toxic-content-for-chatgpt'}
S['wageindicator_dla26']={'title':'WageIndicator: Life after Meta, what a new survey reveals about the conditions of data workers in Kenya (Jun 5, 2026)','url':'https://wageindicator.org/what-we-do/news-stories/meta-data-workers-kenya-survey'}
S['allafrica_meta26']={'title':'AllAfrica: Kenya court backs Facebook moderators in case against Meta, Sama (Apr 2026)','url':'https://allafrica.com/stories/202604270163.html'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/labor.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['l0']
n['body']=[
"This opening argues that AI runs on exploited workers. Behind the chatbots are people paid little to label data and screen disturbing material, often through outsourcing firms in countries such as Kenya.",
"The best-known case came from a 2023 TIME investigation. Workers employed by Sama in Kenya labeled violent and sexual text so OpenAI could build a filter for ChatGPT, for a take-home wage of about $1.32 to $2 an hour depending on seniority and performance; Sama said they could earn $1.46 to $3.74 after taxes, and OpenAI said the filtering was a necessary step. Workers described lasting trauma, and Sama ended the OpenAI work early, in February 2022.",
"The issue hasn't gone away. Kenyan data workers formed the Data Labelers Association in early 2025; by June 2026 it had about 1,100 members and was pressing labeling platforms for a code of conduct covering fair pay, breaks and psychological support, since Kenya has no law regulating data-annotation work. In a separate case, Kenya's employment court ruled in April 2026 for 187 former Facebook moderators suing Meta and Sama, ordering a Meta executive to face cross-examination; Meta says Sama, not Meta, employed them.",
"The opening shows harsh conditions in parts of AI's supply chain. It doesn't show how typical they are, which the replies below take up.",
]
n['src']=['kenya','time_sama','bhrrc_sama','wageindicator_dla26','afp','allafrica_meta26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 8.
