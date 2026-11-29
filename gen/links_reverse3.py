import json,glob
R=[("hy2a","ps2a","The same self-grading problem in chatbot-psychosis fixes."),
("ar0","a2","The case that AI opens creativity up to everyone."),
("ar0","ok3","The personal version: is it okay to use AI for art."),
("k1","ab2b","The abundance debate's version: does cheap AI break up power."),
("k1","op2","Whether closed models concentrate power, argued in the open-models debate."),
("ri1a","hy2a","The same problem with company self-reporting on safety."),
("et0","ok0","The personal question: is it okay to use AI at all."),
("s1a","ok1","Whether using AI is okay when the point is to learn."),
("ds0","ok2a","Passing AI's judgment off as your own."),
("ri2a","mr4","AI tools finding new results in computing and math."),
("cp2","b1a1","Requiring audits for harms like discrimination."),
("hl1","bn2","The benefits debate's medicine case, with the same Swedish screening trial."),
("j0","fa0","The dignity and meaning-of-work version of the jobs argument."),
("rs0","sf2","How strange AI failures complicate who is responsible."),
("x0","ri3","The labs' own statement that safe self-improvement is unsolved."),
("h1a","kd1","Companion chatbots and children."),
("mc2","rc5","The race debate's point that racing and slowing down aren't the only choices.")]
files={f:json.load(open(f)) for f in glob.glob('data/threads/*.json')}
idx={n['id']:(f,n) for f,t in files.items() for n in t['nodes']}
for a,b,note in R:
    assert a in idx and b in idx,(a,b)
    n=idx[a][1]; xr=n.setdefault('xr',[])
    if not any(x['to']==b for x in xr): xr.append({"to":b,"note":note})
for f,t in files.items(): json.dump(t,open(f,'w'),indent=1,ensure_ascii=False)
