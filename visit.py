"""A day's round: five visitors, two on an iPhone, two on an Android and one at a desktop, drawn by draw.py. python visit.py <iphone|android|desktop> walks that device's visitors.
VISITORS says what each one does. Change it every round. A step that fails doesn't stop the next. Nothing is sent: see round.yml and desktop.py.
Pictures come back in the log as PIC lines, what the page says as SAY, layout hints as FIT (many false alarms), a failed step as MISS."""
import base64, io, json, os, re, sys, time

LIVE, T0 = "https://mattbp.github.io/PowDay-preview/", time.time()
FIT = re.search(r'FIT = r"""(.*?)"""', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "phone.py")).read(), re.S).group(1)

class Device:
    """What every device can do. A device's own file adds: js, press, drag, held, pinch, turn, shot, open, dark, zone, back, keys, ask."""
    kind, who, n, touch = "", "", 0, True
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
        s.press(r[0] + r[2] / 2, r[1] + r[3] / 2); time.sleep(1.1); return True
    def text(s, what, sel, most=700): s.say(what, "|", s.js(f"[...document.querySelectorAll({json.dumps(sel)})].map(e => e.innerText.replace(/\\s+/g, ' ').trim()).filter(Boolean).join(' / ').slice(0, {most})"))
    def names(s, what="first resorts"): s.text(what, "#rows>li .who")
    def over(s, sel, dx, dy=0, at=.5):
        """A swipe (or wheel) that starts on something"""
        r = s.rect(sel); x = r[0] + r[2] * (.85 if dx < 0 else .15 if dx > 0 else .4); x = max(20, min(x, r[4] - 20)); y = r[1] + r[3] * at; s.drag(x, y, max(8, min(x + dx, r[4] - 8)), y + dy); time.sleep(1)
    def down(s): w, h = s.js("[innerWidth, innerHeight]"); s.drag(w / 2, h * .72, w / 2, h * .2); time.sleep(1)
    def hold(s, sel, nth=0): s.js(f"document.querySelectorAll({json.dumps(sel)})[{nth}]?.scrollIntoView({{ block: 'center' }})"); time.sleep(.5); r = s.rect(sel, nth); s.held(r[0] + r[2] * .3, r[1] + r[3] / 2)
    def y(s): return s.js("Math.round(scrollY)")
    def persona(s, name): s.tap("#skier"); s.js(f"[...document.querySelectorAll('#skiers button')].forEach(b => {{ if (b.innerText.includes({json.dumps(name)})) b.id = 'pickOne'; }})"); s.tap("#pickOne"); s.js("document.querySelector('#pickOne')?.removeAttribute('id')")
    def close(s): s.js("document.querySelectorAll('dialog[open]').forEach(d => d.close())"); time.sleep(.5)
    def visit(s, name):
        v = VISITORS[name]; s.who, s.n, t = name, 0, time.time(); s.say("visits on", s.about())
        try: s.dark(v.get("dark", True)); s.zone(v.get("zone", "America/Los_Angeles")); s.fresh(bool(v.get("first")))
        except Exception as e: s.miss("set-up", str(e)[:200])
        for f in v["steps"]:
            try: f(s)
            except Exception as e:
                s.miss(f.__name__, str(e)[:260]); s.look("after-" + f.__name__, False)
                try: s.recover()
                except Exception as e2: s.miss("recover", str(e2)[:160])
        s.say("minutes", round((time.time() - t) / 60, 1))
    def recover(s): s.close()

ROW = "#rows>li"
def popup(p, sel, name):
    p.tap(sel); p.text(name, "#popup", 1500); p.look(name + "-popup"); y = p.y()
    if p.rect("#popup .scr"): p.over("#popup .scr", -230, at=.75); p.look(name + "-hours")
    if p.touch: p.over("#popup", 0, -200, at=.9); p.say("list behind the popup moved from", y, "to", p.y())
    p.back(); p.say("after leaving the popup: open", p.js("!!document.querySelector('#popup[open]')"), "at", p.js("location.search + location.hash")); p.close()
# ---- Seattle powder chaser: the deepest day within reach
def s_list(p): p.go("?zip=98103#powday"); p.names(); p.look("list"); p.down(); p.look("list-lower"); p.js("scrollTo(0, 0)")
def s_headlines(p): p.over("#all", -260) if p.touch else None; p.look("filters"); p.tap("#onlyHeadlines"); p.names("headlines"); p.look("headlines"); p.tap("#all")
def s_popup(p): popup(p, 'li[data-id="crystal-mountain-wa"] .snow', "crystal")
def s_hold(p): p.hold(ROW + " .snow", 1); p.look("one-day-explained")
def s_map(p): p.tap("#ways [data-to=map]"); time.sleep(1); p.look("map"); r = p.rect(".board"); p.pinch(r[0] + r[2] / 2, r[1] + r[3] / 2); p.look("map-closer"); p.over(".board", -90, 60); p.look("map-dragged"); p.tap(".daypick [data-day='1']"); p.look("map-next-day")
# ---- Boston parent: first visit, location refused, a family ski day
def b_first(p): p.open(LIVE); time.sleep(5); p.look("first-visit", False); p.ask("location"); p.ready(); time.sleep(3); p.names(); p.text("tour", "#tour"); p.look("first-visit-answered")
def b_tour(p):
    for i in range(10):
        r = p.rect("#tour .next")
        if not r or not r[2]: break
        p.press(r[0] + r[2] / 2, r[1] + r[3] / 2); time.sleep(1.3); p.text(f"tour {i + 2}", "#tour"); p.look(f"tour-{i + 2}")
def b_bluebird(p): p.go("?zip=02139#bluebird"); p.names(); p.look("bluebird"); popup(p, ROW + " .snow", "bluebird")
def b_region(p): p.tap("#region"); time.sleep(2); p.names("regions"); p.look("regions"); p.tap(ROW + " .snow"); time.sleep(1); p.look("inside-a-region")
def b_search(p): p.go("?zip=02139#powday"); p.tap("#search"); p.keys("vermont"); time.sleep(1.5); p.names("vermont"); p.look("search-vermont")
# ---- Denver, Ikon: a morning of groomed runs
def d_list(p): p.go("?zip=80202&pass=ikon#groomerday"); p.names(); p.look("groomer"); p.down(); p.look("groomer-lower"); p.js("scrollTo(0, 0)")
def d_popup(p): popup(p, ROW + " .snow", "groomer")
def d_pass(p): p.tap("#pass"); p.look("passes"); p.tap("[data-pass=epic]"); p.look("two-passes"); p.js("document.querySelector('#pass').click()"); p.names("two passes")
def d_turn(p): p.turn(True); p.look("turned"); p.turn(False)
def d_map(p): p.go("?zip=80202&pass=ikon&region=map#groomerday"); time.sleep(1); p.look("map"); p.tap("[data-zoom]"); p.look("map-plus")
# ---- Portland, OpenSnow subscriber: plan one trip
def p_regions(p): p.go("?zip=97201#powday"); p.tap("#region"); time.sleep(3); p.look("regions"); p.tap('li[data-id="@oregon-cascades"] .snow'); time.sleep(1); p.names("oregon cascades"); p.look("oregon-cascades")
def p_popup(p): popup(p, 'li[data-id="mt-hood-meadows-or"] .snow', "meadows")
def p_sort(p): p.go("?zip=97201#powday"); p.say("sorts", p.js("[...document.querySelector('#sort').options].map(o => o.text).join(', ')")); p.js("(() => { const e = document.querySelector('#sort'); e.selectedIndex = 2; e.dispatchEvent(new Event('change', { bubbles: true })); })()"); time.sleep(1.5); p.names("third sort"); p.look("third-sort")
def p_end(p): p.js("scrollTo(0, document.body.scrollHeight)"); time.sleep(1); p.look("page-end")
# ---- Someone new each day. Dec 26: Epic holder in Salt Lake City, light, metric, leaves a note but doesn't send it
def n_great(p): p.go("?zip=84101&pass=epic#greatday"); p.names(); p.look("greatday"); popup(p, ROW + " .snow", "greatday")
def n_units(p):
    p.tap("#skier"); p.look("picker"); p.js("[...document.querySelectorAll('#skiers button, .pick button')].forEach(b => { if (/setting|unit/i.test(b.getAttribute('aria-label') || b.title || b.id || b.className)) b.dataset.gear = 1; })"); p.tap("[data-gear]"); p.look("settings"); p.text("settings", "#skiers, dialog[open]", 600)
def n_feedback(p):
    p.go("?zip=84101#powday"); p.js("scrollTo(0, 600)"); time.sleep(.7); p.js("scrollTo(0, 300)"); time.sleep(1); a = p.y(); p.tap("#feedback"); time.sleep(1.5); p.tap("#tellText"); time.sleep(1.5); p.keys("just looking"); p.look("feedback"); b = p.y(); p.tap("#tell .x"); time.sleep(1); p.say("list before, during and after Feedback", a, b, p.y())
# ---- Not a visitor: finds why Feedback moves the list (#277). DRAW="iphone:why android:why desktop:portland"
def w_feedback(p):
    see = "[Math.round(scrollY), Math.round(visualViewport.height), Math.round(visualViewport.offsetTop), Math.round(document.querySelector('#tell').getBoundingClientRect().top), Math.round(document.querySelector('#tell').getBoundingClientRect().bottom)]"
    hold = "(() => { const y = scrollY, f = () => { if (document.querySelector('#tell[open]')) { if (Math.round(scrollY) !== y) scrollTo(0, y); } else { removeEventListener('scroll', f); visualViewport.removeEventListener('scroll', f); } }; addEventListener('scroll', f); visualViewport.addEventListener('scroll', f); })()"
    close = "(() => { const y = scrollY; document.querySelector('#tell').addEventListener('close', () => { scrollTo(0, y); setTimeout(() => scrollTo(0, y), 350); }, { once: true }); })()"
    for name, change in (("warming up", "1"), ("as it is", "1"), ("held while open", hold), ("put back on close", close)):
        p.go("?zip=98103#powday"); p.js("scrollTo(0, 600)"); time.sleep(.7); p.js("scrollTo(0, 300)"); time.sleep(1); p.tap("#feedback"); p.js(change); time.sleep(4); a = p.js(see); p.look("open-" + name.replace(" ", "-"), False)
        p.js("document.activeElement.blur()"); time.sleep(2); b = p.js(see); p.tap("#tellText"); time.sleep(3); c = p.js(see); p.look("typed-" + name.replace(" ", "-"), False); p.keys("ab"); d = p.js(see); p.tap("#tell .x"); time.sleep(1.5)
        p.say("Feedback,", name, "| [list, seen height, seen from, sheet top, sheet bottom] opened", a, "keyboard away", b, "tapped", c, "typed", d, "closed", p.y())
def w_tour(p):
    """The tour on a first visit, in light and in dark: does its dark layer reach the bottom of the screen? (#281)"""
    for color in ("light", "dark"):
        p.dark(color == "dark"); time.sleep(6); p.fresh(True); p.go("?zip=98103#powday"); time.sleep(3); p.say(color, p.js("[innerHeight, screen.height, ...['#tour', '#tour .shade'].flatMap(q => { const e = document.querySelector(q); if (!e) return [q, null]; const r = e.getBoundingClientRect(); return [q, Math.round(r.top), Math.round(r.bottom)]; })]")); p.look(f"tour-{color}-1", False)
        for i in range(2, 8):
            r = p.rect("#tour .next"); p.press(r[0] + r[2] / 2, r[1] + r[3] / 2); time.sleep(1.4); p.look(f"tour-{color}-{i}", False)
        r = p.rect("#tour .next"); p.press(r[0] + r[2] / 2, r[1] + r[3] / 2); time.sleep(1.5); p.look(f"tour-{color}-after-done", False); p.down(); p.say(color, "after Done, left over:", p.js("['#tour', '#tourBelow', '#tourTop'].filter(q => document.querySelector(q)).join(' ') || 'nothing'"), "| a swipe moves the list to", p.y())
    p.js("localStorage.setItem('powday.v1.toured', '1')")
def w_live(p):
    """Feedback on the page as it is now: opened, keyboard away, box tapped, typed, closed (#277, #259)"""
    see = "[Math.round(scrollY), Math.round(visualViewport.height), Math.round(visualViewport.offsetTop), Math.round(document.querySelector('#tell').getBoundingClientRect().top), Math.round(document.querySelector('#tell').getBoundingClientRect().bottom)]"
    for n, y in ((1, 300), (2, 300), (3, 1200)):
        p.go("?zip=98103#powday"); p.js(f"scrollTo(0, {y + 300})"); time.sleep(.7); p.js(f"scrollTo(0, {y})"); time.sleep(1); a = p.y(); p.tap("#feedback"); time.sleep(4); b = p.js(see); p.js("document.activeElement.blur()"); time.sleep(2); c = p.js(see); p.tap("#tellText"); time.sleep(3); d = p.js(see); p.keys("ab"); e = p.js(see); p.look(f"typed-{n}", False); p.tap("#tell .x"); time.sleep(1.5); f = p.y(); p.look(f"closed-{n}", False); p.down()
        p.say("Feedback live", n, "| list before", a, "opened", b, "keyboard away", c, "tapped", d, "typed", e, "closed", f, "then a swipe moves it to", p.y())
# What could darken the part behind Safari's bar (#281)? Each way is tried in the test phone only, on the tour as the page has it now
POP = "#tour{width:100%!important;height:100%!important;margin:0!important;border:0!important;padding:0!important;background:none!important;overflow:visible!important}"
BELOW = {
 "0-as-it-is": ("", ""),
 "1-strip-in-the-page": ("#tour::after{content:none!important}#tourBelow{position:absolute;left:0;right:0;height:50vh;z-index:70;background:#03121ed9;pointer-events:none}",
   "const e = document.createElement('div'); e.id = 'tourBelow'; const put = () => e.style.top = scrollY + innerHeight + 'px'; put(); document.body.append(e); addEventListener('scroll', put); addEventListener('resize', put);"),
 "2-backdrop-below-only": ("#tour::after{content:none!important}" + POP + "#tour::backdrop{background:#03121ed9;clip-path:inset(var(--vh) 0 -50vh 0)}",
   "const t = document.querySelector('#tour'); document.documentElement.style.setProperty('--vh', innerHeight + 'px'); t.popover = 'manual'; t.showPopover();"),
 "3-backdrop-all": ("#tour::after{content:none!important}#tour .shade{fill:none!important}" + POP + "#tour::backdrop{background:#03121ed9}", "const t = document.querySelector('#tour'); t.popover = 'manual'; t.showPopover();"),
 "4-fixed-taller": ("#tour::after{content:none!important}#tourBelow{position:fixed;left:0;right:0;top:50vh;height:100vh;z-index:69;background:#d8430f}", "const e = document.createElement('div'); e.id = 'tourBelow'; document.body.append(e);"),
}
def w_below(p):
    p.dark(False)
    for name, (css, run) in BELOW.items():
        p.fresh(True); p.go("?zip=98103#powday"); time.sleep(2.5)
        p.say("below", name, p.js("(() => { try { document.head.insertAdjacentHTML('beforeend', '<style>' + " + json.dumps(css) + " + '</style>'); " + run + " const a = getComputedStyle(document.querySelector('#tour'), '::after'); return [innerHeight, a.content, a.top, a.height, a.backgroundColor, document.documentElement.scrollHeight]; } catch (e) { return String(e); } })()")); p.look(name + "-step1", False)
        r = p.rect("#tour .next"); p.press(r[0] + r[2] / 2, r[1] + r[3] / 2); time.sleep(1.4); p.look(name + "-step2", False)
def w_strip(p):
    """The way that works at the bottom, on every step in light and dark, with a thin line at the top edge so the clock's bar goes dark too"""
    css = BELOW["1-strip-in-the-page"][0] + "#tourTop{position:fixed;top:0;left:0;right:0;height:6px;z-index:69;pointer-events:none;background:color-mix(in srgb,#03121e 85%,var(--bg))}"
    run = BELOW["1-strip-in-the-page"][1] + " const t = document.createElement('div'); t.id = 'tourTop'; document.body.append(t);"
    for color, most in (("light", 7), ("dark", 2)):
        p.dark(color == "dark"); p.fresh(True); p.go("?zip=98103#powday"); time.sleep(2.5); n = p.js("document.documentElement.scrollHeight")
        p.say(color, p.js("(() => { try { document.head.insertAdjacentHTML('beforeend', '<style>' + " + json.dumps(css) + " + '</style>'); " + run + " return document.documentElement.scrollHeight; } catch (e) { return String(e); } })()"), "high, before", n); p.look(f"strip-{color}-1", False)
        for i in range(2, most + 1):
            r = p.rect("#tour .next"); p.press(r[0] + r[2] / 2, r[1] + r[3] / 2); time.sleep(1.4); p.look(f"strip-{color}-{i}", False); p.say(color, i, "list at", p.y(), "strip from", p.js("Math.round(document.querySelector('#tourBelow').getBoundingClientRect().top)"), "of", p.js("innerHeight"))
def w_top(p):
    """The thin line at the top edge that darkens the clock's bar in light colors, above the tour (#281)"""
    p.dark(False); time.sleep(6); p.fresh(True); p.go("?zip=98103#powday"); time.sleep(2.5)
    p.js("(() => { document.head.insertAdjacentHTML('beforeend', '<style>#tourTop{position:fixed;top:0;left:0;right:0;height:6px;z-index:71;pointer-events:none;background:color-mix(in srgb,#03121e 85%,var(--bg))}</style>'); const t = document.createElement('div'); t.id = 'tourTop'; document.body.append(t); })()"); p.look("top-1", False)
    r = p.rect("#tour .next"); p.press(r[0] + r[2] / 2, r[1] + r[3] / 2); time.sleep(1.4); p.look("top-2", False)
    p.tap("#tour .end"); p.js("document.querySelector('#tourTop').remove()"); time.sleep(1.5); p.look("top-after", False)
VISITORS = {
 "last": dict(dark=False, steps=[w_tour, w_top]), "strip": dict(dark=False, steps=[w_strip]), "below": dict(dark=False, steps=[w_below]), "why": dict(steps=[w_feedback]), "live": dict(dark=False, steps=[w_tour, w_live]),
 "seattle": dict(steps=[s_list, s_headlines, s_popup, s_hold, s_map]),
 "boston": dict(dark=False, zone="America/New_York", first=True, steps=[b_first, b_tour, b_bluebird, b_region, b_search]),
 "denver": dict(zone="America/Denver", steps=[d_list, d_popup, d_pass, d_turn, d_map]),
 "portland": dict(dark=False, steps=[p_regions, p_popup, p_sort, p_end]),
 "new": dict(dark=False, zone="America/Denver", steps=[n_great, n_units, n_feedback]),
}
if __name__ == "__main__":
    kind = sys.argv[1]; today = json.load(open("who.json"))[kind]
    if len(sys.argv) > 2: today = today[int(sys.argv[2]):][:1] # each iPhone is a machine of its own
    if not today: print("nobody on this one today"); raise SystemExit
    if len(sys.argv) > 3: print(VISITORS[today[0]].get("zone", "America/Los_Angeles")); raise SystemExit # "zone": the clock to start the device with
    p = getattr(__import__("dev_" + kind), "make")(); print("SAY", "round", kind, "ready after", round(time.time() - T0), "seconds", p.about(), flush=True)
    for name in today: p.visit(name)
    p.end(); print("SAY round", kind, "minutes", round((time.time() - T0) / 60, 1))
