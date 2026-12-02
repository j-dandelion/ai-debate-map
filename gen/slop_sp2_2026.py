# Applied Dec 2, 2026 (2025-source sweep: slop sp2 gets Chartbeat's 2026 publisher data and the Similarweb counterpoint). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['sej_chartbeat26']={'title':'Search Engine Journal: Google Search decline steepened to 40% year over year for publishers (Chartbeat 2026 Publisher Playbook)','url':'https://www.searchenginejournal.com/google-search-decline-publishers-chartbeat/590681/'}
S['axios_chartbeat26']={'title':'Axios: Small publishers hit hardest by search traffic declines (Chartbeat, Mar 2026)','url':'https://www.axios.com/2026/03/17/chartbeat-search-traffic-ai-chatbots'}
S['pg_fragmenting26']={'title':'Press Gazette: Search isn’t dead, it’s fragmenting (Feb 2026)','url':'https://pressgazette.co.uk/publishers/search-isnt-dead-its-fragmenting-how-to-manage-google-traffic-decline/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/slop.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['sp2']
n['body'].insert(2,"Publisher data from 2026 points the same way. Across Chartbeat's network, mostly news sites, Google Search referrals fell 40.2% from July 2025 to July 2026, after a 21.9% drop the year before, and traffic from AI chatbots didn't come close to making up the loss. Over two years, small publishers lost 60% of their search traffic and large ones 22%. The picture is uneven, though: Similarweb data published by Graphite found Google's organic traffic to the top 40,000 US websites, not only publishers, fell just 2.5% in 2025.")
n['src']=['pew_aio','wiki_traffic','sej_chartbeat26','axios_chartbeat26','pg_fragmenting26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 5 of 6 (Daily Mail caveat added,
# "just" dropped, chatbot share stated as under 1%, two-year figures reworded as referral losses, why line
# updated). The JSON note was a diff-display artifact; check.js parses the file.
