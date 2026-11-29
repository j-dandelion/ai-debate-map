# Accessibility audit with axe-core. Installs axe-core into tests/node_modules on first run.
# Prints the number of violations (should be 0) and any rule ids.
import os, subprocess, shutil, json
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__))
AXE=os.path.join(HERE,"node_modules","axe-core","axe.min.js")
if not os.path.exists(AXE):
    subprocess.run(["npm","install","--prefix",HERE,"axe-core","--no-save","--silent"],check=True)
U="file://"+os.path.join(os.path.dirname(HERE),"dist","index.html")
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=shutil.which("google-chrome") or "/usr/bin/google-chrome",args=["--no-sandbox"])
    tot=0
    for w,h in [(1440,900),(390,844)]:
        pg=b.new_page(viewport={"width":w,"height":h});pg.goto(U+"#n1");pg.wait_for_timeout(900)
        pg.add_script_tag(path=AXE)
        r=pg.evaluate("async()=>{const r=await axe.run(document);return r.violations.map(v=>[v.id,v.nodes.length])}")
        print(w,"violations:",r);tot+=len(r)
    pg=b.new_page(viewport={"width":390,"height":844});pg.goto(U+"#n1");pg.wait_for_timeout(900)
    pg.click("#rhead [data-outline]");pg.wait_for_timeout(700);pg.evaluate("document.querySelectorAll('#canvas .nd')[1].click()");pg.wait_for_timeout(300)
    pg.add_script_tag(path=AXE)
    r=pg.evaluate("async()=>{const r=await axe.run(document);return r.violations.map(v=>[v.id,v.nodes.length])}")
    print("390 map screen violations:",r);tot+=len(r)
    b.close()
print("total",tot)
