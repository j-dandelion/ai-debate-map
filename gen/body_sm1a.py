# Applied 2026-12-04 (hour run): body for sameness sm1a, a reply that had none. Built only from facts in its summary and
# sources already in the map. Do not re-run.
import json
f='data/threads/sameness.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}
assert not m['sm1a'].get('body')
m['sm1a']['body']=[
 "This reply answers the claim that AI can lift individual creativity, so sameness isn't a given. It uses the very study the claim cites, an experiment by Anil Doshi and Oliver Hauser published in Science Advances.",
 "In that experiment, writers given story ideas from AI produced stories rated more creative and better written, and the gains were especially large for less experienced writers. But the same study also compared the stories with one another, and found the AI-assisted stories were more similar to each other. Each writer gained, and the group as a whole lost variety. The study's own title puts both findings side by side: generative AI enhances individual creativity but reduces collective diversity.",
 "This shows that a gain for each person and a loss for the group can come from the same tool at the same time. It doesn't show how large the loss of variety is outside one experiment, or whether writers who use AI differently would avoid it.",
]
assert m['sm1a']['why']=='Comes straight from the same study the other side cites.'
m['sm1a']['why']='The study the other side cites reports the loss of variety itself, and the individual gains it found do not dispute it.'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['sm1a']['body']))

# Reviewer fixes (Haiku, 2026-12-04): 'especially large', no unstated baseline, no 'short stories', why field states the basis for strong. Declined: dropping the authors' first names (Anil R. Doshi and Oliver P. Hauser are the paper's authors).
