import json
f='data/threads/wealth.json'; t=json.load(open(f)); D={n['id']:n for n in t['nodes']}
D['wr1a']['body']=[
 "The defender's point is that the gains from AI don't flow only to a small group of owners, because many households own stock, mostly indirectly. Gallup's April 2025 reading is that 62% of US adults own stock, matching 2024 and up from 61% in 2023. Gallup counts individual stocks plus stocks held through a mutual fund or a retirement account such as a 401(k) or IRA, so most of that ownership is through funds.",
 "The same page shows who is left out. Ownership is 87% in households earning $100,000 or more, 71% in middle-income households ($50,000 to $99,999) and 28% in households earning under $50,000. By age it is 44% for 18-to-29-year-olds, 65% for 30 to 49, 72% for 50 to 64 and 61% for 65 and over. It was 62% on average from 2001 to 2007, mostly below 60% after the 2008 financial crisis (with lows of 52% in 2013 and 2016), and back above 60% in 2023.",
 "Gallup surveys by telephone and reports a combined sample of 2,007 US adults across the 2024 and 2025 readings, with a margin of sampling error of plus or minus four percentage points. The figure says how many people own some stock, not how much they own, which is the critic's reply: ownership is broad but shallow."]
json.dump(t,open(f,'w'),indent=1,ensure_ascii=False); open(f,'a').write('\n')
