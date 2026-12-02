# Applied 2026-12-02: opening body for slowing sl0 (MASAI full results, Lancet 2026; rentosertib Phase III).
# No new sources (masai, insilico already on file). Do not re-run.
import json
f='data/threads/slowing.json'; t=json.load(open(f)); n={x['id']:x for x in t['nodes']}['sl0']
n['body']=[
"This opening argues that slowing AI has a human cost. AI is already helping find disease and design medicines, so each year of delay means people who could have been helped are not.",
"Its strongest evidence is medical. The MASAI trial in Sweden, with about 106,000 women and full results in The Lancet in 2026, compared AI-supported mammogram reading with the usual two human readers. The AI arm found 29% more cancers without more false alarms, cut the radiologists' reading load by 44%, and had 12% fewer cancers turn up between screening rounds (82 against 93), the cases that tend to be more aggressive.",
"The second example is rentosertib, a drug for a scarring lung disease. Its developer, Insilico Medicine, says both its target and the molecule were found with its AI tools. A final-stage (Phase III) trial of 320 patients over 52 weeks began in 2026, after a small, 12-week earlier study showed promising signs. Approval would take three to four years even if all goes well.",
"The opening shows real, measured benefits from some AI tools. It doesn't show that the slowdowns people propose would touch tools like these, and the drug's results are still unproven.",
]
n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n'); print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): all 5 (earlier-analysis label on 29%
# and 44%; two near-copies reworded; "12-week study" without "small"; disease named).
