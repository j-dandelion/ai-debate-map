# One-time edit (2026-11-28): source or mark the strong moves that had no source. Already applied; do not re-run.
import json
def load(p):
    raw=open(p).read(); return json.loads(raw),raw
def save(p,o,raw):
    json.dump(o,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write("\n" if raw.endswith("\n") else "")
S,sr=load('data/sources.json')
new={
"eea_late_lessons":("European Environment Agency: Late lessons from early warnings II, lead in petrol (2013)","https://www.eea.europa.eu/publications/late-lessons-2/late-lessons-chapters/late-lessons-ii-chapter-3"),
"fmti_2025":("Stanford CRFM and partners: The 2025 Foundation Model Transparency Index (Dec 2025)","https://crfm.stanford.edu/fmti/December-2025"),
"ftc_voice_npr":("NPR: A panicky call from a relative could be a thief using a voice clone, FTC warns (Mar 2023)","https://www.npr.org/2023/03/22/1165448073/that-panicky-call-from-a-relative-it-could-be-a-thief-using-a-voice-clone-ftc-warns"),
"deepfakes_demand":("Deepfakes on Demand: the rise of accessible non-consensual deepfake image generators (arXiv preprint, 2025)","https://arxiv.org/abs/2505.03859"),
"smithsonian_streets":("Smithsonian Magazine: When pedestrians ruled the streets","https://www.smithsonianmag.com/innovation/when-pedestrians-ruled-streets-180953396/"),
}
for k,(t,u) in new.items():
    assert k not in S; S[k]={"title":t,"url":u}
save('data/sources.json',S,sr)
edits={ # node id -> (file, changes)
 'ne2':('noethics',{'src':['eea_late_lessons']}),
 'hy1a':('hypocrisy',{'src':['fmti_2025']}),
 'd1a1a':('fakes',{'src':['ftc_voice_npr','deepfake']}),
 'd2a1':('fakes',{'src':['deepfakes_demand']}),
 'a1a':('art',{'src':['lawsuits','mgmtsci']}),
 'm1a1':('meta',{'src':['canaries','bartz','grok_ca','unpaid_toll']}),
 'm2a':('meta',{'src':['smithsonian_streets'],'s':2,'_drop':['why']}),
 'n2':('never',{'lg':True}),
 'n4a1':('never',{'lg':True}),
 'n5a':('never',{'lg':True}),
 'm3':('meta',{'lg':True}),
}
byf={}
for nid,(f,ch) in edits.items(): byf.setdefault(f,{})[nid]=ch
for f,d in byf.items():
    T,tr=load(f'data/threads/{f}.json')
    for n in T['nodes']:
        if n['id'] in d:
            for k,v in d[n['id']].items():
                if k=='_drop':
                    for x in v: n.pop(x,None)
                else: n[k]=v
            n['checked']='2026-11'
    save(f'data/threads/{f}.json',T,tr)
