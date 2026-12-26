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
HINT = """() => { const h = document.getElementById('hint'); if (!h) return null; const b = e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom].map(v => +v.toFixed(1)); }, box = b(h), P = document.getElementById('popup'), hit = s => { const e = P.querySelector(s); if (!e) return 0; const r = b(e), w = Math.min(box[2], r[2]) - Math.max(box[0], r[0]), v = Math.min(box[3], r[3]) - Math.max(box[1], r[1]); return w > 0 && v > 0 ? Math.round(100 * w * v / (r[2] - r[0]) / (r[3] - r[1])) : 0; };
 const tip = box[0] + parseFloat(h.style.getPropertyValue('--tip')), cols = [...P.querySelectorAll('.col')], day = cols.findIndex(c => { const r = c.getBoundingClientRect(); return tip >= r.left && tip < r.right; });
 return { text: h.innerText.replace(/\\s+/g, ' ').trim(), box, popup: b(P), wide: h.scrollWidth <= h.clientWidth, vw: innerWidth, vh: innerHeight, day, amount: cols[day]?.querySelector('.amount').innerText.replace(/\\s/g, ''), left: hit('.arr.l'), right: hit('.arr.r'), roll: hit('.roll'), name: hit('.day1'), own: h.className }; }"""
SAYS = "() => document.getElementById('says').innerText"; OPEN = "() => document.getElementById('popup').open"
def tap(g, w, x, y): (g.touchscreen.tap if w < 700 else g.mouse.click)(x, y)
SPOT = "([name, i]) => { const li = [...document.querySelectorAll('#rows li')].find(l => l.innerText.includes(name)); if (!li) return null; const r = li.querySelectorAll('.spot')[i].getBoundingClientRect(); return [r.left + r.width / 2, r.bottom - 6]; }"
def go(g, w, name, i=2): g.evaluate("n => [...document.querySelectorAll('#rows li')].find(l => l.innerText.includes(n)).scrollIntoView({ block: 'center' })", name); g.wait_for_timeout(120); tap(g, w, *g.evaluate(SPOT, [name, i])); g.wait_for_timeout(1300)
def shut(g): g.locator("#popup .x").click(); g.wait_for_timeout(200)
def good(tag, s, u='"', most=40):
    if not s: return ok(tag + " bubble is there", False)
    ok(tag + " in the popup's sides", s["box"][0] >= s["popup"][0] + 3 and s["box"][2] <= s["popup"][2] - 3 and s["box"][3] < s["vh"] and s["wide"], s); ok(tag + " hour arrows free", s["left"] == 0 and s["right"] == 0, s)
    a, _, p = s["amount"].replace('"', "").partition("+"); un = '"' if u == '"' else " cm"; ok(tag + " points at its day", s["text"].startswith(f"{a}{un}") and f"+ {p}{un} more by 4 PM" in s["text"], s); print("SAY", tag, "|", s["text"], "| day", s["day"], "covers switch", s["roll"], "% day name", s["name"], "%", flush=True)
def run(b, w, h, theme="dark"):
    tag = f"{w}{theme[0]}"; x, g = visit(b, w, h, theme); g.wait_for_timeout(1800); ok(tag + " none in the list", g.evaluate(HINT) is None); g.evaluate("scrollBy(0, 40)"); g.wait_for_timeout(1800); ok(tag + " none after a scroll", g.evaluate(HINT) is None)
    tap(g, w, *g.evaluate(SPOT, ["Crystal Mountain", 2])); g.wait_for_timeout(300); ok(tag + " not at once", g.evaluate(OPEN) and g.evaluate(HINT) is None); g.wait_for_timeout(1000); s = g.evaluate(HINT); good(tag, s); ok(tag + " by itself", s and s["own"] == "first"); pic(g, f"{tag}-first")
    ok(tag + " only one bubble", g.evaluate("document.querySelectorAll('#hint').length") == 1); g.wait_for_timeout(4500); ok(tag + " it stays", g.evaluate(HINT)); shut(g); ok(tag + " gone with the popup, counted once", g.evaluate(HINT) is None and "1 of 5" in g.evaluate(SAYS), g.evaluate(SAYS))
    go(g, w, "Stevens Pass", 1); s = g.evaluate(HINT); good(tag + " second", s); ok(tag + " the pressed day", s and s["day"] == 1, s)
    tap(g, w, (s["box"][0] + s["box"][2]) / 2, (s["box"][1] + s["box"][3]) / 2); g.wait_for_timeout(1500); ok(tag + " a tap on it closes it for this popup", g.evaluate(HINT) is None and g.evaluate(OPEN)); shut(g)
    go(g, w, "Mt. Baker", 2); s = g.evaluate(HINT); good(tag + " third", s); ok(tag + " Baker's pressed Sunday, though Saturday has one too", s and s["day"] == 2, s); shut(g)
    tap(g, w, *g.evaluate(SPOT, ["Crystal Mountain", 1])); g.wait_for_timeout(150); shut(g); g.wait_for_timeout(700); ok(tag + " a popup closed at once doesn't count", "3 of 5" in g.evaluate(SAYS) and g.evaluate(HINT) is None, g.evaluate(SAYS))
    go(g, w, "Stevens Pass", 1); ok(tag + " fourth", g.evaluate(HINT)); r = g.evaluate("() => { const r = document.querySelectorAll('#popup .col')[1].getBoundingClientRect(); return [r.left + r.width / 2, r.top + 14]; }"); tap(g, w, *r); g.wait_for_timeout(200); ok(tag + " a tap on its number puts it away", g.evaluate(HINT) is None); shut(g); g.close()
    x, g = visit(b, w, h, x=x); ok(tag + " the count stays for the next visit", "4 of 5" in g.evaluate(SAYS), g.evaluate(SAYS)); go(g, w, "Crystal Mountain"); good(tag + " fifth", g.evaluate(HINT)); shut(g)
    go(g, w, "Stevens Pass", 1); ok(tag + " none in the sixth", g.evaluate(HINT) is None and "stops" in g.evaluate(SAYS))
    r = g.evaluate("() => { const r = document.querySelectorAll('#popup .col')[1].getBoundingClientRect(); return [r.left + r.width / 2, r.top + 14]; }"); tap(g, w, *r); g.wait_for_timeout(1200); s = g.evaluate(HINT); good(tag + " on a tap", s); ok(tag + " asked for", s and s["own"] == ""); tap(g, w, *r); g.wait_for_timeout(200); ok(tag + " a second tap puts it away", g.evaluate(HINT) is None and g.evaluate(OPEN)); shut(g)
    # the hours move by themselves while it stands: it goes along, or away
    g.evaluate("document.getElementById('again').click()"); go(g, w, "Mt. Baker", 1); d = []
    for k in range(12): g.evaluate("document.querySelector('#popup .scr').scrollLeft += 160"); g.wait_for_timeout(120); s = g.evaluate(HINT); d.append(s and [s["day"], s["amount"]])
    print("SAY", tag, "as the hours move:", d, flush=True); ok(tag + " never at a day with one number", all(q is None or "+" in q[1] for q in d), d); shut(g); x.close()
def other(b, w, h):
    x, g = visit(b, w, h); g.locator("#skier").click(); g.locator("#skiers .again").click(); g.wait_for_selector("#tour .words h2:not(:empty)")
    for i in range(7): g.wait_for_timeout(1500); ok(f"no tip in the tour, stop {i + 1}", g.evaluate(HINT) is None); g.locator("#tour .next").click()
    g.wait_for_timeout(1200); ok("none after the tour", g.evaluate(HINT) is None and "New" in g.evaluate(SAYS), g.evaluate(SAYS)); go(g, w, "Crystal Mountain"); good("first popup after the tour", g.evaluate(HINT)); shut(g)
    g.evaluate("document.getElementById('again').click()"); go(g, w, "Crystal Mountain"); g.locator("#popup .tellus").click(timeout=2000) if g.locator("#popup .tellus").count() else print("SAY no Feedback link in this mock-up", flush=True); g.wait_for_timeout(900); ok("none over Feedback", g.evaluate(HINT) is None or not g.locator("#popup .tellus").count()); x.close()
def cm(b, w, h):
    x, g = visit(b, w, h); g.add_style_tag(content="#mock{opacity:0;pointer-events:none}"); g.locator("#skier").click(); g.locator("#skiers .gear").click(); g.locator("[data-to=cm]").click(); g.evaluate("document.getElementById('skier').click()"); g.wait_for_timeout(300)
    for n, i in (("Crystal Mountain", 1), ("Mt. Baker", 2)): go(g, w, n, i); good(f"{w} cm {n}", g.evaluate(HINT), "cm"); pic(g, f"{w}-cm-{n.split()[0].strip('.').lower()}"); shut(g)
    g.evaluate("document.getElementById('again').click()"); go(g, w, "Crystal Mountain", 1); r = g.evaluate("() => { const h = document.getElementById('hint'); h.querySelectorAll('.part').forEach(p => { p.lastChild.textContent = p.lastChild.textContent.replace(/^\\d+/, '48'); }); return [h.offsetWidth, document.getElementById('popup').offsetWidth]; }"); print("SAY", w, "cm, two digits twice: wide", r, flush=True); ok(f"{w} cm two digits twice fit", r[0] <= r[1] - 8, r); x.close()
with sync_playwright() as p:
    b = p.chromium.launch(); f, a = [(run, (412, 915)), (run, (1280, 800)), (run, (360, 740, "light")), (run, (320, 640)), (other, (412, 915)), (cm, (360, 740)), (cm, (320, 640))][WHICH]
    try: f(b, *a)
    except Exception: ok(f"{f.__name__} {a[:2]} ran", False, traceback.format_exc()[-900:])
print("DONE", WHICH, n, "checks,", bad, "failed")
