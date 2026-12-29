"""What a person can do on PowDay, as moves for stories.py. Every move says what it met and most take a picture. p is the device."""
import json, random, time
ROW = "#rows>li"
# the small tips in a snow popup (#285): when did the bubble come, what does it say, is all of it on the screen, and what lies under it?
WATCH = "(() => { window.tipSeen = { opened: null, came: null }; const p = document.querySelector('#popup'); window.tipEye?.disconnect(); window.tipEye = new MutationObserver(() => { if (p.open && tipSeen.opened == null) tipSeen.opened = performance.now(); if (document.querySelector('#hint') && tipSeen.came == null) tipSeen.came = performance.now(); }); tipEye.observe(p, { attributes: true, childList: true }); })()"
TIP = "(() => { const h = document.querySelector('#hint'), t = window.tipSeen ?? {}; if (!h) return null; const r = h.getBoundingClientRect(), under = new Set(); h.style.visibility = 'hidden'; for (let x = r.left + 4; x < r.right; x += 9) for (let y = r.top + 3; y < r.bottom; y += 6) { const e = document.elementFromPoint(x, y); if (e && !e.children.length && e.textContent.trim()) under.add((e.className || e.tagName) + ': ' + e.textContent.trim().slice(0, 30)); } h.style.visibility = ''; return { says: h.innerText, kind: h.dataset.tip, byItself: h.className === 'own', after: t.came && t.opened ? Math.round(t.came - t.opened) + ' ms' : '?', box: [r.left, r.top, r.right, r.bottom].map(Math.round), screen: [innerWidth, innerHeight], covers: [...under] }; })()"
def tip(p, when): p.say("TIP", when, "|", json.dumps(p.js(TIP), ensure_ascii=False))
SEEN = "(() => { const o = document.querySelector('dialog[open], #tell[open]'), t = document.querySelector('#tour'); return { at: location.search + location.hash, list: Math.round(scrollY), open: o ? o.id || 'a dialog' : t ? 'the tour' : [...document.querySelectorAll('#skiers, #passes')].filter(e => !e.hidden).map(e => e.id).join(' ') || 'nothing', rows: document.querySelectorAll('#rows>li').length, empty: document.querySelector('#empty')?.hidden ? '' : document.querySelector('#empty')?.innerText }; })()"
def state(p, what): p.say(what, "|", json.dumps(p.js(SEEN), ensure_ascii=False))
def move(f): return lambda *a, **k: _named(lambda p: f(p, *a, **k), f.__name__ + (":" + str(a[0])[:30].replace(" ", "-") if a else ""))
def _named(g, name): g.__name__ = name; return g
@move
def arrive(p, link=""):
    """opens PowDay as they would: '' for the front page, '#bluebird', or a friend's link such as '?pass=ikon&region=map#greatday'"""
    p.go(link); p.names(); state(p, "arrives"); p.look("arrives")
@move
def again(p, link=""): p.go(link); state(p, "comes back later"); p.look("comes-back")
@move
def scroll(p, times=1, look=True):
    for _ in range(times): p.down(); time.sleep(.4)
    state(p, f"scrolled {times}"); p.look("scrolled") if look else None
@move
def top(p): p.js("scrollTo(0, 0)"); time.sleep(.5)
@move
def think(p, seconds=3): time.sleep(seconds)
@move
def resort(p, name="", nth=0, close="x", swipe=1, what="popup"):
    """opens a resort by its name (any part) or its place in the list, reads it, swipes the hours, and leaves by 'x', 'back', 'outside' or not at all ('')"""
    if name: p.js(f"(() => {{ document.querySelectorAll('[data-mine]').forEach(e => delete e.dataset.mine); const l = [...document.querySelectorAll('#rows>li')].find(e => e.querySelector('.name')?.innerText.toLowerCase().includes({json.dumps(name.lower())})); if (l) l.querySelector('.snow').dataset.mine = 1; }})()"); sel, nth = "[data-mine]", 0
    else: sel = ROW + " .snow"
    p.js(WATCH)
    if not p.tap(sel, nth): return p.say("couldn't find", name or nth)
    time.sleep(1); tip(p, "at " + (name or f"number {nth + 1}")); p.text(what, "#popup", 1500); p.look(what)
    for i in range(swipe if p.rect("#popup .scr") else 0): p.over("#popup .scr", -230, at=.75); p.look(what + "-hours")
    if close == "x": p.tap("#popup .x")
    elif close == "back": p.back()
    elif close == "outside": r = p.rect("#popup"); y = r[1] / 2 if r[1] > 60 else r[5] - 15 if len(r) > 5 and r[1] + r[3] < r[5] - 30 else 0; p.press(r[0] + 40, y) if y else p.say("nothing outside to tap")
    time.sleep(.8); state(p, f"left the popup by {close or 'nothing'}"); p.close() if close else None
@move
def day(p, nth=0): p.hold(ROW + " .snow", nth); p.look("presses-a-day"); p.close()
@move
def search(p, words, clear=True):
    """types it as they'd write it, mistakes and all"""
    p.js("scrollTo(0, 0)"); p.js("document.querySelector('#search').value = ''"); p.tap("#search"); p.keys(words) if words else p.js("document.querySelector('#search').dispatchEvent(new Event('input', { bubbles: true }))"); time.sleep(1.6); p.names(f"searched '{words}'"); state(p, f"searched '{words}'"); p.look("search-" + "".join(c for c in words if c.isalnum())[:14])
    if clear: p.js("(() => { const e = document.querySelector('#search'); e.value = ''; e.dispatchEvent(new Event('input', { bubbles: true })); e.blur(); })()"); time.sleep(1)
@move
def kind(p, name):
    """another kind of day: PowDay, BlueBird, GroomerDay or GreatDay"""
    p.js("scrollTo(0, 0)"); p.persona(name); time.sleep(1); p.names("now " + name); p.look("now-" + name.lower())
@move
def picker(p): p.js("scrollTo(0, 0)"); p.tap("#skier"); p.look("picker")
@move
def chip(p, sel, what):
    """a button in the filters' row: '#onlyHeadlines', '#onlySmall', '#onlyFavorites', '#region', '#all'"""
    p.js("scrollTo(0, 0)"); p.tap(sel); time.sleep(1.5); p.names(what); state(p, what); p.look(what.replace(" ", "-"))
@move
def filters(p): p.over("#all", -260) if p.touch else None; p.look("filters-swiped")
@move
def passes(p, *ids):
    p.js("scrollTo(0, 0)"); p.tap("#pass"); p.look("passes")
    for i in ids: p.tap(f"[data-pass={i}]")
    p.tap("#pass"); time.sleep(1); p.names("passes " + " ".join(ids)); state(p, "passes " + " ".join(ids)); p.look("with-passes")
@move
def star(p, *nths):
    for n in nths: p.tap(ROW + " .star", n)
    p.look("starred"); p.say("starred", p.js("[...document.querySelectorAll('#rows>li .star[aria-pressed=true]')].map(e => e.getAttribute('aria-label')).join(' / ')"))
@move
def sort(p, value): p.js("scrollTo(0, 0)"); p.js(f"(() => {{ const e = document.querySelector('#sort'); e.value = {json.dumps(value)}; e.dispatchEvent(new Event('change', {{ bubbles: true }})); }})()"); time.sleep(1.5); p.names("sorted by " + value); p.look("sorted-" + value)
@move
def big_map(p, pinch=True, drag=(-90, 60), pick=True):
    p.js("scrollTo(0, 0)"); p.tap("#ways [data-to=map]"); time.sleep(1.5); p.look("map"); r = p.rect(".board")
    if pinch: p.pinch(r[0] + r[2] / 2, r[1] + r[3] / 2); p.look("map-closer")
    if drag: p.over(".board", *drag); p.look("map-dragged")
    if pick: r = p.rect(".board"); p.press(r[0] + r[2] * .5, r[1] + r[3] * .5); time.sleep(1.2); p.text("picked", "#picked", 500); p.look("map-picked")
@move
def map_day(p, n=1): p.tap(f".daypick [data-day='{n}']"); p.look("map-another-day")
@move
def to_list(p): p.js("scrollTo(0, 0)"); p.tap("#ways [data-to=list]"); time.sleep(1); state(p, "back on the list"); p.look("back-on-the-list")
@move
def region(p, nth=0): p.js("scrollTo(0, 0)"); p.tap("#region"); time.sleep(2.5); p.names("regions"); p.look("regions"); p.tap(ROW + " .snow", nth); time.sleep(1.5); p.names("inside the region"); p.look("inside-a-region")
@move
def sideways(p, scroll=True): p.turn(True); p.look("sideways"); p.down() if scroll else None; p.look("sideways-lower") if scroll else None; p.turn(False); state(p, "upright again"); p.look("upright-again")
@move
def away(p, seconds=8): """puts the phone away, or goes to another tab, and returns"""; p.leave(seconds); state(p, "came back"); p.look("came-back")
@move
def wrong(p, sel, nth=0, what="wrong tap"):
    """taps something that looks as if it does something. What does the page do?"""
    away = p.js(f"document.querySelectorAll({json.dumps(sel)})[{nth}]?.closest('a')?.host ?? ''") # a logo, a name (Dec 27) and a drive time (Dec 29) are links to other sites, and later taps would land there
    if away or ".logo" in sel: return p.say(what, "| not tapped: it's a link to", away)
    a = p.js(SEEN); p.tap(sel, nth); b = p.js(SEEN); p.say(what, "|", "nothing happened" if a == b else json.dumps(b, ensure_ascii=False)); p.look("tapped-" + what.replace(" ", "-")); p.close()
@move
def tour(p, leave=99):
    """follows the tour, or leaves it by the X after that many steps (0: at once)"""
    for i in range(12):
        r = p.rect("#tour .next")
        if not r or not r[2]: break
        p.text(f"tour {i + 1}", "#tour"); p.look(f"tour-{i + 1}")
        if i >= leave: p.tap("#tour .end"); break
        r = p.rect("#tour .next"); p.press(r[0] + r[2] / 2, r[1] + r[3] / 2); time.sleep(1.3)
    time.sleep(1); state(p, "after the tour"); p.look("after-the-tour")
@move
def first(p, link=""):
    """the very first visit: the phone asks for the location, and they say no"""
    from visit import LIVE
    p.open(LIVE + link); time.sleep(5); p.look("first-visit", False); p.ask("location"); p.ready(); time.sleep(3); p.names(); state(p, "first visit"); p.look("first-visit-answered")
@move
def units(p, to=("cm", "C", "km/h")):
    p.js("scrollTo(0, 0)"); p.tap("#skier"); p.tap("#skiers .gear"); p.look("settings"); [p.tap(f"[data-to='{u}'][data-unit]") for u in to]; p.look("settings-changed"); p.tap("#skier"); p.look("other-units")
@move
def howto(p): p.js("document.querySelector('#howto').scrollIntoView({ block: 'center' })"); time.sleep(.8); p.tap("#howto summary"); p.text("how to read this", "#howto", 1200); p.look("how-to-read-this")
@move
def note(p, words):
    """starts a note in Feedback and never sends it"""
    y = p.y(); p.tap("#feedback"); time.sleep(1.5); p.tap("#tellText"); time.sleep(1.5); p.keys(words); p.look("feedback"); p.tap("#tell .x"); time.sleep(1); p.say("list before and after Feedback", y, p.y()); p.tap("#feedback"); time.sleep(1.5); p.say("the words are kept:", p.js("document.querySelector('#tellText')?.value")); p.tap("#tell .x"); time.sleep(.8)
@move
def slow(p, on=True): p.slow(on)
@move
def clumsy(p, pixels=9): p.clumsy = pixels; p.say("taps up to", pixels, "pixels off")
@move
def twice(p, sel, nth=0): r = p.rect(sel, nth); p.press(r[0] + r[2] / 2, r[1] + r[3] / 2); p.press(r[0] + r[2] / 2, r[1] + r[3] / 2); time.sleep(1.5); state(p, "tapped twice"); p.look("tapped-twice"); p.close()
@move
def pull(p): p.js("scrollTo(0, 0)"); w, h = p.js("[innerWidth, innerHeight]"); p.drag(w / 2, h * .35, w / 2, h * .85); time.sleep(3); p.ready(); state(p, "pulled down to refresh"); p.look("pulled-down")
@move
def end(p): p.js("scrollTo(0, document.body.scrollHeight)"); time.sleep(1); p.look("page-end")
@move
def number(p, n=1):
    """in an open popup, taps the two numbers in the line on top, such as 4+7", to ask what they mean (#298 took the day graph away)"""
    if not p.rect("#popup .sure>.on .two"): return p.say("no two numbers in the line:", p.js("document.querySelector('#popup .sure>.on')?.innerText"))
    p.tap("#popup .sure>.on .two"); time.sleep(.6); tip(p, "after a tap on the numbers"); p.look("taps-a-number")
HOURS = "(() => { const q = s => document.querySelector('#popup ' + s), e = q('.scr'); return e && { day: q('.day1')?.innerText, line: q('.sure>.on')?.innerText, at: Math.round(e.scrollLeft), of: e.scrollWidth - e.clientWidth, gusts: [...document.querySelectorAll('#popup .blow b')].filter(b => { const r = b.getBoundingClientRect(), v = e.getBoundingClientRect(); return r.right > v.left && r.left < v.right; }).map(b => b.innerText).join(' / '), list: Math.round(scrollY) }; })()"
@move
def to_day(p, days, by="arrow", most=18):
    """in an open snow popup, goes to the day that many days from today, by the arrow or by swiping. How many tries, and do the line, the day and the gusts agree on the way?"""
    want = p.js(f"new Date(Date.now() + {days} * 864e5).toLocaleDateString('en-US', {{ weekday: 'short' }})"); last = None
    for n in range(most + 1):
        h = p.js(HOURS)
        if not h: return p.say("no hours to go through")
        p.say(f"by {by}, {n} so far, wants {want} |", json.dumps(h, ensure_ascii=False))
        if (h["day"] or "").startswith(want) and n: break
        if n > 1 and h["at"] == last: p.say("it doesn't go on"); break
        last = h["at"]
        if by == "arrow": p.tap("#popup .arr.r")
        else: p.over("#popup .scr", -260, at=.6); time.sleep(.6)
        if n == 1: p.look(f"on-the-way-by-{by}", False)
    p.look(f"reached-{want}-by-{by}")
@move
def tips(p, on=False): p.tap("#popup .x") if p.js("!!document.querySelector('#popup[open]')") else None; p.js("scrollTo(0, 0)"); p.tap("#skier"); p.tap("#skiers .gear"); p.look("settings"); p.tap(f"#skiers [data-tips={'On' if on else 'Off'}]"); p.look("tips-" + ("on" if on else "off")); p.tap("#skier"); p.say("tips are kept as", p.js("JSON.parse(localStorage.getItem('powday.v1'))?.tips"), "shown so far", p.js("localStorage.getItem('powday.v1.tips')"))
FELL = "(() => { const b = document.querySelector('.fell'), c = document.querySelector('.board canvas'); return { shown: !!b && !b.hidden, says: b?.innerText.replace(/\\s+/g, ' '), label: b?.getAttribute('aria-label'), drawn: c && getComputedStyle(c).visibility }; })()"
@move
def snowmap(p, stop=True):
    """the map with the last 24 hours of snow playing over it (#316): what does it say, can it be stopped, and is it clear what the colors mean?"""
    p.js("scrollTo(0, 0)"); p.tap("#ways [data-to=map]")
    for n in range(4): time.sleep(1.2); p.say("SNOWMAP", n, "|", json.dumps(p.js(FELL), ensure_ascii=False)); p.look(f"snowmap-{n}", False)
    if stop and p.js("document.querySelector('.fell')?.hidden === false"): p.tap(".fell"); time.sleep(1); p.say("SNOWMAP after a tap |", json.dumps(p.js(FELL), ensure_ascii=False)); p.look("snowmap-tapped")
    time.sleep(8); p.say("SNOWMAP later |", json.dumps(p.js(FELL), ensure_ascii=False)); p.look("snowmap-later")

@move
def pickday(p, days=(), place=0, swipe=0):
    """"Pick My Great Day" (#342), or "Compare favorites" when Favorites is on (#340): the button at the bottom, days switched on or off (0 is today), then one of the places"""
    if not p.tap("#pickday"): return p.say("no such button")
    time.sleep(1.2); p.text("PICK opens", "#mine", 1200); p.look("pick-opens")
    for d in days: p.tap(f"#mine [data-pick='{d}']")
    if days: p.text("PICK days " + " ".join(map(str, days)), "#mine", 1200); p.look("pick-days")
    if swipe and p.rect("#mine .sbs"): p.over("#mine .sbs", -220); p.look("pick-swiped")
    if place is not None and p.tap("#mineBody [data-id]", place): time.sleep(1.2); p.text("PICK's place", "#popup", 1300); p.look("pick-place"); p.tap("#popup .x"); time.sleep(.8); p.look("pick-again")
    p.close(); p.close(); state(p, "left the picker")
@move
def reach(p, minutes):
    """the longest drive for Best day (#398): 180, 360, 600 or 0 for any"""
    p.js("scrollTo(0, 0)"); p.tap(f"[data-reach='{minutes}']"); time.sleep(1); p.names(f"best within {minutes}"); p.look(f"reach-{minutes}")
@move
def links(p):
    """in an open popup: which links are at the bottom, and where do they go? They are never tapped"""
    p.say("LINKS", json.dumps(p.js("[...document.querySelectorAll('#popup a')].map(a => [a.innerText.trim() || a.getAttribute('aria-label') || a.title, a.host])"), ensure_ascii=False)); p.js("(() => { const e = document.querySelector('#popup'); e.scrollTop = e.scrollHeight; })()"); p.look("popup-bottom")
@move
def tile(p, name, nth=2):
    """taps one day of a resort in the list, as many days on as nth, and sees whether the popup opens there (#412)"""
    p.js(f"(() => {{ document.querySelectorAll('[data-mine]').forEach(e => delete e.dataset.mine); const l = [...document.querySelectorAll('#rows>li')].find(e => e.querySelector('.name')?.innerText.toLowerCase().includes({json.dumps(name.lower())})); if (l) l.querySelectorAll('.spot')[{nth}].dataset.mine = 1; }})()")
    if not p.tap("[data-mine]"): return p.say("couldn't find", name)
    time.sleep(1); p.say("TILE", name, nth, "|", json.dumps(p.js(HOURS), ensure_ascii=False)); p.text("popup", "#popup", 1300); p.look("a-later-day"); p.tap("#popup .x"); p.close()
