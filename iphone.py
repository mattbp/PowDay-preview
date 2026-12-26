"""An iPhone in Apple's simulator, with Safari, opens the live preview. Taps and swipes are the phone's own, through Appium.
Sends nothing: the machine's hosts file points the counter, the Feedback program and the bot check nowhere (iphone.yml)."""
import base64, io, json, os, subprocess, time, urllib.request, urllib.error
from PIL import Image
LIVE, T0, HUB = "https://mattbp.github.io/PowDay-preview/", time.time(), "http://127.0.0.1:4723"
WHO, UDID = os.environ.get("WHO", "iphone"), os.environ["UDID"]
say = lambda *a: print("SAY", WHO, *a, flush=True)
def http(m, path, body=None, t=600):
    r = urllib.request.Request(HUB + path, method=m, data=None if body is None else json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    try: return json.load(urllib.request.urlopen(r, timeout=t))["value"]
    except urllib.error.HTTPError as e: raise RuntimeError(e.read().decode(errors="replace")[:400])
sim = lambda *a: subprocess.run(["xcrun", "simctl", *a], capture_output=True, text=True, timeout=90)
n = 0
def look(what):
    global n; time.sleep(1); n += 1; f = "/tmp/shot.png"; r = sim("io", UDID, "screenshot", f)
    if r.returncode: say("MISS picture", what, r.stderr[:200]); return
    im = Image.open(f).convert("RGB"); w = 480 if im.height > im.width else 960; im = im.resize((w, im.height * w // im.width)); b = io.BytesIO(); im.save(b, "JPEG", quality=72); print("PIC", f"{WHO}-{n:02d}-{what}", base64.b64encode(b.getvalue()).decode(), flush=True)
s = http("POST", "/session", {"capabilities": {"alwaysMatch": {"platformName": "iOS", "browserName": "Safari", "appium:automationName": "XCUITest", "appium:udid": UDID, "appium:noReset": True, "appium:newCommandTimeout": 600, "appium:wdaLaunchTimeout": 420000, "appium:wdaConnectionTimeout": 420000, "appium:webviewConnectTimeout": 60000, "appium:webviewConnectRetries": 20, "appium:initialSafariUrl": LIVE + "?zip=98103#powday", **json.loads(os.environ.get("CAPS") or "{}")}}})
S = "/session/" + s["sessionId"]; c = s["capabilities"]; say("seconds to a session", round(time.time() - T0), {k: c.get(k) for k in ("platformVersion", "deviceName", "browserName", "appium:platformVersion", "appium:deviceName") if c.get(k)}); T1 = time.time()
def js(code): return http("POST", S + "/execute/sync", {"script": "return " + code, "args": []})
def do(name, **a): return http("POST", S + "/execute/sync", {"script": "mobile: " + name, "args": [a]})
def wait_rows():
    for _ in range(30):
        if js("document.querySelectorAll('#rows .name').length > 5"): break
        time.sleep(1)
    time.sleep(1)
def go(path): http("POST", S + "/url", {"url": LIVE + path}); time.sleep(1); wait_rows()
def fresh(): js("void location.reload()"); time.sleep(2); wait_rows()
W = H = TOP = 0
def at(x, y):
    if not 0 <= y <= js("innerHeight"): raise ValueError(f"{int(x)}, {int(y)} is not on the screen")
    return round(x, 1), round(y + TOP, 1)
def tap(sel, nth=0):
    b = js(f"(() => {{ const e = document.querySelectorAll({json.dumps(sel)})[{nth}]; if (!e) return null; const v = e.getBoundingClientRect(); if (getComputedStyle(e).position !== 'fixed' && !e.closest('dialog, #tell') && (v.top < 60 || v.bottom > innerHeight - 60)) e.scrollIntoView({{ block: 'center' }}); const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }})()")
    if not b: say("MISS", sel); return False
    x, y = at(*b); do("tap", x=x, y=y); time.sleep(1.2); return True
def swipe(x0, y0, x1, y1, d=.05): a, b = at(x0, y0), at(x1, y1); do("dragFromToWithVelocity", pressDuration=d, holdDuration=.05, velocity=600, fromX=a[0], fromY=a[1], toX=b[0], toY=b[1]); time.sleep(1.2)
mid = lambda sel, part=.5: js(f"(() => {{ const r = document.querySelector({json.dumps(sel)}).getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height * {part}]; }})()")
def step(f):
    try:
        if f not in (hours, behind, edge): js("(scrollTo(0, 0), document.querySelectorAll('dialog[open]').forEach(d => d.close()))"); time.sleep(.6)
        f()
    except Exception as e: say("MISS", f.__name__, str(e)[:260]); look("after-" + f.__name__)

go("?zip=98103#powday"); say("at", js("location.href")); js("localStorage.setItem('powday.v1.toured', '1')"); fresh(); look("opened")
say("agent", js("navigator.userAgent"))
say("rows", js("document.querySelectorAll('#rows .name').length"), "view", js("[innerWidth, innerHeight, devicePixelRatio, matchMedia('(prefers-color-scheme:dark)').matches, matchMedia('(hover:none)').matches]"), "ms to load", js("Math.round(performance.getEntriesByType('navigation')[0].loadEventEnd)"))
r = http("GET", S + "/window/rect"); W, H = r["width"], r["height"]
js("(() => { window.hit = null; for (const k of ['touchstart', 'click', 'pointerdown', 'pointerup']) addEventListener(k, e => { if (k === 'touchstart' && window.hit === null) window.hit = e.touches[0].clientY; if (!window.free) { e.stopImmediatePropagation(); e.preventDefault(); } }, { capture: true, passive: false }); })()")
do("tap", x=20, y=H // 2); time.sleep(1); hit = js("window.hit"); js("window.free = true")
if hit is None: look("no-touch"); raise SystemExit("the page got no touch: something covers it")
TOP = H // 2 - hit; say("touch", hit, "page starts at", TOP, "of", [W, H])
def the_list(): look("list"); swipe(W / 2, 560, W / 2, 160); look("list-swiped")
def filters(): y = mid("#all")[1]; swipe(W * .8, y, W * .15, y); look("filters-swiped")
def popup(): tap('li[data-id="crystal-mountain-wa"] .snow'); look("popup")
def hours(): y = mid("#popup .scr", .8)[1]; swipe(W * .85, y, W * .2, y); look("hours-swiped")
def behind(): y = js("scrollY"); r = js("(() => { const r = document.querySelector('#popup').getBoundingClientRect(); return [r.top, r.bottom]; })()"); swipe(W * .3, r[1] - 40, W * .3, r[0] + 60); say("list behind the popup moved from", y, "to", js("scrollY"))
def edge(): swipe(2, 300, W * .8, 300); time.sleep(1); say("after a swipe from the left edge with a popup open: popup open", js("!!document.querySelector('#popup[open]')"), "| at", js("location.href")); look("after-edge-swipe")
def hold(): x, y = at(*js("(() => { const r = document.querySelectorAll('#rows .snow')[1].getBoundingClientRect(); return [r.left + r.width * .3, r.top + r.height / 2]; })()")); do("touchAndHold", x=x, y=y, duration=1.0); look("held-a-day")
def the_map():
    tap("#ways [data-to=map]"); time.sleep(1.5); look("map"); a = at(*mid(".board"))
    f = lambda i, d: {"type": "pointer", "id": f"f{i}", "parameters": {"pointerType": "touch"}, "actions": [{"type": "pointerMove", "duration": 0, "x": int(a[0] + d * 30), "y": int(a[1])}, {"type": "pointerDown", "button": 0}, {"type": "pointerMove", "duration": 700, "x": int(a[0] + d * 120), "y": int(a[1])}, {"type": "pointerUp", "button": 0}]}
    http("POST", S + "/context", {"name": "NATIVE_APP"}); 
    try: http("POST", S + "/actions", {"actions": [f(1, -1), f(2, 1)]})
    finally: http("POST", S + "/context", {"name": WEB})
    time.sleep(1); look("map-pinched"); say("page zoom after the pinch", js("visualViewport.scale")); m = mid(".board"); swipe(m[0], m[1], m[0] - 90, m[1] + 60); look("map-dragged")
def picker(): tap("#ways [data-to=list]"); tap("#skier"); look("picker"); js("[...document.querySelectorAll('#skiers button')].forEach(b => { if (b.textContent.includes('GreatDay')) b.id = 'pickGreat'; })"); tap("#pickGreat"); time.sleep(1); look("greatday")
def feedback():
    js("scrollTo(0, 600)"); time.sleep(.7); js("scrollTo(0, 300)"); time.sleep(1); tap("#feedback"); time.sleep(2); look("feedback"); say("Feedback opened, list from 300 to", js("Math.round(scrollY)"), "seen", js("[innerHeight, Math.round(visualViewport.height), Math.round(visualViewport.offsetTop)]"))
    tap("#tellText"); time.sleep(1.5); look("feedback-keyboard"); say("keyboard: list at", js("Math.round(scrollY)"), "seen", js("[innerHeight, Math.round(visualViewport.height), Math.round(visualViewport.offsetTop)]"), "sheet", js("(() => { const r = document.querySelector('#tell').getBoundingClientRect(); return [Math.round(r.top), Math.round(r.bottom)]; })()"))
    tap("#tell .x"); time.sleep(1); say("Feedback closed, list at", js("Math.round(scrollY)")); look("feedback-closed")
def big_text(): sim("ui", UDID, "content_size", "extra-extra-extra-large"); time.sleep(1); js("location.hash = '#powday'"); fresh(); look("large-text"); say("name height with large text", js("document.querySelector('#rows .name').getBoundingClientRect().height"), js("getComputedStyle(document.querySelector('#rows .name')).fontSize")); sim("ui", UDID, "content_size", "large")
def turned(): http("POST", S + "/orientation", {"orientation": "LANDSCAPE"}); time.sleep(2); look("turned"); say("turned", js("[innerWidth, innerHeight]"), "sideways scroll", js("document.documentElement.scrollWidth - innerWidth")); http("POST", S + "/orientation", {"orientation": "PORTRAIT"})
def feedback_why():
    log = "(() => { window.L = []; const n = performance.now(), w = k => L.length < 30 && L.push(k + ' ' + Math.round(performance.now() - n) + 'ms y' + Math.round(scrollY) + ' seen ' + Math.round(visualViewport.height) + '+' + Math.round(visualViewport.offsetTop)); addEventListener('scroll', () => w('scroll')); visualViewport.addEventListener('resize', () => w('keyboard')); visualViewport.addEventListener('scroll', () => w('vv')); addEventListener('focusin', () => w('focus')); })()"
    fixed = "(() => { const b = document.body.style; b.position = 'fixed'; b.top = -scrollY + 'px'; b.left = b.right = '0'; })()"
    for name, before, undo in (("as it is", "1", "1"), ("body fixed", fixed, "(() => { const b = document.body.style, y = -parseFloat(b.top); b.position = b.top = b.left = b.right = ''; scrollTo(0, y); })()"), ("put back on close", "window.was = scrollY", "scrollTo(0, was)")):
        js("location.hash = '#powday'"); fresh(); js("scrollTo(0, 600)"); time.sleep(.7); js("scrollTo(0, 300)"); time.sleep(1); js(log); tap("#feedback"); time.sleep(1); js(before); tap("#tellText"); time.sleep(2); l = js("L.join(' | ')"); r = js("(() => { const r = document.querySelector('#tell').getBoundingClientRect(); return [Math.round(r.top), Math.round(r.bottom), Math.round(visualViewport.height), Math.round(visualViewport.offsetTop)]; })()"); look("why-" + name.replace(" ", "-")); tap("#tell .x"); time.sleep(1); js(undo); time.sleep(.6); say("Feedback,", name + ": from 300 to", js("Math.round(scrollY)"), "sheet and seen", r, "::", l[:900])
WEB = http("GET", S + "/context"); do("dragFromToWithVelocity", pressDuration=.05, holdDuration=.05, velocity=600, fromX=200, fromY=500, toX=200, toY=470); time.sleep(1)
for f in ([feedback_why] if os.path.exists('why.txt') else [the_list, filters, popup, hours, behind, edge, hold, the_map, picker, feedback, big_text, turned]): step(f)
say("minutes in Safari", round((time.time() - T1) / 60, 1))
