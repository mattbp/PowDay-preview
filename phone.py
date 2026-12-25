"""One PowDay visitor on an emulated phone, on the live preview. python phone.py <visitor>. Sends nothing: only the preview's own host is reached.
Pictures come back in the log as lines that start with PIC. What the page says of itself comes as SAY, layout faults as FIT, a step that failed as MISS."""
import base64, json, sys, time
from playwright.sync_api import sync_playwright
from walks import WALKS
LIVE = "https://mattbp.github.io/PowDay-preview/"
FIT = r"""() => { const W = innerWidth, H = innerHeight, bad = [], pop = document.querySelector('#popup[open], dialog[open]'), root = pop || document.body;
  const vis = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < H && s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > .05; };
  const say = e => (e.id ? '#' + e.id : e.className && typeof e.className === 'string' ? '.' + e.className.split(' ')[0] : e.tagName) + ' "' + (e.getAttribute('aria-label') || e.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 34) + '"';
  const hits = [...root.querySelectorAll('button, a[href], select, input, summary')].filter(vis);
  for (const e of hits) { const r = e.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2;
    if (r.width < 32 || r.height < 32) bad.push(['small target', say(e), Math.round(r.width) + 'x' + Math.round(r.height)]);
    if (x > 0 && x < W && y > 0 && y < H) { const t = document.elementFromPoint(x, y); if (t && t !== e && !e.contains(t) && !t.contains(e)) bad.push(['covered', say(e), 'by ' + say(t)]); } }
  for (const e of root.querySelectorAll('*')) { if (!vis(e)) continue; const own = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()); if (!own) continue; const s = getComputedStyle(e), r = e.getBoundingClientRect();
    if (parseFloat(s.fontSize) < 11 && !e.closest('svg')) bad.push(['small text', say(e), s.fontSize]);
    if (e.scrollWidth > e.clientWidth + 2 && s.overflowX !== 'visible' && e.clientWidth) bad.push(['cut', say(e), e.clientWidth + ' of ' + e.scrollWidth]);
    if (r.right > W + 1 && !e.closest('[style*=overflow], .scr, .wk, .hours, #show, .filters, nav')) bad.push(['past the edge', say(e), Math.round(r.right)]); }
  const seen = {}; const out = []; for (const b of bad) { const k = b[0] + b[1].replace(/".*/, ''); seen[k] = (seen[k] || 0) + 1; if (seen[k] <= 2) out.push(b.join(' ')); }
  return { wide: document.documentElement.scrollWidth - W, y: Math.round(scrollY), more: Object.entries(seen).filter(e => e[1] > 2).map(e => e.join(' x')), out }; }"""

class Phone:
    def __init__(s, pw, name, w):
        s.name, s.n = name, 0; s.webkit = w.get("engine") == "webkit"
        s.b = (pw.webkit if s.webkit else pw.chromium).launch()
        how = dict(viewport={"width": w["size"][0], "height": w["size"][1]}, device_scale_factor=2, is_mobile=not w.get("desktop"), has_touch=not w.get("desktop"), color_scheme=w.get("scheme", "dark"), locale="en-US", timezone_id=w.get("zone", "America/Los_Angeles"))
        if w.get("at"): how.update(geolocation=dict(latitude=w["at"][0], longitude=w["at"][1]), permissions=["geolocation"])
        s.c = s.b.new_context(**how); s.c.set_default_timeout(6000)
        def only(r):
            u = r.request.url
            if u.startswith(("https://mattbp.github.io/", "data:", "blob:")): return r.continue_()
            if "geojs" in u and w.get("near"): return r.fulfill(json={"latitude": str(w["near"][0]), "longitude": str(w["near"][1])}, headers={"access-control-allow-origin": "*"})
            return r.abort()
        s.c.route("**/*", only)
        if not w.get("first"): s.c.add_init_script("try { localStorage.setItem('powday.v1.toured', '1') } catch {}")
        if w.get("denied"): s.c.add_init_script("navigator.geolocation.getCurrentPosition = (y, n) => setTimeout(() => n({ code: 1, message: 'denied' }), 600)")
        s.p = s.c.new_page(); s.err = []; s.p.on("pageerror", lambda e: s.err.append(str(e)[:200]))
        s.cdp = None if s.webkit else s.c.new_cdp_session(s.p)
        if w.get("slow"):
            s.cdp.send("Network.enable"); s.cdp.send("Network.emulateNetworkConditions", dict(offline=False, latency=w["slow"][0], downloadThroughput=w["slow"][1] * 125, uploadThroughput=30000)); s.cdp.send("Emulation.setCPUThrottlingRate", {"rate": 4})
    def go(s, path="", rows=True, wait=700):
        t = time.time(); s.p.goto(LIVE + path, wait_until="commit")
        if rows: s.p.wait_for_function("!document.querySelector('#rows .skeleton') && document.querySelector('#rows .name')", timeout=60000); print("SAY", s.name, "seconds to the first resorts", round(time.time() - t, 1))
        s.wait(wait)
    def wait(s, ms=400): s.p.wait_for_timeout(ms)
    def js(s, code, arg=None): return s.p.evaluate(code, arg)
    def say(s, what, where, limit=600):
        try: print("SAY", s.name, what, "|", " / ".join(" ".join(t.split()) for t in s.p.locator(where).all_inner_texts() if t.strip())[:limit])
        except Exception as e: print("MISS", s.name, what, str(e)[:120])
    def look(s, what, fit=True):
        s.wait(350); s.n += 1
        if fit: print("FIT", s.name, what, json.dumps(s.js(FIT), ensure_ascii=False))
        print("PIC", f"{s.name}-{s.n:02d}-{what}", base64.b64encode(s.p.screenshot(type="jpeg", quality=62)).decode())
    def tap(s, where, still=False, n=0):
        el = s.p.locator(where).nth(n); 
        if not still: el.scroll_into_view_if_needed()
        b = el.bounding_box(); s.p.touchscreen.tap(b["x"] + b["width"] / 2, b["y"] + b["height"] / 2); s.wait(350)
    def touch(s, kind, pts): s.cdp.send("Input.dispatchTouchEvent", {"type": kind, "touchPoints": [{"x": x, "y": y, "id": i} for i, (x, y) in enumerate(pts)]})
    def swipe(s, x0, y0, x1, y1):
        """A finger, in Chromium. WebKit's test build has no swipe, so there the page is scrolled by the same amount."""
        if s.webkit: s.js("([x, y, dx, dy]) => { let e = document.elementFromPoint(x, y); while (e && !((Math.abs(dx) > Math.abs(dy) ? e.scrollWidth > e.clientWidth + 2 : e.scrollHeight > e.clientHeight + 2) && /auto|scroll/.test(getComputedStyle(e)[Math.abs(dx) > Math.abs(dy) ? 'overflowX' : 'overflowY']))) e = e.parentElement; (e || window).scrollBy(dx, dy); }", [x0, y0, x0 - x1, y0 - y1]); return s.wait(300)
        s.touch("touchStart", [(x0, y0)])
        for k in range(1, 11): s.touch("touchMove", [(x0 + (x1 - x0) * k / 10, y0 + (y1 - y0) * k / 10)]); s.p.wait_for_timeout(16)
        s.p.wait_for_timeout(90); s.touch("touchEnd", []); s.wait(400)
    def over(s, where, dx, dy=0):
        b = s.p.locator(where).first.bounding_box(); x, y = b["x"] + b["width"] * (.8 if dx < 0 else .2), b["y"] + b["height"] / 2; s.swipe(x, y, x + dx, y + dy)
    def down(s, times=1):
        v = s.p.viewport_size
        for _ in range(times): s.swipe(v["width"] / 2, v["height"] * .75, v["width"] / 2, v["height"] * .2)
    def hold(s, where, n=0, ms=750):
        el = s.p.locator(where).nth(n); el.scroll_into_view_if_needed(); b = el.bounding_box(); at = (b["x"] + b["width"] / 2, b["y"] + b["height"] / 2)
        s.touch("touchStart", [at]); s.p.wait_for_timeout(ms); s.held = at
    def lift(s): s.touch("touchEnd", []); s.wait(250)
    def pinch(s, where, grow=2.2):
        b = s.p.locator(where).first.bounding_box(); x, y = b["x"] + b["width"] / 2, b["y"] + b["height"] / 2; d = 40
        s.touch("touchStart", [(x - d, y), (x + d, y)])
        for k in range(1, 11): f = 1 + (grow - 1) * k / 10; s.touch("touchMove", [(x - d * f, y), (x + d * f, y)]); s.p.wait_for_timeout(16)
        s.touch("touchEnd", []); s.wait(500)
    def turn(s): v = s.p.viewport_size; s.p.set_viewport_size({"width": v["height"], "height": v["width"]}); s.wait(500)
    def back(s): s.p.go_back(); s.wait(500)
    def persona(s, v): s.tap("#skier"); s.tap(f'#skiers [data-view="{v}"]'); s.wait(400)

with sync_playwright() as pw:
    name = sys.argv[1]; w = WALKS[name]; ph = Phone(pw, name, w)
    print("SAY", name, "browser", ph.b.browser_type.name, ph.b.version, w["size"], w.get("scheme", "dark"))
    for step in w["steps"]:
        try: step(ph)
        except Exception as e:
            print("MISS", name, step.__name__, str(e).split("Call log")[0][:260].replace("\n", " "))
            try: ph.look("after-" + step.__name__, False)
            except Exception: pass
    print("SAY", name, "script errors", ph.err); ph.b.close()
