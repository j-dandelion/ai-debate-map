# Applied 2026-12-04 (hour run): body for privacy p0, the opening, which had none and whose sources covered only
# Anthropic. Adds Google (Gemini Apps Privacy Hub, updated Dec 2 2026) and Meta (TechCrunch, Oct 1 2025) so three
# companies are held to the same standard. All three pages read via fetch. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['gemini_privacy_hub']={"title":"Google: Gemini Apps Privacy Hub (updated Dec 2026)","url":"https://support.google.com/gemini/answer/13594961?hl=en"}
S['tc_meta_ads']={"title":"TechCrunch: Meta plans to sell targeted ads based on data in your AI chats (Oct 2025)","url":"https://techcrunch.com/2025/10/01/meta-plans-to-sell-targeted-ads-based-on-data-in-your-ai-chats"}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/privacy.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}['p0']
assert not m.get('body')
m['src']=m['src']+['gemini_privacy_hub','tc_meta_ads']
m['body']=[
 "This opening argues that AI products collect personal data on a scale and in ways most users don't see. What people type into chatbots, the files they upload and personal information scraped from the web can end up as training data, kept for years, or used for other purposes such as advertising.",
 "The policies of three large companies show how this works. Anthropic changed its consumer terms in 2025: Free, Pro and Max users had to choose whether their chats could be used for training, and for those who agreed, it extended data retention to five years, compared with 30 days for those who didn't. Its business, API and education services were excluded. Google's Gemini privacy page, updated in December 2026, says a subset of chats is read by human reviewers, including outside contractors, whatever the user's settings. Reviewed chats are kept for up to three years even if the user deletes their history, and history is deleted automatically after 18 months unless the user changes it. Meta said in October 2025 that people's conversations with its AI assistant would be used to target ads on Facebook and Instagram, with no way to opt out, except in the EU, the UK and South Korea. It said it would leave out sensitive topics such as health and religion.",
 "This shows that keeping and reusing chat data is common, and that the defaults and the limits differ a lot from company to company. It doesn't show any of these companies broke its own policy, or that the data has been misused. The replies argue that opt-outs exist and that this isn't new compared with social media and search.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: corrected the dp line (Anthropic asked users to
# choose; the default isn't in the source), dropped unsourced "files" and "scraped" from the body, split a long
# sentence, "service providers" as in Google's page, added Google's history-off setting for fairness, Meta's change
# "doesn't apply" in the EU/UK/South Korea, "three large companies" not "common", noted the 2025 dates. Declined:
# retitling the opening (it matches the debate name) and rewriting its summary (left for a later pass, in leads).
