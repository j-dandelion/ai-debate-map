#!/usr/bin/env python3
"""Dump every parent -> reply pair so an independent reviewer can judge whether each reply answers its parent.
Usage: python3 scripts/coherence_dump.py OUTDIR   (writes one .txt per debate plus group1..5.txt of about 12 debates each)
Failure types to flag: DRIFT, TALKS PAST (strawman), WRONG SIDE / NOT A REPLY, DANGLING REFERENCE, LEAPS, title/text mismatch."""
import json, glob, os, sys
out = sys.argv[1] if len(sys.argv) > 1 else 'coh'
os.makedirs(out, exist_ok=True)
files = sorted(glob.glob(os.path.join(os.path.dirname(__file__), '..', 'data', 'threads', '*.json')))
blocks = {}
for f in files:
    t = json.load(open(f)); N = {n['id']: n for n in t['nodes']}; b = []
    for n in t['nodes']:
        for c in n['n']:
            r = N[c]
            b.append(f"[{n['id']}] ({n['w'].upper()}) {n['t']}\n  {n['x']}\n  --> reply [{c}] ({r['w'].upper()}) {r['t']}\n  {r['x']}\n")
    blocks[t['id']] = "\n".join(b)
    open(os.path.join(out, t['id'] + '.txt'), 'w').write(blocks[t['id']])
ids = list(blocks); k = -(-len(ids) // 5)
for g in range(5):
    open(os.path.join(out, f'group{g+1}.txt'), 'w').write("\n\n".join(f"=== {i} ===\n{blocks[i]}" for i in ids[g*k:(g+1)*k]))
print(len(ids), 'debates ->', out)
