# Applied 2026-12-04 (branching run): second reply under art a1 ("photography didn't kill painting"), so the
# branch forks: a1a (the speed and price are different) and a1b (photography did end one trade). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['met_miniatures']={'title':'Metropolitan Museum of Art: American portrait miniatures of the nineteenth century (essay, 2004)','url':'https://www.metmuseum.org/essays/american-portrait-miniatures-of-the-nineteenth-century'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/art.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
a1b={'id':'a1b','w':'c','s':2,
 't':'Photography did kill one kind of painting',
 'x':"Painting survived, but the painters closest to what the camera did lost their trade. After the daguerreotype arrived in 1839, many portrait miniaturists gave up as clients moved to the new medium, and miniature painting became a lost art.",
 'src':['met_miniatures'],'checked':'2026-12',
 'body':[
 "This reply answers the claim that photography didn't kill painting, because each new medium displaced some work but created more creative work overall. It says the overall picture hides who paid: the artists whose work the new tool copied most closely.",
 "Its example comes from the Metropolitan Museum of Art's history of American portrait miniatures, tiny watercolor portraits on ivory that clients wore or kept close. In the early 1800s the trade thrived, and most leading oil portraitists also painted miniatures or hired an apprentice to. After the daguerreotype was invented in 1839, the museum's essay says, many miniaturists abandoned the art as clients moved to the new medium. Some adapted by coloring photographs or offering both in the same studio. As photography spread and got cheaper, miniature painting disappeared.",
 "The example shows that 'painting survived' and 'painters were fine' are different claims, and that the loss fell on the people doing the work the new tool did best, as commissioned and illustration work may now. It doesn't show that today's artists will fare the same way, or deny that photography opened new creative work. Some miniaturists made the move to the new medium."],
 'cx':'Whether "more creative work overall" makes up for the specific trades a new tool wipes out.',
 'tk':'The history supports both sides: the medium survived and new art forms grew, while one trade vanished within a generation or so. Which half matters more is a values question.',
 'kind':'values','n':[]}
by['a1']['n'].append('a1b')
i=[x['id'] for x in N].index('a1a1a'); N.insert(i+1,a1b)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in a1b['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): all 9 (title "Photography did kill
# miniature painting"; "many of the painters"; daguerreotype glossed; wording kept to the source's "wear and
# display", "more popular and accessible", "lost art"; a close paraphrase reworded; repeated last sentence cut;
# no unsourced timespan in the take; "displaces" in the crux).
