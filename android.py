"""A real Android in an emulator, with its own Chrome, opens the live preview. Taps and swipes go through adb, as a finger's would.
Sends nothing: the counter, the Feedback program and the bot check are sent nowhere. If Chrome shows its first-run terms, it stops there."""
import base64, io, json, os, re, subprocess, sys, time, urllib.request
import websocket
from PIL import Image
LIVE, T0 = "https://mattbp.github.io/PowDay-preview/", time.time()
def adb(*a, raw=False, t=60):
    r = subprocess.run(["adb", *a], capture_output=True, timeout=t); return r.stdout if raw else r.stdout.decode(errors="replace").strip() + r.stderr.decode(errors="replace").strip()
sh = lambda c, **k: adb("shell", c, **k)
WHO = os.environ.get("WHO", "android")
say = lambda *a: print("SAY", WHO, *a, flush=True)
n = 0
def look(what):
    global n; time.sleep(1); n += 1; raw = adb("exec-out", "screencap", "-p", raw=True); p = raw.find(b"\x89PNG")
    if p < 0: say("MISS picture", what, raw[:200]); return
    im = Image.open(io.BytesIO(raw[p:])).convert("RGB"); im = im.resize((im.width // 2, im.height // 2)); b = io.BytesIO(); im.save(b, "JPEG", quality=70); print("PIC", f"{WHO}-{n:02d}-{what}", base64.b64encode(b.getvalue()).decode(), flush=True)
class Tab:
    def __init__(s):
        for _ in range(40):
            try:
                adb("forward", "tcp:9222", "localabstract:chrome_devtools_remote"); all = [p for p in json.load(urllib.request.urlopen("http://127.0.0.1:9222/json", timeout=5)) if p["type"] == "page" and "PowDay" in p["url"]]
                if all: s.w = websocket.create_connection(all[0]["webSocketDebuggerUrl"], suppress_origin=True, timeout=20); s.i = 0; return
            except Exception as e: s.e = e
            time.sleep(1.5)
        raise SystemExit(f"no PowDay page in Chrome: {getattr(s, 'e', '')}")
    def send(s, m, **p):
        try: return s.ask(m, **p)
        except (websocket.WebSocketException, OSError): time.sleep(3); s.__init__(); return s.ask(m, **p) # Chrome starts its window again after a change of text size
    def ask(s, m, **p):
        s.i += 1; s.w.send(json.dumps({"id": s.i, "method": m, "params": p}))
        while True:
            r = json.loads(s.w.recv())
            if r.get("id") == s.i: return r.get("result", r)
    def js(s, code): r = s.send("Runtime.evaluate", expression=code, returnByValue=True, awaitPromise=True); return r.get("result", {}).get("value", r.get("exceptionDetails", {}).get("text"))
def fresh():
    tab.send("Page.reload"); time.sleep(2)
    for _ in range(20):
        if tab.js("document.querySelectorAll('#rows .name').length > 5"): break
        time.sleep(1)
    time.sleep(1)
def open_(path):
    sh(f"am start -a android.intent.action.VIEW -d '{LIVE}{path}' com.android.chrome"); time.sleep(3)
def tap(sel, nth=0):
    b = tab.js(f"(() => {{ const e = document.querySelectorAll({json.dumps(sel)})[{nth}]; if (!e) return null; const v = e.getBoundingClientRect(); if (getComputedStyle(e).position !== 'fixed' && !e.closest('dialog, #tell') && (v.top < 60 || v.bottom > innerHeight - 60)) e.scrollIntoView({{ block: 'center' }}); const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }})()")
    if not b: say("MISS", sel); return False
    x, y = at(*b); sh(f"input tap {x} {y}"); time.sleep(1.2); return True
def at(x, y):
    d = tab.js("[devicePixelRatio, innerHeight]"); a = int(x * d[0]), int(BOTTOM - (d[1] - y) * d[0])
    if not BOTTOM - d[1] * d[0] <= a[1] <= BOTTOM: raise ValueError(f"{int(x)}, {int(y)} is not on the screen")
    return a
def swipe(x0, y0, x1, y1, ms=350): a, b = at(x0, y0), at(x1, y1); sh(f"input swipe {a[0]} {a[1]} {b[0]} {b[1]} {ms}"); time.sleep(1)
def step(f):
    try:
        if f not in (hours, behind, back_closes): sh("cmd statusbar collapse"); tab.js("scrollTo(0, 0); for (const d of document.querySelectorAll('dialog[open]')) d.close()"); time.sleep(.6)
        f()
    except Exception as e: say("MISS", f.__name__, str(e)[:200]); look("after-" + f.__name__)

say(sh("getprop ro.build.version.release"), sh("getprop ro.product.model"), sh("wm size"), sh("wm density"))
say("chrome", [l.strip() for l in sh("dumpsys package com.android.chrome").splitlines() if "versionName" in l][:1])
adb("root"); time.sleep(3); adb("wait-for-device"); sh("cmd uimode night yes"); sh("svc power stayon true")
flags = 'chrome --disable-fre --no-first-run --no-default-browser-check --host-resolver-rules="MAP www.googletagmanager.com 127.0.0.1,MAP challenges.cloudflare.com 127.0.0.1,MAP powday-feedback.powday.workers.dev 127.0.0.1"'
open("/tmp/flags", "w").write(flags); adb("push", "/tmp/flags", "/data/local/tmp/chrome-command-line"); sh("chmod 644 /data/local/tmp/chrome-command-line"); sh("am set-debug-app --persistent com.android.chrome"); sh("am force-stop com.android.chrome")
t = time.time(); open_("?zip=98103#powday"); look("opened"); tab = Tab(); say("seconds from start to a PowDay tab", round(time.time() - t, 1), tab.js("navigator.userAgent"))
tab.js("localStorage.setItem('powday.v1.toured', '1')"); fresh()
say("rows", tab.js("document.querySelectorAll('#rows .name').length"), "view", tab.js("[innerWidth, innerHeight, devicePixelRatio, matchMedia('(prefers-color-scheme:dark)').matches, matchMedia('(hover:none)').matches]"), "ms to load", tab.js("Math.round(performance.getEntriesByType('navigation')[0].loadEventEnd)"))
def chromes_own():
    for _ in range(4):
        x = sh("uiautomator dump /sdcard/ui.xml > /dev/null; cat /sdcard/ui.xml"); m = re.search(r'text="No thanks"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', x)
        if m: a = [int(v) for v in m.groups()]; say("Chrome asked about notifications: No thanks"); sh(f"input tap {(a[0] + a[2]) // 2} {(a[1] + a[3]) // 2}"); time.sleep(1.5); return
        time.sleep(2)
chromes_own()
# where the page is on the screen: one touch, kept from the page
H = int(sh("wm size").split("x")[-1]); tab.js("window.hit = null; for (const k of ['touchstart', 'click', 'pointerdown', 'pointerup']) addEventListener(k, e => { if (k === 'touchstart' && !window.hit) window.hit = e.touches[0].clientY; if (!window.free) { e.stopImmediatePropagation(); e.preventDefault(); } }, { capture: true, passive: false })")
sh(f"input tap 20 {H // 2}"); time.sleep(1); hit = tab.js("window.hit"); d = tab.js("[devicePixelRatio, innerHeight]"); tab.js("window.free = true")
if not hit: look("no-touch"); raise SystemExit("the page got no touch: something covers it")
BOTTOM = H // 2 + (d[1] - (hit or 0)) * d[0]; say("touch", hit, "bottom of the page at", BOTTOM, "of", H)
W = tab.js("innerWidth")
def the_list(): look("list"); swipe(W / 2, 600, W / 2, 150); look("list-swiped"); tab.js("scrollTo(0, 0)"); time.sleep(.5)
def filters(): b = tab.js("(() => { const r = document.querySelector('#all').getBoundingClientRect(); return r.top + r.height / 2; })()"); swipe(W * .8, b, W * .15, b); look("filters-swiped"); swipe(W * .15, b, W * .9, b)
def popup(): tap('li[data-id="crystal-mountain-wa"] .snow'); look("popup")
def hours(): b = tab.js("(() => { const r = document.querySelector('#popup .scr').getBoundingClientRect(); return r.top + r.height * .8; })()"); swipe(W * .85, b, W * .15, b, 250); look("hours-swiped")
def behind(): y = tab.js("scrollY"); r = tab.js("(() => { const r = document.querySelector('#popup').getBoundingClientRect(); return [r.top, r.bottom]; })()"); swipe(W * .3, r[1] - 40, W * .3, r[0] + 60, 300); say("list behind the popup moved from", y, "to", tab.js("scrollY")); look("popup-swiped-up")
def back_closes():
    sh("input keyevent 4"); time.sleep(1.5); at0 = tab.js("scrollY"); say("after Back with a popup open: front", sh("dumpsys activity activities | grep -m1 topResumedActivity")[:140], "| popup open", tab.js("!!document.querySelector('#popup[open]')"), "| at", tab.js("location.href")); look("after-back")
def hold(): x, y = at(*tab.js("(() => { const r = document.querySelectorAll('#rows .snow')[1].getBoundingClientRect(); return [r.left + r.width * .3, r.top + r.height / 2]; })()")); sh(f"input swipe {x} {y} {x} {y} 900"); look("held-a-day"); tab.js("window.free = true")
def the_map():
    tap("#ways [data-to=map]"); time.sleep(1); look("map"); r = tab.js("(() => { const r = document.querySelector('.board').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; })()"); tab.send("Input.synthesizePinchGesture", x=r[0], y=r[1], scaleFactor=2.2, gestureSourceType="touch"); time.sleep(1); look("map-pinched"); swipe(r[0], r[1], r[0] - 90, r[1] + 60); look("map-dragged"); say("page zoom after the pinch", tab.js("visualViewport.scale"))
def picker(): tap("#ways [data-to=list]"); tap("#skier"); look("picker"); tab.js("[...document.querySelectorAll('#skiers button')].forEach(b => { if (b.textContent.includes('GreatDay')) b.id = 'pickGreat'; })"); tap("#pickGreat"); time.sleep(1); look("greatday")
def feedback(): tap("#feedback"); time.sleep(1.5); look("feedback"); say("list moved by Feedback to", tab.js("scrollY")); say("tell", tab.js("[...document.querySelectorAll('dialog[open], #tell')].map(e => e.id + ' ' + e.innerText.slice(0, 300)).join(' | ')")); tap("#tellText"); time.sleep(2); look("feedback-keyboard"); say("page height with the keyboard", tab.js("[innerHeight, visualViewport.height]")); sh("input keyevent 4"); time.sleep(1); tap("#tell .x"); look("feedback-closed")
def feedback_why():
    log = """(() => { window.L = []; const n = performance.now(), w = k => L.push(k + ' ' + Math.round(performance.now() - n) + 'ms y' + Math.round(scrollY) + ' seen ' + Math.round(visualViewport.height)); addEventListener('scroll', () => w('scroll')); visualViewport.addEventListener('resize', () => w('keyboard')); visualViewport.addEventListener('scroll', () => w('vv')); addEventListener('focusin', () => w('focus')); addEventListener('click', () => w('tap')); })()"""
    for name, set_, undo in (("as it is", "1", "1"), ("list held still", "document.documentElement.style.overflow = 'hidden'", "document.documentElement.style.overflow = ''"), ("page shrinks with the keyboard", "document.querySelector('meta[name=viewport]').content += ',interactive-widget=resizes-content'", "1")):
        tab.js("location.hash = '#powday'"); fresh(); tab.js("scrollTo(0, 600)"); time.sleep(.6); tab.js("scrollTo(0, 300)"); time.sleep(1); tab.js(log); tab.js(set_); tap("#feedback"); time.sleep(2); l = tab.js("L.join(' | ')"); look("why-" + name.split()[0]); sh("input keyevent 4"); time.sleep(1); tap("#tell .x"); tab.js(undo); say("Feedback,", name + ": from 300 to", tab.js("Math.round(scrollY)"), "::", l[:900])
def big_text():
    global tab; sh("settings put system font_scale 1.3"); time.sleep(3); tab = Tab(); tab.js("location.hash = '#powday'"); fresh(); look("large-text"); say("larger text, if the page let Chrome size it", tab.js("(() => { const h = () => document.querySelector('#rows .name').getBoundingClientRect().height, a = h(); document.documentElement.style.webkitTextSizeAdjust = 'auto'; const b = h(); document.documentElement.style.webkitTextSizeAdjust = ''; return [a, b]; })()")); say("text", tab.js("[getComputedStyle(document.documentElement).webkitTextSizeAdjust, getComputedStyle(document.querySelector('#rows .name')).fontSize, document.querySelector('#rows .name').getBoundingClientRect().height, innerWidth, devicePixelRatio]")); tap('li[data-id="crystal-mountain-wa"] .snow'); look("large-text-popup"); sh("input keyevent 4")
def turned():
    global tab; sh("settings put system font_scale 1.0"); time.sleep(3); tab = Tab(); sh("settings put system accelerometer_rotation 0"); sh("settings put system user_rotation 1"); time.sleep(3); look("turned"); say("turned", tab.js("[innerWidth, innerHeight]")); sh("settings put system user_rotation 0"); time.sleep(2)
for f in ([feedback_why] if os.path.exists('why.txt') else [the_list, filters, popup, hours, behind, back_closes, hold, the_map, picker, feedback, big_text, turned]): step(f)
say("minutes in Chrome", round((time.time() - T0) / 60, 1))
