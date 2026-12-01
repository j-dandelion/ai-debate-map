# Rewrites first-person take lines (tk) in plain third person (owner request, Dec 1, 2026).
# Do not re-run after later edits to these takes: it would overwrite them with this text.
# New text per move id is in gen/tk_third_person.json. Only thread files that change are written.
import json, glob, os
ROOT = os.path.join(os.path.dirname(__file__), "..")
new = json.load(open(os.path.join(ROOT, "gen/tk_third_person.json")))
done = set()
for f in sorted(glob.glob(os.path.join(ROOT, "data/threads/*.json"))):
    t = json.load(open(f)); changed = False
    for n in t["nodes"]:
        if n["id"] in new and n.get("tk") != new[n["id"]]:
            n["tk"] = new[n["id"]]; changed = True; done.add(n["id"])
    if changed:
        open(f, "w").write(json.dumps(t, indent=1, ensure_ascii=False) + "\n")
missing = set(new) - done
print(f"rewrote {len(done)} takes; {len(missing)} already up to date or not found")
