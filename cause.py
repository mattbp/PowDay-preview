# Why the bubble may stay away: the page as it was (page/old) and as it is now, in the situations of Matt's phone
import functools, http.server, sys, threading, traceback
from playwright.sync_api import sync_playwright
HOME = "http://127.0.0.1:8790/"
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
threading.Thread(target=http.server.ThreadingHTTPServer(("127.0.0.1", 8790), functools.partial(Quiet, directory="page")).serve_forever, daemon=True).start()
KEY = "powday.tipsmock.tips"
SPOT = "([name, i]) => { const li = [...document.querySelectorAll('#rows li')].find(l => l.innerText.includes(name)); li.scrollIntoView({ block: 'center' }); const r = li.querySelectorAll('.spot')[i].getBoundingClientRect(); return [r.left + r.width / 2, r.bottom - 6]; }"
LOOK = "() => ({ bubble: document.getElementById('hint')?.innerText.replace(/\\s+/g, ' ') ?? null, popup: document.getElementById('popup').open, bar: document.getElementById('says').innerText })"
def case(b, page, what, stored=None, framed=False, twice=False, hidden=False, times=1, name="Crystal Mountain"):
    x = b.new_context(viewport={"width": 412, "height": 800}, has_touch=True, is_mobile=True, color_scheme="dark", timezone_id="America/Los_Angeles"); g = x.new_page(); g.route("**/*", lambda r: r.continue_() if r.request.url.startswith((HOME, "data:")) else r.abort())
    if hidden: x.add_init_script("Object.defineProperty(document, 'hidden', { get: () => window.HID ?? false })")
    if framed:
        g.set_content(f"<style>*{{margin:0}}iframe{{border:0;width:100vw;height:100vh;display:block}}</style><iframe sandbox='allow-scripts' src='{HOME}{page}index.html'></iframe>"); g.wait_for_timeout(1500); f = g.frames[1]
    else:
        if stored is not None: x.add_init_script(f"if (!sessionStorage.once) {{ sessionStorage.once = 1; localStorage.setItem('{KEY}', {stored!r}); }}")
        g.goto(HOME + page + "index.html"); f = g.main_frame
    f.wait_for_selector("#rows li .two")
    if name == "Revelstoke": f.fill("#search", name); f.evaluate("document.activeElement.blur()")
    g.wait_for_timeout(500); keeps = f.evaluate("() => { try { localStorage.length; return true; } catch { return false; } }"); out = []
    for k in range(times):
        p = f.evaluate(SPOT, [name, 2]); g.touchscreen.tap(*p)
        if hidden: f.evaluate("window.HID = true")
        if twice: g.wait_for_timeout(200); q = f.evaluate("() => { const r = document.querySelector('#popup h2').getBoundingClientRect(); return [r.left + 90, r.bottom + 60]; }"); g.touchscreen.tap(*q)
        g.wait_for_timeout(1200); s = f.evaluate(LOOK); out.append("yes" if s["bubble"] else "no" if s["popup"] else "popup closed"); bar = s["bar"]
        f.evaluate("document.getElementById('popup').close()"); g.wait_for_timeout(100)
    print("SAY", page or "new/", "|", what, "| storage", keeps, "| bubble:", " ".join(out), "| bar:", bar, "| then:", f.evaluate(LOOK)["bar"], flush=True); x.close()
with sync_playwright() as p:
    b = p.chromium.launch()
    for page in ("old/", ""):
        for a in (dict(what="fresh browser"), dict(what="round 1 was tried here before", stored="split", times=2), dict(what="storage blocked, in a frame", framed=True, times=7), dict(what="a second tap after 0.2 s", twice=True), dict(what="page says it is hidden", hidden=True), dict(what="no + number", name="Revelstoke")):
            try:
                case(b, page, **a)
            except Exception: print("BAD", page, a["what"], traceback.format_exc()[-500:], flush=True)
print("DONE")
