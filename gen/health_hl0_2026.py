# Applied Dec 2, 2026 (2025-source sweep: health hl0 body with the 2026 status of the nH Predict case and UnitedHealth's position). Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['afslaw_uhc26']={'title':'ArentFox Schiff: Federal court orders broad discovery against UHC in AI coverage denial lawsuit (2026)','url':'https://www.afslaw.com/perspectives/alerts/federal-court-orders-broad-discovery-against-uhc-ai-coverage-denial-lawsuit'}
S['lokken_sched26']={'title':'Estate of Lokken v. UnitedHealth Group, D. Minn.: scheduling order (Sept 18, 2026)','url':'https://litigationtracker.law.georgetown.edu/wp-content/uploads/2023/11/Estate-of-Gene-B.-Lokken-The-et-al-v.-UnitedHealth-Group-Inc.-et-al_2026.09.18_SCHEDULING-ORDER.pdf'}
S['uhc_aifaq']={'title':'UnitedHealthcare: AI for better care, your questions answered (company FAQ)','url':'https://www.uhc.com/employer/news-strategies/ai-for-better-care-faq'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/health.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
n=D['hl0']
n['body']=[
 "This opening starts from a worry about who decides. When an insurer's software predicts how much care a patient should need, the prediction can quietly become the limit on what gets paid for, even if the patient's own doctor disagrees.",
 "The leading case is a class action filed in 2023 against UnitedHealth and its naviHealth unit over a tool called nH Predict, used for rehab and nursing-home care under Medicare Advantage. The plaintiffs allege the company used its predictions in place of doctors' judgment, and that about 90% of the denials that were appealed got reversed. In 2025 a federal judge let some contract claims go forward, and in March 2026 a magistrate judge ordered UnitedHealth to turn over a wide range of internal records on how the tool was used. Briefing on whether the case can proceed as a class now runs into 2027, so no court has ruled on the merits.",
 "UnitedHealth disputes the claims. It says on its website that it doesn't use AI to make coverage decisions or adverse claim decisions, and in court it has described nH Predict as a care-planning aid, with medical directors deciding coverage.",
 "The move claims that AI shouldn't be the one deciding care, and uses this case as its example. The allegations are unproven so far.",
]
n['src']=['nhpredict','nhpredict_2025','afslaw_uhc26','lokken_sched26','uhc_aifaq']; n['checked']='2026-12'
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in n['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 2, 2026): 6 of 7 ("UnitedHealth Group and
# related defendants", "post-acute care", the Feb 16, 2027 class-certification deadline instead of a
# characterization, the filing's own words with a source for Doc. 152, the FAQ stated exactly, "a prominent
# case", closing says what the move doesn't claim). JSON note was a diff-display artifact.
