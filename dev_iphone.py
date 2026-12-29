"""An iPhone in Apple's simulator, with its own Safari. Taps and swipes are the phone's own, through Appium. The Mac's hosts file points the counter, the Feedback program and the bot check nowhere (round.yml)."""
import json, os, subprocess, time, urllib.request, urllib.error
from visit import Device, LIVE
HUB, UDID = "http://127.0.0.1:4723", os.environ.get("UDID", "")
def http(m, path, body=None, t=600):
    r = urllib.request.Request(HUB + path, method=m, data=None if body is None else json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    try: return json.load(urllib.request.urlopen(r, timeout=t))["value"]
    except urllib.error.HTTPError as e: raise RuntimeError(e.read().decode(errors="replace")[:300])
def sim(*a):
    try: return subprocess.run(["xcrun", "simctl", *a], capture_output=True, text=True, timeout=90)
    except subprocess.TimeoutExpired: print("SAY", "round iphone", "the Mac took over 90 seconds for", a[0], flush=True) # a slow Mac (Dec 26); the next try may still work
class IPhone(Device):
    kind = "iphone"
    def __init__(s):
        caps = {"platformName": "iOS", "browserName": "Safari", "appium:automationName": "XCUITest", "appium:udid": UDID, "appium:noReset": True, "appium:simulatorStartupTimeout": 360000, "appium:newCommandTimeout": 600, "appium:wdaLaunchTimeout": 240000, "appium:wdaConnectionTimeout": 240000, "appium:webviewConnectTimeout": 60000, "appium:webviewConnectRetries": 20, **json.loads(os.environ.get("CAPS") or "{}")}
        for n in range(1, 4): # right after its start the phone is so busy that the helper app sometimes never answers (Dec 25, iOS 27)
            t = time.time()
            try: v = http("POST", "/session", {"capabilities": {"alwaysMatch": caps}}, 460); print("SAY", "round iphone", "try", n, "answered after", round(time.time() - t), "seconds", flush=True); break
            except Exception as e:
                print("SAY", "round iphone", "try", n, "failed after", round(time.time() - t), "seconds:", str(e)[:200], flush=True); sim("terminate", UDID, "com.facebook.WebDriverAgentRunner.xctrunner")
                if n == 3: raise SystemExit("the iPhone's helper app never answered")
        s.S = "/session/" + v["sessionId"]; s.version = v["capabilities"].get("platformVersion")
        s.open(LIVE + "?zip=98103"); s.ready(); s.web = http("GET", s.S + "/context"); s.do("dragFromToWithVelocity", pressDuration=.05, holdDuration=.05, velocity=600, fromX=200, fromY=500, toX=200, toY=470); time.sleep(1.5) # puts away a tip of Safari's own
        s.js("(() => { window.hit = null; for (const k of ['touchstart', 'click', 'pointerdown', 'pointerup']) addEventListener(k, e => { if (k === 'touchstart' && hit === null) window.hit = e.touches[0].clientY; e.stopImmediatePropagation(); e.preventDefault(); }, { capture: true, passive: false }); })()")
        s.do("tap", x=20, y=400); time.sleep(1); hit = s.js("window.hit")
        if hit is None: raise SystemExit("the page got no touch: something covers it")
        s.top = 400 - hit
    def about(s): return f"{os.environ.get('PHONE', 'iPhone')}, Safari of iOS {s.version}, 402 wide"
    def js(s, code): return http("POST", s.S + "/execute/sync", {"script": "return " + code, "args": []})
    def do(s, name, **a): return http("POST", s.S + "/execute/sync", {"script": "mobile: " + name, "args": [a]})
    def open(s, url): http("POST", s.S + "/url", {"url": "about:blank"}); http("POST", s.S + "/url", {"url": url}); time.sleep(1)
    def fresh(s, first): s.open(LIVE + "?zip=98103"); s.js("(localStorage.clear(), sessionStorage.clear())"); None if first else s.js("localStorage.setItem('powday.v1.toured', '1')")
    def dark(s, on): sim("ui", UDID, "appearance", "dark" if on else "light"); time.sleep(1)
    def zone(s, z): s.say("clock", s.js("Intl.DateTimeFormat().resolvedOptions().timeZone")) # the simulator keeps the Mac's zone from its start
    def at(s, x, y):
        if not 0 <= y <= s.js("innerHeight"): raise ValueError(f"{int(x)}, {int(y)} is not on the screen")
        off = s.js("visualViewport.offsetTop") # the keyboard moves what is seen
        return round(x, 1), round(y - off + s.top, 1)
    def press(s, x, y): a = s.at(x, y); s.do("tap", x=a[0], y=a[1])
    def drag(s, x0, y0, x1, y1): a, b = s.at(x0, y0), s.at(x1, y1); s.do("dragFromToWithVelocity", pressDuration=.05, holdDuration=.05, velocity=600, fromX=a[0], fromY=a[1], toX=b[0], toY=b[1])
    def held(s, x, y): a = s.at(x, y); s.do("touchAndHold", x=a[0], y=a[1], duration=1.0)
    def pinch(s, x, y):
        a = s.at(x, y); f = lambda i, d: {"type": "pointer", "id": f"f{i}", "parameters": {"pointerType": "touch"}, "actions": [{"type": "pointerMove", "duration": 0, "x": int(a[0] + d * 30), "y": int(a[1])}, {"type": "pointerDown", "button": 0}, {"type": "pointerMove", "duration": 700, "x": int(a[0] + d * 120), "y": int(a[1])}, {"type": "pointerUp", "button": 0}]}
        s.native(lambda: http("POST", s.S + "/actions", {"actions": [f(1, -1), f(2, 1)]})); time.sleep(1)
    def native(s, f):
        http("POST", s.S + "/context", {"name": "NATIVE_APP"})
        try: return f()
        finally: http("POST", s.S + "/context", {"name": s.web})
    def turn(s, on): http("POST", s.S + "/orientation", {"orientation": "LANDSCAPE" if on else "PORTRAIT"}); time.sleep(2)
    def back(s): s.tap("#popup .x") # an iPhone has no Back button
    def keys(s, t):
        """Taps the phone's own keys where it can. The other way types as from a keyboard with a wire: the phone's own keyboard goes away and comes back at each letter, and Safari then moves the page. That made a fault that no visitor has (#311, Dec 26)"""
        for _ in range(8): # a slow Mac brings its keyboard late (Dec 27)
            if s.js("visualViewport.height < 460"): break
            time.sleep(.7)
        if t.replace(" ", "").isalpha() and t.isascii() and s.js("visualViewport.height < 460 && screen.height > innerWidth + 200"): return s.fingers(t.lower())
        s.say("typed as from a wired keyboard, so a page that moves here is no finding"); s.do("keys", keys=list(t)); time.sleep(1)
    def fingers(s, t): # taps the phone's own keys, as a visitor does. Places read from pictures of an iPhone 17 upright
        low = 7 if str(s.version).startswith("27") else 0
        for c in t:
            r, i = next(((r, row.index(c)) for r, row in enumerate(("qwertyuiop", "asdfghjkl", "zxcvbnm")) if c in row), (3, 0))
            s.do("tap", x=[23.5, 42.3, 82, 201][r] + 39.5 * i, y=[612, 665, 718.5, 772][r] + low); time.sleep(.25)
        time.sleep(1)
    def leave(s, seconds): s.do("backgroundApp", seconds=seconds); time.sleep(2)
    def ask(s, what):
        for n in range(3): # the phone asks for Safari, and then again for the page
            try: b = s.do("alert", action="getButtons")
            except Exception: break
            no = next((x for x in b if x.lower().startswith("don") or "deny" in x.lower()), None); s.say("the phone asked:", b, "answered:", no or "dismissed"); s.do("alert", action="dismiss", **({"buttonLabel": no} if no else {})); time.sleep(2.5); s.look("after-question-" + str(n + 1), False)
        else: return
        if not n: s.say("no question about the location")
    def shot(s):
        r = sim("io", UDID, "screenshot", "/tmp/shot.png")
        if not r or r.returncode: raise RuntimeError(r.stderr[:200] if r else "no picture in 90 seconds")
        return open("/tmp/shot.png", "rb").read()
    def end(s): http("DELETE", s.S)
make = IPhone
