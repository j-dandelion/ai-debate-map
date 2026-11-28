#!/usr/bin/env python3
"""Build dist/index.html from src/template.html + src/data.js."""
from pathlib import Path
root = Path(__file__).resolve().parent.parent
t = (root / "src/template.html").read_text()
d = (root / "src/data.js").read_text()
t = t.replace("__DATA__", d).replace(
    '$("#nsrc").textContent=keys.length;',
    '$("#nsrc").textContent=keys.length;q.placeholder=`Search all ${NODES.length} moves`;')
(root / "dist").mkdir(exist_ok=True)
(root / "dist/index.html").write_text(t)
print("built dist/index.html", len(t), "bytes")
