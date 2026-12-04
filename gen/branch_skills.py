# Applied 2026-12-04 (branching run): second replies in skills so s0 and s1 no longer have one reply each.
# s0b (defender: guarded tutors avoided the loss) and s1b (critic: GPS did weaken a skill). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['bastani_pnas25']={'title':'Bastani et al.: Generative AI without guardrails can harm learning, evidence from high school mathematics (PNAS, 2025)','url':'https://doi.org/10.1073/pnas.2422633122'}
S['gps_spatial20']={'title':'Dahmani and Bohbot: Habitual use of GPS negatively impacts spatial memory during self-guided navigation (Scientific Reports, 2020)','url':'https://pmc.ncbi.nlm.nih.gov/articles/PMC7156656/'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/skills.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}

s0b={'id':'s0b','w':'d','s':2,
 't':'Built to coach, AI tutors avoided the loss',
 'x':"The harm shows up when AI hands over answers. In a large school trial, students given a chatbot that only offered hints did as well on the final exam as students with no AI, while those given an unrestricted chatbot did worse.",
 'src':['bastani_pnas25','nber_khanmigo26'],'checked':'2026-12',
 'by':'Education researchers and makers of tutoring tools',
 'body':[
 "This reply answers the claim that handing off thinking to AI weakens it. It says the damage depends on how the tool is built: a tool that gives answers invites people to skip the work, while one that withholds them can keep people doing it.",
 "Its main evidence is a randomized trial with nearly 1,000 students at a Turkish high school in fall 2023, published in PNAS in 2025. One group practiced math with a plain chatbot, one with a version that teachers had set up to give step-by-step hints instead of answers, and one with books and notes only. During practice, both AI groups scored far higher. On a later exam without AI, the plain-chatbot group scored 17% below the no-AI group, and the hint-only group scored about the same as it. The authors read this as students leaning on the plain chatbot instead of learning the method.",
 "The trial shows that a guarded design can avoid the loss; it does not show that such tools make students better thinkers. The hint-only group only matched the group without AI. A two-year 2026 trial in 18 Tennessee middle schools, with Khan Academy's tutor set to coach instead of answer, found small gains similar to Khan Academy practice without AI, and most students rarely engaged it in real dialogue. Design can remove one harm; getting students to use the tool well is a separate problem."],
 'cx':'Whether the tools people actually use will be built to coach, and whether people will use them that way.',
 'tk':'The trial is strong evidence that design matters. It supports guarded tools in schools, but not the stronger claim that AI will make people sharper.',
 'kind':'facts','n':[]}

s1b={'id':'s1b','w':'c','s':2,
 't':'GPS did weaken a skill',
 'x':"The comparison cuts the other way for GPS. In a Montreal study, drivers who had used GPS more over their lives had worse spatial memory when finding their way without it, and in a small three-year follow-up, heavier use went with a steeper decline.",
 'src':['gps_spatial20'],'checked':'2026-12',
 'body':[
 "This reply answers the claim that calculators and GPS didn't make us dumber. It says at least one of those tools did wear down the skill it replaced, so the comparison is a reason for care.",
 "Its evidence is a 2020 study in Scientific Reports of 50 young adults in Montreal who drove at least four days a week. Those with more lifetime GPS use relied less on memory-based ways of finding their way and drew less accurate maps of a virtual maze they had learned. Three years later, 13 of them were tested again. Those who had used GPS more in the meantime showed a steeper drop in spatial memory. Their own sense of direction had not changed, which the authors take as a sign that the GPS use came first and the decline followed, not the other way around.",
 "The study is small, especially its follow-up, and the authors warn against strong conclusions and call for a larger replication. It covers one skill, finding one's way, and says nothing directly about writing or reasoning. It also doesn't show the trade was a bad one: many people may be content to lose a skill they no longer need. What it shows is that 'the old tools did no harm' is not a safe assumption."],
 'cx':'Whether a skill lost to a tool is a real loss, or a fair trade for attention spent elsewhere.',
 'tk':'The GPS finding is suggestive but rests on a small sample. It weakens the calculator-and-GPS comparison more than it proves that AI will do the same to thinking.',
 'kind':'values','n':[]}

def insert_after(pid,node):
    i=[x['id'] for x in N].index(pid)
    # place after the parent's existing subtree entries that follow it
    N.insert(i+1,node)
by['s0']['n'].append('s0b'); insert_after('s0',s0b)
by['s1']['n'].append('s1b'); insert_after('s1',s1b)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
for n in (s0b,s1b): print(n['id'],sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): 7 of 8. Titles softened (s1b "GPS use
# went with a weaker skill"; s0b "Built to give hints, a chatbot avoided the loss"), "unassisted/later exam",
# "statistically the same", the authors' hedge ("likely came first"), "did not decline", the NBER working-paper
# status and the median-student usage figure. Not applied: crediting the "leaned on the chatbot" reading to the
# Wharton summary; Wharton attributes it to the paper itself ("According to the paper...").
