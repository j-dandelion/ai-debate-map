# Applied 2026-12-04 (rebalance run): defender reply under art a1b ("photography did kill miniature painting"):
# a1b1, many painters moved into the photography trade, and portraits reached people who could never afford
# them. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['cornell_handcolor']={'title':'Cornell University Library, Dawn\'s Early Light exhibition: Hand-colored photography','url':'https://exhibits.library.cornell.edu/DawnsEarlyLight/feature/hand-colored-photography'}
S['met_miniatures_cat']={'title':'Metropolitan Museum of Art: American Portrait Miniatures in The Metropolitan Museum of Art (catalogue, 2010)','url':'https://resources.metmuseum.org/resources/metpublications/pdf/American_Portrait_Miniatures_in_The_Metropolitan_Museum_of_Art.pdf'}
S['gilder_photo19']={'title':'Gilder Lehrman Institute of American History: Photography in nineteenth-century America','url':'https://www.gilderlehrman.org/history-resources/essays/photography-nineteenth-century-america'}
S['saretzky_njphoto']={'title':'Gary Saretzky: Nineteenth-century New Jersey photographers (history essay)','url':'http://www.gary.saretzky.com/photohistory/resources/photo_in_nj_July_2021.pdf'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/art.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m={'id':'a1b1','w':'d','s':2,
 't':'The painters moved into the new trade, and portraits reached everyone',
 'x':"The miniature faded, but many of its painters didn't vanish: some became photographers and others hand-colored photographs, a large trade of its own. Portraits went from an elite luxury to an ordinary purchase; Americans made about three million daguerreotypes in 1853 alone.",
 'src':['cornell_handcolor','met_miniatures_cat','gilder_photo19','saretzky_njphoto'],'checked':'2026-12',
 'body':[
 "This reply answers the point that photography did kill miniature painting, because clients left for the daguerreotype and the art was lost. It accepts that the form declined, and says the story of the people and the public is better than the story of the form.",
 "According to a Cornell University Library exhibition, portrait painters whose careers were threatened adapted quickly: some became photographers, others colored photographs for studios, and hand-coloring supported thousands of photographers for over a century. The Metropolitan Museum's catalogue of American miniatures says that by the 1860s most miniature painters had moved to other genres, found other work, or worked in photography studios taking or coloring portraits. Meanwhile the customer base changed completely. Painted portraits had been mostly for the wealthy; by 1850 a daguerreotype typically cost fifty cents to a dollar, the Gilder Lehrman Institute puts US output at about three million in 1853, and more than 95% of American daguerreotypes were portraits. Hand-colored photographs gave middle- and working-class families a 'painted' portrait of their own.",
 "This shows a tool that ended a craft form while keeping many of its workers employed and widening who could have the product. It doesn't show every miniaturist did well, and moving from painting to coloring photographs could mean lower status. Whether AI will open a comparable new trade for artists is not yet known."],
 'cx':'Whether "more creative work overall" makes up for the specific trades a new tool displaces.',
 'tk':'History shows both a lost form and a wider public with new jobs attached. Which counts more depends on whether one weighs the craft or the people and their customers.',
 'kind':'values','n':[]}
by['a1b']['n'].append('a1b1')
for k in ('cx','tk','kind'): by['a1b'].pop(k,None)  # no longer an end point
i=[x['id'] for x in N].index('a1b'); N.insert(i+1,m)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): all 10 (title "many" and "more
# people"; daguerreotype explained; "differs" not "better"; the 110 years attributed to the practice; Cornell
# paraphrase reworded; "widened"; price attributed to Saretzky as "had fallen to"; "could now afford"; plainer
# closing). Not done: splitting the access point into its own move (it answers the parent's crux about whether
# wider creative work makes up for displaced trades).
