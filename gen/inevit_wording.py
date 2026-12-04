# Applied 2026-12-04: plainer wording for the inevit opening and first reply, after the owner said the opening
# title ("AI will keep spreading whatever any of us does") was hard to follow. Do not re-run.
import json
f='data/threads/inevit.json'; s=open(f).read()
def rep(a,b):
    global s; assert s.count(a)==1,a[:60]; s=s.replace(a,b)
rep('"t": "AI will keep spreading whatever any of us does"','"t": "Holding back won\'t stop AI from spreading"')
rep("so no single company, country or person can stop it. The useful question is how to shape it rather than whether.",
    "so no single company, country or person can stop it by holding back. Effort is better spent on the rules for AI than on whether it should exist.")
rep('"t": "Spreading is not the same as being unshaped"','"t": "Calling it inevitable hides real choices"')
rep("'Inevitable' covers two claims. That AI keeps spreading is likely. That nothing about how it spreads can change doesn't follow.",
    "'Inevitable' mixes two claims. That AI keeps spreading is likely. That how it spreads can't be changed doesn't follow.")
open(f,'w').write(s)
# Reviewer fixes folded into the script before applying (Haiku review, Dec 4, 2026): title matched to the
# summary's "by holding back" (plainer than the suggested "no single actor"); summary ends on rules vs whether AI
# should exist, as the body does; in1 summary kept close to the body's wording.
