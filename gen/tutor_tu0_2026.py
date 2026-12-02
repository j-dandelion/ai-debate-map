# Applied Dec 2, 2026 (2025-source sweep: tutor tu0 gets the first large 2026 trials; sourced from search excerpts because WebFetch hit its limit). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['nber_khanmigo26']={'title':'Oreopoulos and Low: One Click Away, AI tutoring with Khanmigo in a two-year school experiment (NBER Working Paper 35620, 2026)','url':'https://www.nber.org/papers/w35620'}
S['eedi_74_26']={'title':'The 74: Five things you should know about the new AI tutor study (Eedi and Google DeepMind, 2026)','url':'https://www.the74million.org/article/five-things-you-should-know-about-new-ai-tutor-study/'}
S['iza_poorschools26']={'title':'IZA Discussion Paper 19025: Making AI tutoring work for poorer schools (Oct 2026)','url':'https://docs.iza.org/dp19025.pdf'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/tutor.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['tu0']
n['body'][1]="The argument began as a claim about potential, and in 2026 the first large trials started to test it. In a randomized trial of 1,179 students in 10 UK public schools, an AI tutor built by Eedi with Google DeepMind matched expert human tutors at helping students fix mistakes in the moment, though a broader maths test didn't show clear gains. A two-year trial in 18 Tennessee middle schools, using Khan Academy's tutor Khanmigo set to coach rather than give answers, found gains similar to Khan Academy practice without AI. A World Bank-linked review of trials in Ghana, Nigeria and Sierra Leone found AI-supported programs could raise learning measured without AI."
n['src']=['nber_khanmigo26','eedi_74_26','iza_poorschools26']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in n['body']))
# Before review: added learnlm_oct26 (Google's own report of the same trial, source of the Star Maths line).
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 5 of 6 ("recent trials", trials
# still rare, Eedi trial reworded with the remediation comparison attributed to Google's report, the
# Khanmigo study's authors named, IZA paper described as a discussion paper with its caveat). URLs all came
# from search results this session; not re-fetched (WebFetch hit its usage limit).
