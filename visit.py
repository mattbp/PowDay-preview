"""One night's round: ten visitors on four iPhones, four Androids and two desktops, drawn by draw.py. python visit.py <iphone|android|desktop|screen> [n] walks that device's visitors.
stories.py says who each one is and what they do tonight, moves.py what a person can do. A step that fails doesn't stop the next. Nothing is sent: see round.yml and dev_desktop.py.
Pictures come back in the log as PIC lines, what the page says as SAY, layout hints as FIT (many false alarms), a failed step as MISS."""
import base64, io, json, os, random, re, sys, time

LIVE, T0 = "https://mattbp.github.io/PowDay-preview/", time.time()
FIT = re.search(r'FIT = r"""(.*?)"""', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "phone.py")).read(), re.S).group(1)

class Device:
    """What every device can do. A device's own file adds: js, press, drag, held, pinch, turn, shot, open, dark, zone, back, keys, ask."""
    kind, who, n, touch, clumsy = "", "", 0, True, 0
    def say(s, *a): print("SAY", s.who, s.kind, *a, flush=True)
    def miss(s, *a): print("MISS", s.who, s.kind, *a, flush=True)
    def look(s, what, fit=True):
        time.sleep(.8); s.n += 1
        from PIL import Image
        try: im = Image.open(io.BytesIO(s.shot())).convert("RGB")
        except Exception as e: return s.miss("picture", what, str(e)[:160])
        w = 1100 if im.width > im.height else 480; im = im.resize((w, im.height * w // im.width)); b = io.BytesIO(); im.save(b, "JPEG", quality=70)
        print("PIC", f"{s.who}-{s.n:02d}-{what}-{s.kind}", base64.b64encode(b.getvalue()).decode(), flush=True)
        if fit:
            try: print("FIT", s.who, what, json.dumps(s.js("(" + FIT + ")()"), ensure_ascii=False)[:1500], flush=True)
            except Exception as e: s.miss("fit", str(e)[:100])
    def ready(s, most=40):
        for _ in range(most):
            if s.js("document.querySelectorAll('#rows .name').length > 2 && !document.querySelector('#rows .skeleton')"): break
            time.sleep(1)
        else: s.miss("no resorts after", most, "seconds")
        time.sleep(.8)
    def go(s, path): t = time.time(); s.open(LIVE + path); s.ready(); s.say("resorts after", round(time.time() - t, 1), "seconds, at", s.js("location.search + location.hash"))
    def rect(s, sel, nth=0): return s.js(f"(() => {{ const e = document.querySelectorAll({json.dumps(sel)})[{nth}]; if (!e) return null; const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height, innerWidth, innerHeight]; }})()")
    def tap(s, sel, nth=0):
        s.js(f"(() => {{ const e = document.querySelectorAll({json.dumps(sel)})[{nth}]; if (!e) return; const v = e.getBoundingClientRect(), p = getComputedStyle(e).position; if (p !== 'fixed' && !e.closest('dialog, #tell, #tour') && (v.top < 60 || v.bottom > innerHeight - 90)) e.scrollIntoView({{ block: 'center' }}); if (v.right > innerWidth - 24 || v.left < 24) e.scrollIntoView({{ inline: 'center', block: 'nearest' }}); }})()"); time.sleep(.5)
        r = s.rect(sel, nth)
        if not r or not r[2]: s.miss("nothing to tap at", sel); return False
        off = lambda: random.uniform(-s.clumsy, s.clumsy) if s.clumsy else 0
        s.press(max(2, r[0] + r[2] / 2 + off()), max(2, r[1] + r[3] / 2 + off())); time.sleep(1.1); return True
    def text(s, what, sel, most=700): s.say(what, "|", s.js(f"[...document.querySelectorAll({json.dumps(sel)})].map(e => e.innerText.replace(/\\s+/g, ' ').trim()).filter(Boolean).join(' / ').slice(0, {most})"))
    def names(s, what="first resorts"): s.text(what, "#rows>li .who")
    def over(s, sel, dx, dy=0, at=.5):
        """A swipe (or wheel) that starts on something"""
        r = s.rect(sel); x = r[0] + r[2] * (.85 if dx < 0 else .15 if dx > 0 else .4); x = max(20, min(x, r[4] - 20)); y = r[1] + r[3] * at; s.drag(x, y, max(8, min(x + dx, r[4] - 8)), y + dy); time.sleep(1)
    def down(s): w, h = s.js("[innerWidth, innerHeight]"); s.drag(w / 2, h * .72, w / 2, h * .2); time.sleep(1)
    def hold(s, sel, nth=0): s.js(f"document.querySelectorAll({json.dumps(sel)})[{nth}]?.scrollIntoView({{ block: 'center' }})"); time.sleep(.5); r = s.rect(sel, nth); s.held(r[0] + r[2] * .3, r[1] + r[3] / 2)
    def y(s): return s.js("Math.round(scrollY)")
    def persona(s, name):
        for _ in range(3):
            if s.js("!document.querySelector('#skiers').hidden"): break
            s.tap("#skier")
        s.js(f"[...document.querySelectorAll('#skiers button')].forEach(b => {{ if (b.innerText.includes({json.dumps(name)})) b.id = 'pickOne'; }})"); s.tap("#pickOne"); s.js("document.querySelector('#pickOne')?.removeAttribute('id')")
    def close(s): s.js("document.querySelectorAll('dialog[open]').forEach(d => d.close())"); time.sleep(.5)
    def visit(s, name):
        v = visitors()[name]; s.who, s.n, s.clumsy, t = name, 0, 0, time.time(); s.say("visits on", s.about())
        try:
            s.dark(v.get("dark", True)); s.zone(v.get("zone", "America/Los_Angeles")); s.fresh(bool(v.get("first")))
            if v.get("at"): s.seat(*v["at"], v["country"], bool(v.get("first")))
        except Exception as e: s.miss("set-up", str(e)[:200])
        for f in v["steps"]:
            try: f(s)
            except Exception as e:
                s.miss(f.__name__, str(e)[:260]); s.look("after-" + f.__name__, False)
                try: s.recover()
                except Exception as e2: s.miss("recover", str(e2)[:160])
        s.say("minutes", round((time.time() - t) / 60, 1))
    def recover(s): s.close()
    def seat(s, lat, lon, country, first):
        """The place this visitor's browser already knows, as after an allowed location. So Canada works too, and gets its own units"""
        s.js("(localStorage.setItem('powday.v1', JSON.stringify({ place: { square: { row: %d, col: %d }, approximate: false, asked: true, country: '%s' } })), %s)" % (int((lat + 90) * 10), int((lon + 180) * 10), country, "localStorage.setItem('powday.v1.toured', 'owed')" if first else "1"))
    def slow(s, on): s.say("no slow connection on this device") # a device that can, says how

def visitors():
    import checks, stories
    people = json.load(open("people.json")) if os.path.exists("people.json") else {}; own = {k: {a: p[a] for a in ("dark", "zone", "at", "country")} for k, p in people.items()}
    return {**checks.CHECKS, **{k: {**own.get(k, {}), **v} for k, v in stories.STORIES.items()}}
if __name__ == "__main__":
    kind = sys.argv[1]; today = json.load(open("who.json")).get(kind, [])
    if len(sys.argv) > 2: today = today[int(sys.argv[2]):][:1] # each phone is a machine of its own
    if len(sys.argv) > 3: print(visitors()[today[0]].get("zone", "America/Los_Angeles") if today else "America/Los_Angeles"); raise SystemExit # "zone": the clock to start the device with
    if not today: print("nobody on this one"); raise SystemExit
    p = getattr(__import__("dev_" + kind), "make")(); print("SAY", "round", kind, "ready after", round(time.time() - T0), "seconds", p.about(), flush=True)
    for name in today: p.visit(name)
    p.end(); print("SAY round", kind, "minutes", round((time.time() - T0) / 60, 1))
