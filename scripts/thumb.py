# Writes dist/thumb.png (1200x630) from the built page, for gallery cards and link previews.
# Needs Playwright and Chrome: python3 scripts/thumb.py [path-to-chrome]
import sys, pathlib
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent
chrome = sys.argv[1] if len(sys.argv) > 1 else "/usr/bin/google-chrome"
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=chrome, args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto((root / "dist/index.html").as_uri() + "#n2"); pg.wait_for_timeout(900)
    pg.evaluate("document.getElementById('stage').scrollIntoView()"); pg.wait_for_timeout(600)
    pg.screenshot(path=str(root / "dist/thumb.png")); b.close()
print("wrote dist/thumb.png")
