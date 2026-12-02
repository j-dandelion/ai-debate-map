# Applied 2026-12-02: body for privacy p2a (Meta AI chats used for ads from Dec 2025; 20 million ChatGPT logs
# ordered produced in NYT v. OpenAI). Search excerpts only. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['tc_meta_ads']={'title':'TechCrunch: Meta plans to sell targeted ads based on data in your AI chats (Oct 1, 2025)','url':'https://techcrunch.com/2025/10/01/meta-plans-to-sell-targeted-ads-based-on-data-in-your-ai-chats'}
S['techrepublic_nyt_logs']={'title':'TechRepublic: OpenAI and NYT clash over millions of private ChatGPT conversations (Nov 2025)','url':'https://www.techrepublic.com/article/news-openai-versus-nyt/'}
S['tomsguide_20m']={'title':'Tom’s Guide: 20 million ChatGPT logs are to be shown in court','url':'https://www.tomsguide.com/computing/vpns/20-million-chatgpt-logs-are-to-be-shown-in-court-is-there-an-answer-to-ais-vast-data-collection'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/privacy.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['p2a']
n['body']=[
"This reply answers the claim that AI data collection is no different from social media and search. It says people tell chatbots more: health worries, relationship problems and work secrets come out in long, detailed conversations, and AI agents can now read email and files too.",
"That data is starting to be used like other personal data. Meta said in October 2025 that, from December 16, conversations with its AI products would be used to target ads across its platforms, everywhere except South Korea, the UK and the EU, where privacy laws prevent it; it says more than a billion people chat with Meta AI each month. A chat about hiking, for example, could bring ads for hiking gear.",
"Chats can also end up in court. In The New York Times' copyright suit against OpenAI, a judge ordered OpenAI to hand over 20 million de-identified ChatGPT conversations from December 2022 to November 2024; OpenAI fought the demand, and the Times said a protective order kept users' privacy safe.",
"The reply shows chat data is more personal and is already being put to commercial and legal use. It doesn't show every company handles it the same way; policies differ, and some can be switched off.",
]
n['src']=['tc_meta_ads','techrepublic_nyt_logs','tomsguide_20m']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 2-6 applied in substance; 1 kept (the reply's own claim, framed as 'it says').
