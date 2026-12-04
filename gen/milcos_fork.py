# Applied 2026-12-04 (hour run): critic second reply under milcos mc1a ("elected officials decide how the military
# operates; vendors don't"): mc1a2, a large vendor has already cut off a military unit under its own terms. Do not re-run.
import json
S=json.load(open('data/sources.json'))
S['tc_msft_8200']={'title':'TechCrunch: Microsoft cuts cloud services to Israeli military unit over Palestinian surveillance (Sept 25, 2025)','url':'https://techcrunch.com/2025/09/25/microsoft-cuts-cloud-services-to-israeli-military-unit-over-palestinian-surveillance'}
json.dump(S,open('data/sources.json','w'),indent=1,ensure_ascii=False); open('data/sources.json','a').write('\n')
f='data/threads/milcos.json'; t=json.load(open(f)); N=t['nodes']; by={x['id']:x for x in N}
m={'id':'mc1a2','w':'c','s':2,
 't':'A large vendor has already cut off a military unit under its terms',
 'x':"Vendor limits on military use aren't new. In September 2025 Microsoft disabled Azure storage and some AI services used by an Israeli military intelligence unit, after a Guardian report that the unit stored data from surveilling Palestinians' phone calls. Microsoft cited terms of service that bar mass surveillance of civilians.",
 'src':['tc_msft_8200'],'checked':'2026-12',
 'body':[
 "This reply answers the claim that elected officials and the chain of command, not vendors, decide how a military uses a tool. It says suppliers already write limits into their terms and enforce them against military customers, and that this has been treated as an ordinary business decision.",
 "In September 2025 Microsoft ended certain subscriptions held by Israel's Ministry of Defense, covering Azure cloud storage and some AI services, after an internal review. The review followed a Guardian report that Unit 8200, Israel's military intelligence unit, kept data from phone calls intercepted in Gaza and the West Bank on Azure. Microsoft's president, Brad Smith, wrote that the company does not provide technology to facilitate mass surveillance of civilians, and that its standard terms of service prohibit that use. The review was still under way when TechCrunch reported the decision.",
 "This shows that a major supplier has enforced a usage limit against a military customer, on the same kind of ground Anthropic cites. It doesn't settle the parent's point about a country's own armed forces: Microsoft acted against a foreign government's unit, not its home government, and the reports describe an after-the-fact cutoff rather than limits set before a contract. It also comes from a company deciding on its own terms, which is exactly what the parent questions."],
 'cx':'Whether a supplier enforcing its own usage terms against a military customer is ordinary business or an intrusion on decisions that belong to governments.',
 'tk':"Suppliers do enforce terms against military customers, as Microsoft did. Whether that should extend to a company's home government is the open part.",
 'kind':'values','n':[]}
by['mc1a']['n'].append('mc1a2')
i=[x['id'] for x in N].index('mc1a1')
# insert after mc1a's existing subtree end (after the last mc1a1* node)
j=max(k for k,x in enumerate(N) if x['id'].startswith('mc1a1'))
N.insert(j+1,m)
open(f,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
print(sum(len(p.split()) for p in m['body']))
# Reviewer fixes applied afterwards in place (Haiku review, Dec 4, 2026): all 4 (Smith's statement paraphrased and
# marked as Microsoft's own account; "ordinary business decision" cut; one case, not "aren't new", and the Ministry
# of Defense as the account holder; the Anthropic comparison tied to mass surveillance, which the opening states).
