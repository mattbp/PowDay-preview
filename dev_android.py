"""A real Android in an emulator, with its own Chrome. Taps and swipes go through adb, as a finger's would.
Chrome is told to find no counter, no Feedback program and no bot check, so nothing is sent. Its own first-run screens are skipped, and its notice about notifications gets a No thanks."""
import json, os, re, subprocess, time, urllib.request
import websocket
from visit import Device, LIVE
def adb(*a, raw=False, t=60):
    r = subprocess.run(["adb", *a], capture_output=True, timeout=t); return r.stdout if raw else (r.stdout.decode(errors="replace") + r.stderr.decode(errors="replace")).strip()
sh = lambda c, **k: adb("shell", c, **k)
class Android(Device):
    kind = "android"
    def __init__(s):
        s.version = sh("getprop ro.build.version.release"); s.chrome = re.search(r"versionName=(\S+)", sh("dumpsys package com.android.chrome")).group(1)
        adb("root"); time.sleep(3); adb("wait-for-device"); sh("svc power stayon true"); sh("cmd uimode night yes")
        flags = 'chrome ' + os.environ.get('CHROME', '') + ' --disable-fre --no-first-run --no-default-browser-check --host-resolver-rules="MAP www.googletagmanager.com 127.0.0.1,MAP challenges.cloudflare.com 127.0.0.1,MAP powday-feedback.powday.workers.dev 127.0.0.1"'
        open("/tmp/flags", "w").write(flags); adb("push", "/tmp/flags", "/data/local/tmp/chrome-command-line"); sh("chmod 644 /data/local/tmp/chrome-command-line"); sh("am set-debug-app --persistent com.android.chrome"); sh("am force-stop com.android.chrome")
        sh(f"am start -a android.intent.action.VIEW -d '{LIVE}?zip=98103' com.android.chrome"); time.sleep(3); s.join(); s.ready(); time.sleep(3)
        s.press_words("No thanks", tries=3)
        s.h = int(sh("wm size").split("x")[-1]); s.js("(() => { window.hit = null; for (const k of ['touchstart', 'click', 'pointerdown', 'pointerup']) addEventListener(k, e => { if (k === 'touchstart' && hit === null) window.hit = e.touches[0].clientY; e.stopImmediatePropagation(); e.preventDefault(); }, { capture: true, passive: false }); })()")
        sh(f"input tap 20 {s.h // 2}"); time.sleep(1); hit = s.js("window.hit"); d = s.js("[devicePixelRatio, innerHeight]")
        if hit is None: raise SystemExit("the page got no touch: something covers it. " + " / ".join(re.findall(r'text="([^"]+)"', s.screen_words()))[:300])
        s.bottom = s.h // 2 + (d[1] - hit) * d[0]
    def about(s): return f"Android {s.version}, Chrome {s.chrome}, 412 wide"
    def join(s):
        for _ in range(40):
            try:
                adb("forward", "tcp:9222", "localabstract:chrome_devtools_remote"); a = [p for p in json.load(urllib.request.urlopen("http://127.0.0.1:9222/json", timeout=5)) if p["type"] == "page"]
                if a: s.w = websocket.create_connection(a[0]["webSocketDebuggerUrl"], suppress_origin=True, timeout=30); s.i = 0; return
            except Exception as e: s.e = e
            time.sleep(1.5)
        raise SystemExit(f"no page in Chrome: {getattr(s, 'e', '')}")
    def once(s, m, **p):
        s.i += 1; s.w.send(json.dumps({"id": s.i, "method": m, "params": p}))
        while True:
            r = json.loads(s.w.recv())
            if r.get("id") == s.i: return r.get("result", r)
    def send(s, m, **p):
        try: return s.once(m, **p)
        except (websocket.WebSocketException, OSError): time.sleep(3); s.join(); return s.once(m, **p) # Chrome starts its window again after some changes
    def js(s, code): r = s.send("Runtime.evaluate", expression=code, returnByValue=True, awaitPromise=True); return r.get("result", {}).get("value", r.get("exceptionDetails", {}).get("text"))
    def open(s, url): s.send("Page.navigate", url="about:blank"); time.sleep(.6); s.send("Page.navigate", url=url); time.sleep(1.5)
    def fresh(s, first): s.open(LIVE + "?zip=98103"); s.js("(localStorage.clear(), sessionStorage.clear())"); None if first else s.js("localStorage.setItem('powday.v1.toured', '1')")
    def dark(s, on): sh("cmd uimode night " + ("yes" if on else "no")); time.sleep(2)
    def zone(s, z): sh("cmd time_zone_detector set_auto_detection_enabled false"); sh("cmd alarm set-timezone " + z); time.sleep(1); s.say("clock", sh("date"))
    def at(s, x, y):
        d = s.js("[devicePixelRatio, innerHeight]"); a = int(x * d[0]), int(s.bottom - (d[1] - y) * d[0])
        if not s.bottom - d[1] * d[0] <= a[1] <= s.bottom: raise ValueError(f"{int(x)}, {int(y)} is not on the screen")
        return a
    def press(s, x, y): sh("input tap %d %d" % s.at(x, y))
    def drag(s, x0, y0, x1, y1): a, b = s.at(x0, y0), s.at(x1, y1); sh(f"input swipe {a[0]} {a[1]} {b[0]} {b[1]} 350")
    def held(s, x, y): a = s.at(x, y); sh(f"input swipe {a[0]} {a[1]} {a[0]} {a[1]} 900")
    def pinch(s, x, y): s.send("Input.synthesizePinchGesture", x=x, y=y, scaleFactor=2.2, gestureSourceType="touch"); time.sleep(1)
    def turn(s, on): sh("settings put system accelerometer_rotation 0"); sh(f"settings put system user_rotation {int(on)}"); time.sleep(3)
    def back(s): sh("input keyevent 4"); time.sleep(1.2)
    def keys(s, t): sh("input text " + t.replace(" ", "%s")); time.sleep(1)
    def screen_words(s): return sh("uiautomator dump /sdcard/ui.xml > /dev/null; cat /sdcard/ui.xml")
    def press_words(s, *words, tries=4):
        for _ in range(tries):
            x = s.screen_words()
            for w in words:
                m = re.search(r'text="' + re.escape(w) + r'"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', x, re.I)
                if m: a = [int(v) for v in m.groups()]; sh(f"input tap {(a[0] + a[2]) // 2} {(a[1] + a[3]) // 2}"); s.say("the phone asked, answered:", w); time.sleep(1.5); return True
            time.sleep(1.5)
        return False
    def leave(s, seconds): sh("input keyevent 3"); time.sleep(seconds); sh("am start -n com.android.chrome/com.google.android.apps.chrome.Main"); time.sleep(3)
    def slow(s, on): s.send("Network.enable"); s.send("Network.emulateNetworkConditions", offline=False, latency=400 if on else 0, downloadThroughput=90000 if on else -1, uploadThroughput=40000 if on else -1); s.say("connection:", "slow, 0.7 megabits" if on else "normal")
    def ask(s, what): s.press_words("Never allow", "Block", "Don't allow", "Don’t allow", tries=3) or s.say("no question about the location")
    def recover(s): sh("cmd statusbar collapse"); s.close()
    def shot(s): r = adb("exec-out", "screencap", "-p", raw=True); return r[r.find(b"\x89PNG"):]
    def end(s): pass
make = Android
