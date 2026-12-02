# Applied 2026-12-02: body for trust tr1a with 2026 evidence on how rarely people check (AOP via Press Gazette;
# arXiv user study; Clear Spark survey). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['aop_pg_2026']={'title':'Press Gazette: Unreliable AI answers are ‘good enough’ for most users of platforms (Jul 22, 2026; on the Association of Online Publishers’ UK study)','url':'https://pressgazette.co.uk/comment-analysis/unreliable-ai-answers-are-good-enough-for-most-users-of-platforms/'}
S['refs_userstudy']={'title':'Analyzing the presentation, content, and utilization of references in LLM-powered conversational AI systems (arXiv preprint, 2026)','url':'https://arxiv.org/pdf/2604.15326'}
S['clearspark_2026']={'title':'National Law Review press release: Nearly 80% of Americans make decisions based on AI, but only 17% consistently check the answers (Clear Spark Digital survey, May 2026)','url':'https://natlawreview.com/press-releases/nearly-80-americans-make-decisions-based-ai-only-17-consistently-check'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/trust.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['tr1a']
n['body']=[
"This reply answers the advice to treat AI like a smart colleague whose work gets checked. It says that's how people should use it, not how they do: checking takes effort, and people tend to trust a machine's output without it, a documented pattern called automation bias. Even the lawyers sanctioned for fake citations knew they should verify.",
"2026 studies of behavior point the same way. In a nationally representative UK study by the Association of Online Publishers, a publishers' trade body, only 26% of ChatGPT users said they would click at least one news link shown in an answer. In a separate user study posted as a preprint, people hovered over or clicked the sources in chatbot answers less than a quarter of the time on every platform tested. A US survey of 2,127 adults by Clear Spark Digital, a marketing firm, found 78.5% had made a real-life decision based on AI information, while 17.4% of AI users said they always verify it.",
"These are mostly self-reports, and not every answer needs checking. Another 2026 study found habits vary widely: some users always check, others never do.",
"The reply shows the colleague model asks more than most people do. It doesn't show checking can't become a habit.",
]
n['src']=['iasr_sum','aop_pg_2026','refs_userstudy','clearspark_2026']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 4 in substance.
