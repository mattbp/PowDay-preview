# Opens the built page (real data) in Chromium on phones and a computer, goes through the six popups and prints pictures (PIC name base64) and words
import base64, functools, http.server, sys, threading
from playwright.sync_api import sync_playwright
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
threading.Thread(target=http.server.ThreadingHTTPServer(("127.0.0.1", 8770), functools.partial(Quiet, directory="page")).serve_forever, daemon=True).start()
HOME = "http://127.0.0.1:8770/"
def pic(g, name): print("PIC", name, base64.b64encode(g.screenshot(type="jpeg", quality=85)).decode(), flush=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h, theme in ((390, 844, "dark"), (360, 740, "light"), (320, 640, "light"), (1280, 800, "light")):
        x = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=2 if w < 700 else 1, color_scheme=theme, has_touch=w < 700, is_mobile=w < 700, locale="en-US", timezone_id="America/Los_Angeles")
        g = x.new_page(); g.set_default_timeout(8000); g.on("pageerror", lambda e: print("BAD", e, flush=True))
        g.route("**/*", lambda r: r.continue_() if r.request.url.startswith((HOME, "data:")) else r.abort())
        g.add_init_script("localStorage.setItem('powday.tipsmock.toured', '1')")
        g.goto(HOME); g.wait_for_selector("#rows li .two"); g.wait_for_timeout(500)
        for n in (1, 2):
            r = g.evaluate("i => { const li = document.querySelector(`#rows li[data-id='${i}']`); li.scrollIntoView({ block: 'center' }); const r = li.querySelectorAll('.spot')[1].getBoundingClientRect(); return [r.left + 15, r.bottom - 5]; }", "crystal-mountain-wa")
            (g.touchscreen.tap if w < 700 else g.mouse.click)(*r); g.wait_for_timeout(1200); pic(g, f"{w}{theme}-{n}"); g.locator("#popup .x").click(); g.wait_for_timeout(200)
        g.evaluate("localStorage.setItem('powday.tipsmock.tips', JSON.stringify(['two', 'two', 'bars']))"); g.reload(); g.wait_for_selector("#rows li .two"); g.wait_for_timeout(500)
        for i, name in (("mount-ashland-or", "Ashland"), ("mt-washington-bc", "Mt. Washington"), ("boreal-mountain-ca", "Boreal")):
            g.locator("#search").fill(name); g.wait_for_timeout(500)
            if not g.locator(f"#rows li[data-id='{i}']").count(): print('SAY no row', i); continue
            r = g.evaluate("i => { const li = document.querySelector(`#rows li[data-id='${i}']`); li.scrollIntoView({ block: 'center' }); const r = li.querySelectorAll('.spot')[1].getBoundingClientRect(); return [r.left + 15, r.bottom - 5]; }", i)
            (g.touchscreen.tap if w < 700 else g.mouse.click)(*r); g.wait_for_timeout(600); print("SAY line", i, g.evaluate("[...document.querySelectorAll('.sure>p')].map(p => p.className + ':' + p.textContent).join(' | ')"), flush=True)
            if g.evaluate("!!document.querySelector('.sure>.on .conf')"):
                g.wait_for_timeout(900); print("SAY", w, theme, i, g.evaluate("document.getElementById('hint')?.outerHTML"), g.evaluate("document.querySelector('.sure>.on .conf').title"), flush=True); pic(g, f"{w}{theme}-3"); g.locator("#popup .x").click(); break
            if g.evaluate("document.getElementById('popup').open"): g.locator("#popup .x").click()
            g.wait_for_timeout(150)
        g.locator("#search").fill(""); g.wait_for_timeout(300); g.locator("#skier").click(); g.locator("#skiers .gear").click(); g.wait_for_timeout(300); pic(g, f"{w}{theme}-settings")
        print("SAY fold inside", g.evaluate("(r => [r.top, r.bottom, innerHeight])(document.querySelector('#skiers .fold').getBoundingClientRect())"), flush=True)
        x.close()
print("DONE")
