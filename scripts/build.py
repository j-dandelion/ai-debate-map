#!/usr/bin/env python3
"""Build dist/index.html from src/template.html + data/ (assembled by scripts/assemble.js)."""
import json, subprocess
from pathlib import Path
root = Path(__file__).resolve().parent.parent
data = subprocess.run(["node", "-e", "process.stdout.write(JSON.stringify(require('./scripts/assemble.js')()))"],
                      cwd=root, capture_output=True, text=True, check=True).stdout
d = json.loads(data)
js = "\n".join(f"const {k} = {json.dumps(v, ensure_ascii=False)};" for k, v in d.items())
t = (root / "src/template.html").read_text().replace("__DATA__", js.replace("</", "<\\/"))
(root / "dist").mkdir(exist_ok=True)
(root / "dist/index.html").write_text(t)
print("built dist/index.html", len(t), "bytes")
