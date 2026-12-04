# Applied 2026-12-04 (hour run): body for race rc3 ("the democracy-versus-dictatorship split is messier than the
# slogan"), a first reply with no body. Uses only facts already in its summary (Brennan Center Oct 2026; Cheng and
# Lim, ECGI 2025). Do not re-run.
import json
f='data/threads/race.json'; t=json.load(open(f)); m={x['id']:x for x in t['nodes']}['rc3']
assert not m.get('body')
m['body']=[
 "This reply answers the case for racing, which says democracies must build powerful AI before authoritarian rivals do. It doesn't deny that the two kinds of government differ. It says the slogan draws the line too cleanly, on both sides, and that a race framed as democracy against dictatorship hides how AI is actually controlled and used in each.",
 "On the US side, the leading models are built by private companies, not by the democratic government the slogan invokes, and that government is itself adopting AI for surveillance. The Brennan Center, a civil-liberties research group, reports that immigration agents use a face-recognition app on people they stop. It also reports that a 2025 White House budget-office memo, otherwise similar to a 2024 one, dropped some protections, such as requiring agencies to measure and reduce bias in the AI they use. On the Chinese side, a 2025 legal study by Cheng and Lim argues that the state is usually a non-controlling investor in its AI firms, and that limits on sharing data with the state apply in practice.",
 "This shows the line between the two systems is blurrier than the slogan suggests. It doesn't show the systems are alike, and the next reply sets out real differences in censorship rules, required cooperation with the state and independent courts. The Brennan Center is an advocacy-leaning research group, and the legal study is one reading of how Chinese firms are governed.",
]
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes (Haiku, 2026-12-04) applied after this script ran: hedged claims to
# match sources, labelled argument as argument, dated the appeal status, added critic
# caveats, plainer terms. See the commit message for the list.
