# Applied Dec 2, 2026 (okay depth: ok0 question body, framing only, no new facts). Do not re-run.
import json
f='data/threads/okay.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
D['ok0']['body']=[
 "Most debates on the map ask what society should do about AI. This one asks what a single person should do, which often turns on what the task is for rather than on AI itself.",
 "The map splits it three ways. For school, the question is whether the work exists to build a skill: one move says handing it to AI defeats the point, and the reply says the order matters, with drafting first and AI revising afterwards. At work, one move treats AI like any other tool as long as the person owns the result and follows the employer's rules, and the reply says that passing its judgment off as your own can mislead people paying for your expertise. For art, one move says it depends on whether the making itself is what you value, and the reply points to artists who use AI for reference or mockups and finish the work themselves.",
 "Other questions sit next to this one. Whether to say you used AI has its own debate, as do whether AI-assisted art counts as real art and what would make an AI product ethical enough to use. People who object to using AI at all, whatever the task, will find their case in the debate on never using it.",
]
D['ok0']['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in D['ok0']['body']))

# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): opening no longer presumes an
# answer, ok3's training objection kept, ok2a stated as passing AI's output off as one's judgment,
# never-debate pointer says "on ethical grounds". Cross-links already sit on ok2a and ok3; not duplicated.
