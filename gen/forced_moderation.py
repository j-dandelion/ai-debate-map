# Applied 2026-12-05 (hour run): new branch in forced, from the Dec 5 listening pass: automated moderation that bans
# people with no human to appeal to (fo3, fo3a, fo3a1). Sources read on the pages themselves. Do not re-run.
import json
S=json.load(open('data/sources.json'))
new={
 "tnw_meta_bans":{"title":"The Next Web: Meta's AI moderation and mistaken account bans (Jul 22, 2026)","url":"https://thenextweb.com/news/meta-ai-moderation-account-bans"},
 "nyt_meta_bans":{"title":"The New York Times, via The Star: What happened when Meta used AI to ban accounts on Facebook and Instagram (Jul 2026)","url":"https://www.thestar.com.my/tech/tech-news/2026/07/26/what-happened-when-meta-used-ai-to-ban-accounts-on-facebook-and-instagram"},
 "oecd_meta_purge":{"title":"OECD AI Incidents Monitor: Meta's AI-driven account purge causes mass suspensions (May 2026)","url":"https://oecd.ai/en/incidents/2026-05-08-e34b"},
 "bdnews_meta_mod":{"title":"bdnews24, citing The Guardian: Meta insiders warn about the AI moderation push (Nov 25, 2026)","url":"https://bdnews24.com/technology/xieq03nflh"},
 "dsa_art20":{"title":"EU Digital Services Act, Article 20: internal complaint-handling system","url":"https://www.springlex.eu/en/packages/dsa/dsa-regulation/article-20/"},
}
urls={v['url'] for v in S.values()}
for k,v in new.items():
    assert k not in S and v['url'] not in urls, k
    S[k]=v
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/forced.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
assert 'fo3' not in m
m['fo0']['n'].append('fo3')
t['nodes'] += [
 {"id":"fo3","w":"c","s":2,"t":"AI bans accounts, and appeals often don't reach a person",
  "x":"Meta now uses AI to find and ban accounts on Facebook and Instagram. A banned business owner's appeal came back with a notice that no further review was possible, users say it is often difficult to reach anyone at the company, and more than 60,000 signed a petition. In May 2026 an AI-driven sweep enforcing age limits and removing fake or inactive accounts also suspended legitimate users and celebrities, especially in Taiwan.",
  "by":"Users who lost accounts; digital-rights and advocacy groups",
  "src":["nyt_meta_bans","tnw_meta_bans","oecd_meta_purge"],"n":["fo3a"],"checked":"2026-12",
  "body":[
   "This branch takes the complaint about AI being pushed on people to a place where users have no choice at all: the systems that decide whether they keep their accounts. It says automated moderation now bans people, and that when it gets it wrong there is often no person to appeal to.",
   "Its main case is Meta. In July 2026 The New York Times reported on Facebook and Instagram users, including the owner of a business, whose accounts were banned for alleged fraud; one appeal was denied with a notice that the decision could not be reviewed again, and users described how hard it was to reach anyone at the company. More than 60,000 people signed a petition from the advocacy group People Over Platforms. Earlier, in May 2026, the OECD's AI incident tracker recorded an AI-driven sweep, enforcing age limits and removing fake or inactive accounts, that also suspended legitimate users and celebrities, especially in Taiwan.",
   "The complaint shows real people losing accounts to automated decisions they could not get a person to look at. It doesn't show how common such mistakes are compared with human moderation, which the reply below takes up.",
  ]},
 {"id":"fo3a","w":"d","s":2,"t":"Meta says its AI makes fewer mistakes than people did",
  "x":"Meta says its tests show its newer AI systems make 13% fewer mistakes than human reviewers and catch 10% more violations, and that users can appeal. These are Meta's own figures. In the EU, the Digital Services Act requires platforms to decide appeals of bans under the supervision of qualified staff, not by automated means alone.",
  "by":"Meta; supporters of automated moderation at scale",
  "src":["tnw_meta_bans","bdnews_meta_mod","dsa_art20"],"n":["fo3a1"],"checked":"2026-12"},
 {"id":"fo3a1","w":"c","s":2,"t":"A company's own test isn't an audit",
  "x":"None of the reports give Meta's method or error rates for the 13% figure. Of five banned accounts the Times raised with Meta, Meta said two were banned by mistake, two had been hacked and one was banned for a legitimate reason, and that all five bans came from its older tools. Insiders told The Guardian that some moderation teams had been cut by half or two-thirds. The EU's appeal rule protects users there, not everywhere.",
  "by":"Researchers and advocates for platform accountability",
  "src":["nyt_meta_bans","tnw_meta_bans","bdnews_meta_mod","dsa_art20"],"n":[],"checked":"2026-12",
  "cx":"Whether automated moderation makes fewer mistakes than people did, and whether users can reach a person when it errs.",
  "tk":"Meta argues that moderation at its scale needs automation, and its claim may be right. But it is self-reported and unchecked, and the sharpest complaints are about appeals that never reach a person. Published error rates and a human appeal everywhere, not only in the EU, would settle much of this.",
  "kind":"facts"},
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['fo0'] and t['nodes'][-3]['body']))

# Reviewer fixes (Haiku, 2026-12-05): title and x match the one reported appeal and 'often difficult', OECD wording, 'owner of a business', no 'livelihoods', 'legitimate reason', tk attributes the scale point to Meta, cx 'mistakes', petition group named. Declined: moving the DSA sentence off fo3a (a law that requires human review of appeals is the defender's point).
