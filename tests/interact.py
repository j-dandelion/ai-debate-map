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
    ph=page(390,844);ph.screenshot(path=OUT+"/b_ph_top.png");ph.click("[data-thread=never]");ph.wait_for_timeout(900);ph.screenshot(path=OUT+"/b_ph_reader.png")
    print("ph sw",ph.evaluate("document.documentElement.scrollWidth"),"reader",ph.locator("#rhead").is_visible(),"footer",ph.locator("#rfoot").is_visible())
    ph.evaluate("document.getElementById('sbody').scrollTop=1e6");ph.wait_for_timeout(300);print("progress",ph.evaluate("document.getElementById('rprogbar').style.width"));ph.screenshot(path=OUT+"/b_ph_bottom.png")
    ph.click("#rhead [data-outline]");ph.wait_for_timeout(400);print("outline",ph.locator("#outline").is_visible(),ph.locator("#outline .pit").count());ph.screenshot(path=OUT+"/b_ph_outline.png")
    ph.click("#outline .pit >> nth=0");ph.wait_for_timeout(500);print("after outline",ph.evaluate("location.hash"),"sheet",ph.locator("#sheet").is_visible(),"outline",ph.locator("#outline").is_visible())
    if ph.locator("#rfoot .choice").count():
        ph.click("#rfoot .choice >> nth=0");ph.wait_for_timeout(500);print("reply",ph.evaluate("location.hash"))
    ph.goto(U+"#ab1");ph.wait_for_timeout(700);ph.evaluate("window.scrollTo(0,document.getElementById('stage').getBoundingClientRect().top+scrollY-52)");ph.wait_for_timeout(200)
    ph.click("#sbody [data-xr]");ph.wait_for_timeout(400);ph.click("#rfoot [data-back]");ph.wait_for_timeout(400);print("xr back",ph.evaluate("location.hash"))
    # Asserted phone checks: the reader, the footer, the outline and focus must behave, not just print.
    ph2=page(390,844,"#m4a1a");ph2.evaluate("window.scrollTo(0,document.getElementById('stage').getBoundingClientRect().top+scrollY-52)");ph2.wait_for_timeout(200)
    assert ph2.locator("#rhead").is_visible() and ph2.locator("#rfoot").is_visible(), "phone reader not shown"
    assert ph2.locator("#sbody .who span").last.inner_text()=="Reply 4", "depth label"
    assert ph2.evaluate("document.documentElement.scrollWidth")<=390, "phone page scrolls sideways"
    ph2.click("#rhead [data-outline]");ph2.wait_for_timeout(300)
    assert ph2.locator("#outline .here").count()==1, "You are here missing when outline opens"
    ph2.click("#outline .ptog >> nth=0");ph2.wait_for_timeout(200)
    ph2.click("#outline [data-reader]");ph2.wait_for_timeout(200)
    ph2.click("#rhead [data-outline]");ph2.wait_for_timeout(300)
    assert ph2.locator("#outline .here").count()==1, "You are here stays hidden after reopen"
    assert ph2.evaluate("document.activeElement.textContent.trim()").startswith("Back to reading"), "focus on outline open"
    # Phone reader is a fixed full-screen overlay: the page behind must not scroll, and Close must return to the page.
    ph3=page(390,844);ph3.evaluate("scrollTo({top:300,behavior:'instant'})");ph3.wait_for_timeout(150);y0=ph3.evaluate("scrollY")
    ph3.evaluate("document.querySelector('[data-thread=never]').click()");ph3.wait_for_timeout(600)
    box=ph3.evaluate("(()=>{const r=document.getElementById('stage').getBoundingClientRect();return [r.top,r.height,innerHeight]})()")
    assert box[0]==0 and abs(box[1]-box[2])<1, ("reader not full screen",box)
    ph3.mouse.move(200,300);ph3.mouse.wheel(0,3000);ph3.wait_for_timeout(300);ph3.mouse.wheel(0,3000);ph3.wait_for_timeout(300)
    assert ph3.evaluate("scrollY")==300, "page scrolled under the reader"
    ph3.keyboard.press("Escape");ph3.wait_for_timeout(200)
    assert not ph3.locator("#stage.rdr").count(), "Escape did not close the reader"
    assert ph3.evaluate("scrollY")==y0 and not ph3.evaluate("document.documentElement.classList.contains('lock')"), "page not restored"
    print("errors",errs);b.close()
