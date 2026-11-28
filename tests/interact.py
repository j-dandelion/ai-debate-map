from playwright.sync_api import sync_playwright
import sys, os, shutil, tempfile
# Interaction test: loads dist/index.html at 1440, 1024 and 390px, clicks through, prints errors [] when clean.
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
U="file://"+os.path.join(ROOT,"dist","index.html")
OUT=tempfile.mkdtemp(prefix="dm-shots-")
CHROME=shutil.which("google-chrome") or "/usr/bin/google-chrome"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME,args=["--no-sandbox"])
    errs=[]
    def page(w,h,hv=""):
        pg=b.new_page(viewport={"width":w,"height":h})
        pg.on("pageerror",lambda e:errs.append(str(e)))
        pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
        pg.goto(U+hv);pg.wait_for_timeout(900);return pg
    pg=page(1440,900);pg.screenshot(path=OUT+"/b_top.png")
    pg.click("[data-thread=never]");pg.wait_for_timeout(900);pg.screenshot(path=OUT+"/b_never.png")
    print("sw",pg.evaluate("document.documentElement.scrollWidth"))
    pg.click(".choice >> nth=1");pg.wait_for_timeout(500);pg.click(".choice >> nth=0");pg.wait_for_timeout(500)
    print("cur",pg.evaluate("location.hash"))
    pg.goto(U+"#fa1");pg.wait_for_timeout(800);pg.evaluate("document.getElementById('stage').scrollIntoView()");pg.wait_for_timeout(500);pg.screenshot(path=OUT+"/b_small.png")
    pg.goto(U+"#x1a1a1a");pg.wait_for_timeout(800);pg.evaluate("document.getElementById('stage').scrollIntoView()");pg.wait_for_timeout(500);pg.screenshot(path=OUT+"/b_big.png")
    print("nextup",pg.locator(".nextup button").count())
    pg.click("#minbtn");pg.wait_for_timeout(400);pg.screenshot(path=OUT+"/b_min.png");pg.click("#minbtn")
    pg.keyboard.press("/");pg.wait_for_timeout(300);pg.keyboard.type("water");pg.wait_for_timeout(300);print("results",pg.locator("#res button").count(),"marks",pg.locator("#res mark").count())
    pg.keyboard.press("ArrowDown");pg.keyboard.press("ArrowDown");pg.keyboard.press("Enter");pg.wait_for_timeout(600);print("after search",pg.evaluate("location.hash"),pg.locator("#nav.open").count())
    pg2=page(1024,800,"#gs2a");pg2.evaluate("document.getElementById('stage').scrollIntoView()");pg2.wait_for_timeout(500);pg2.screenshot(path=OUT+"/b_mid.png")
    ph=page(390,844);ph.screenshot(path=OUT+"/b_ph_top.png");ph.click("[data-thread=never]");ph.wait_for_timeout(900);ph.screenshot(path=OUT+"/b_ph_map.png")
    print("ph sw",ph.evaluate("document.documentElement.scrollWidth"))
    ph.click("#grab");ph.wait_for_timeout(400);ph.screenshot(path=OUT+"/b_ph_full.png");print("state",ph.evaluate("document.getElementById('sheet').dataset.state"))
    ph.click(".choice >> nth=0");ph.wait_for_timeout(500);ph.click("#grab");ph.wait_for_timeout(400);print("state2",ph.evaluate("document.getElementById('sheet').dataset.state"));ph.screenshot(path=OUT+"/b_ph_peek.png")
    print("errors",errs);b.close()
