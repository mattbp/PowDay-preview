# Opens the mock-up in Chromium the way a visitor would, on phones and a computer, checks what the tips do and prints pictures (PIC name base64)
import base64, functools, http.server, sys, threading, traceback
from playwright.sync_api import sync_playwright
WHICH = int(sys.argv[1]); HOME = f"http://127.0.0.1:{8770 + WHICH}/"
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
threading.Thread(target=http.server.ThreadingHTTPServer(("127.0.0.1", 8770 + WHICH), functools.partial(Quiet, directory="page")).serve_forever, daemon=True).start()
n = bad = 0
def ok(what, yes, more=""):
    global n, bad
    n += 1
    if not yes: bad += 1; print("BAD", what, more, flush=True)
def pic(g, name, bar=False):
    if not bar: g.add_style_tag(content="#mock{visibility:hidden}")
    g.wait_for_timeout(350); print("PIC", name, base64.b64encode(g.screenshot(type="jpeg", quality=85)).decode(), flush=True)
    g.evaluate("document.querySelectorAll('style').forEach(s=>{if(s.textContent==='#mock{visibility:hidden}')s.remove()})")
def visit(b, w, h, theme="dark", scale=2, x=None):
    x = x or b.new_context(viewport={"width": w, "height": h}, device_scale_factor=scale, color_scheme=theme, has_touch=w < 700, is_mobile=w < 700, locale="en-US", timezone_id="America/Los_Angeles")
    g = x.new_page(); g.set_default_timeout(8000); g.on("pageerror", lambda e: ok("no error", False, str(e)))
    g.route("**/*", lambda r: r.continue_() if r.request.url.startswith((HOME, "data:")) else r.abort())
    g.goto(HOME); g.wait_for_selector("#rows li .two"); g.wait_for_timeout(500); return x, g
HINT = "() => { const h = document.getElementById('hint'); if (!h) return null; const r = h.getBoundingClientRect(); return { text: h.innerText.replace(/\\s+/g, ' '), box: [r.left, r.top, r.right, r.bottom], vw: document.documentElement.clientWidth, vh: innerHeight }; }"
PART = "() => document.querySelector('#popup .parts .on')?.innerText.replace(/\\s+/g, ' ') ?? null"
def fits(tag, s): ok(tag + " bubble on screen", s and s["box"][0] >= 7 and s["box"][2] <= s["vw"] - 7 and s["box"][1] >= 0 and s["box"][3] <= s["vh"], s)
def scroll(g, y): g.evaluate("y => { dispatchEvent(new Event('wheel')); scrollBy(0, y); }", y); g.wait_for_timeout(250)
SPOT = "k => { const a = [...document.querySelectorAll('#rows .two')].filter(x => x.querySelector('span:not(.add)')).map(x => { const r = x.closest('.spot').getBoundingClientRect(); return { id: x.closest('li').dataset.id, text: x.innerText.replace(/\\s+/g, ''), x: r.left + r.width / 2, y: r.bottom - 6, i: [...x.closest('.spots').children].indexOf(x.closest('.spot')) }; }).filter(r => r.y > 200 && r.y < innerHeight - 160); return a[k] ?? null; }"
def tap(g, w, x, y): (g.touchscreen.tap if w < 700 else g.mouse.click)(x, y)
def look(g, k): g.locator(f"#mock [data-l='{k}']").click(); g.wait_for_timeout(100)
def run(b, w, h, theme="dark", pics=False):
    tag = f"{w}{theme[0]}"; x, g = visit(b, w, h, theme)
    g.wait_for_timeout(2500); ok(tag + " nothing on arrival", g.evaluate(HINT) is None)
    if pics: pic(g, f"{tag}-0-list")
    g.locator("#search").focus(); scroll(g, 5); g.wait_for_timeout(2200); ok(tag + " nothing while typing", g.evaluate(HINT) is None); g.evaluate("document.activeElement.blur()")
    scroll(g, 30); g.wait_for_timeout(1900); s = g.evaluate(HINT); ok(tag + " tip after a scroll and a pause", s); fits(tag, s); print("SAY", tag, "tip:", s and s["text"], flush=True)
    if pics: pic(g, f"{tag}-1-tip"); pic(g, f"{tag}-1-tip-bar", True)
    g.wait_for_timeout(1000); scroll(g, 60); ok(tag + " gone on a scroll", g.evaluate(HINT) is None)
    g.wait_for_timeout(2300); scroll(g, 200); g.wait_for_timeout(2300); ok(tag + " none again in this visit", g.evaluate(HINT) is None)
    g.close(); x, g = visit(b, w, h, x=x); scroll(g, 40); g.wait_for_timeout(2300); ok(tag + " none in the next visit", g.evaluate(HINT) is None)
    # 1: the popup's line
    s = g.evaluate(SPOT, 1) or g.evaluate(SPOT, 0); print("SAY", tag, "tapped", s, flush=True); tap(g, w, s["x"], s["y"]); g.wait_for_timeout(900)
    t = g.evaluate(PART); print("SAY", tag, "line:", t, flush=True); a, p = s["text"].strip('"').split("+"); a, p = a.strip(), p.replace("cm", ""); ok(tag + " popup's line is the tapped day", t and t.startswith("Sat") and f'{a}"' in t and f'{p[0]}' in t, [s, t]); ok(tag + " both lines about that day", "Saturday" in g.evaluate("() => document.querySelector('#popup .sure .on').innerText"), g.evaluate("() => document.querySelector('#popup .sure .on').innerText")); ok(tag + " no bubble in look 1", g.evaluate(HINT) is None)
    if pics: pic(g, f"{tag}-2-popup-line")
    for i in range(8):
        r = g.evaluate("i => { const r = document.querySelectorAll('#popup .col')[i].getBoundingClientRect(); return [r.left + r.width / 2, r.top + 14]; }", i); tap(g, w, *r); g.wait_for_timeout(900)
        t = g.evaluate(PART); d = g.evaluate("i => document.querySelectorAll('#popup .col .day')[i].innerText", i); print("SAY", tag, i, t, flush=True); ok(f"{tag} line follows to day {i}", t and t.startswith(d[:3]), [d, t])
        ok(f"{tag} line {i} on one row", g.evaluate("() => { const p = document.querySelector('#popup .parts .on'); return p.scrollWidth <= p.clientWidth && p.offsetHeight < 40; }"))
        if pics and i == 3: pic(g, f"{tag}-3-popup-other-day")
    g.keyboard.press("Escape"); g.wait_for_timeout(200)
    # 2: a bubble in the popup
    look(g, 2); s = g.evaluate(SPOT, 1) or g.evaluate(SPOT, 0); tap(g, w, s["x"], s["y"]); g.wait_for_timeout(700); ok(tag + " look 2 popup without bubble or line", g.evaluate(HINT) is None and g.evaluate(PART) is None)
    i = g.evaluate("() => [...document.querySelectorAll('#popup .col .amount')].findIndex(a => /\\d+\\+\\d/.test(a.innerText.replace(/\\s/g, '')))")
    r = g.evaluate("i => { const r = document.querySelectorAll('#popup .col .amount')[i].getBoundingClientRect(); return [r.left + r.width / 2, r.top + 8]; }", i); tap(g, w, *r); g.wait_for_timeout(700); s = g.evaluate(HINT); ok(tag + " look 2 bubble in the popup", s); fits(tag + " look 2", s)
    if pics: pic(g, f"{tag}-4-popup-bubble")
    g.keyboard.press("Escape"); g.keyboard.press("Escape"); g.evaluate("document.getElementById('popup').close()"); ok(tag + " bubble closes with the popup", g.evaluate(HINT) is None)
    # 3: a bubble in the list, then the popup
    look(g, 3); s = g.evaluate(SPOT, 1) or g.evaluate(SPOT, 0); tap(g, w, s["x"], s["y"]); g.wait_for_timeout(500); t = g.evaluate(HINT); ok(tag + " look 3 bubble in the list", t and not g.evaluate("document.getElementById('popup').open"), t); fits(tag + " look 3", t)
    if pics: pic(g, f"{tag}-5-list-bubble")
    tap(g, w, s["x"], s["y"]); g.wait_for_timeout(500); ok(tag + " look 3 second tap opens the popup", g.evaluate("document.getElementById('popup').open")); g.evaluate("document.getElementById('popup').close()")
    ok(tag + " page isn't wider", g.evaluate("document.documentElement.scrollWidth <= document.documentElement.clientWidth"))
    # every row: the popup's line fits for every day that has two numbers
    x.close()
def tour(b, w, h):
    x, g = visit(b, w, h); g.locator("#skier").click(); g.locator("#skiers .again").click(); g.wait_for_selector("#tour .words h2:not(:empty)")
    for i in range(6): g.wait_for_timeout(1900); ok(f"no tip in the tour, stop {i + 1}", g.evaluate(HINT) is None); g.locator("#tour .next").click()
    g.wait_for_timeout(1000); g.locator("#tour .next").click(); g.wait_for_timeout(2600); ok("no tip right after the tour", g.evaluate(HINT) is None, g.evaluate(HINT)); scroll(g, 40); g.wait_for_timeout(2000); ok("tip once they move on after the tour", g.evaluate(HINT)); x.close()
def cm(b, w, h):
    x, g = visit(b, w, h); g.add_style_tag(content="#mock{display:none!important}"); g.locator("#skier").click(); g.locator("#skiers .gear").click(); g.locator("[data-to=cm]").click(); g.evaluate("document.getElementById('skier').click()"); scroll(g, 30); g.wait_for_timeout(2000); s = g.evaluate(HINT); print("SAY cm tip:", s, flush=True); fits(f"{w} cm", s); pic(g, f"{w}-cm-tip")
    s = g.evaluate(SPOT, 1) or g.evaluate(SPOT, 0); g.evaluate("document.getElementById('hint')?.remove()"); tap(g, w, s["x"], s["y"]); g.wait_for_timeout(900); print("SAY cm line:", g.evaluate(PART), flush=True); ok(f"{w} cm line on one row", g.evaluate("() => { const a = [...document.querySelectorAll('#popup .parts p')]; return a.every(p => p.scrollWidth <= p.clientWidth && p.offsetHeight < 40); }")); pic(g, f"{w}-cm-popup"); x.close()
with sync_playwright() as p:
    b = p.chromium.launch()
    for f, a in [(run, (412, 915, "dark", True)), (run, (1280, 800, "dark", True)), (run, (360, 740, "light", True)), (run, (320, 640)), (tour, (412, 915)), (cm, (412, 915)), (cm, (320, 640))][WHICH:WHICH + 1]:
        try: f(b, *a)
        except Exception: ok(f"{f.__name__} {a[:2]} ran", False, traceback.format_exc()[-700:])
print("DONE", WHICH, n, "checks,", bad, "failed")
