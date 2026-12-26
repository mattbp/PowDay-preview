"""The desktop visitor: Chromium at 1440 by 900 with a mouse. Only the preview's own host is reached."""
import time
from playwright.sync_api import sync_playwright
from visit import Device
class Desktop(Device):
    kind, touch, how, place = "desktop", False, dict(viewport={"width": 1440, "height": 900}), None
    def __init__(s): s.pw = sync_playwright().start(); s.b = s.pw.chromium.launch(args=["--font-render-hinting=none"]); s.scheme, s.tz = "dark", "America/Los_Angeles"; s.c = None
    def about(s): return "Chromium " + s.b.version + ", 1440 by 900"
    def dark(s, on): s.scheme = "dark" if on else "light"
    def zone(s, z): s.tz = z
    def fresh(s, first):
        if s.c: s.c.close()
        s.c = s.b.new_context(**s.how, color_scheme=s.scheme, timezone_id=s.tz, locale="en-US"); s.c.set_default_timeout(8000)
        s.c.route("**/*", lambda r: r.continue_() if r.request.url.startswith(("https://mattbp.github.io/", "data:", "blob:")) else r.abort())
        if not first: s.c.add_init_script("try { localStorage.setItem('powday.v1.toured', '1') } catch {}")
        s.p = s.c.new_page(); s.p.on("pageerror", lambda e: s.miss("page error", str(e)[:200]))
    def seat(s, lat, lon, country, first): # this browser is asked for the place and tells it
        s.c.grant_permissions(["geolocation"], origin="https://mattbp.github.io"); s.c.set_geolocation({"latitude": lat, "longitude": lon})
        if country == "CA": s.c.add_init_script("try { localStorage.getItem('powday.v1') ?? localStorage.setItem('powday.v1', JSON.stringify({ place: { square: null, country: 'CA' } })) } catch {}")
        if first: s.c.add_init_script("try { localStorage.getItem('powday.v1.toured') ?? localStorage.setItem('powday.v1.toured', 'owed') } catch {}")
    def leave(s, seconds): q = s.c.new_page(); q.bring_to_front(); time.sleep(seconds); q.close(); s.p.bring_to_front() # another tab
    def slow(s, on): s.cdp = s.c.new_cdp_session(s.p); s.cdp.send("Network.enable"); s.cdp.send("Network.emulateNetworkConditions", {"offline": False, "latency": 400 if on else 0, "downloadThroughput": 90000 if on else -1, "uploadThroughput": 40000 if on else -1}); s.say("connection:", "slow, 0.7 megabits" if on else "normal")
    def open(s, url): s.p.goto("about:blank"); s.p.goto(url, wait_until="commit"); time.sleep(1)
    def js(s, code): return s.p.evaluate(code)
    def press(s, x, y): s.p.mouse.click(x, y)
    def drag(s, x0, y0, x1, y1):
        s.p.mouse.move(x0, y0)
        if s.js(f"!!document.elementFromPoint({x0}, {y0})?.closest('.board')"): s.p.mouse.down(); s.p.mouse.move(x1, y1, steps=8); s.p.mouse.up()
        else: s.p.mouse.wheel(x0 - x1, y0 - y1)
    def held(s, x, y): s.p.mouse.move(x - 8, y - 3); s.p.mouse.move(x, y, steps=4); time.sleep(1.8)
    def pinch(s, x, y): s.p.mouse.move(x, y); [(s.p.mouse.wheel(0, -200), time.sleep(.15)) for _ in range(4)]
    def turn(s, on): s.p.set_viewport_size({"width": 1024, "height": 768} if on else {"width": 1440, "height": 900}); time.sleep(.6) # a smaller window
    def back(s): s.p.keyboard.press("Escape"); time.sleep(.6)
    def keys(s, t): s.p.keyboard.type(t, delay=40)
    def ask(s, what): pass # the test browser refuses the location by itself
    def shot(s): return s.p.screenshot(type="png")
    def end(s): s.b.close(); s.pw.stop()
make = Desktop
