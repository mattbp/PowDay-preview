"""Not visitors: walks that find a cause or check a fix. DRAW="iphone:live,live android:live" bash run.sh, then fetch.sh"""
import json, time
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
def w_search(p):
    """iPhone: where is the search box while someone types, with a match, without one, and after the keyboard is put away? (Atlanta, Dec 26, iOS 26: behind the clock)"""
    see = "(() => { const r = document.querySelector('#search').getBoundingClientRect(), v = visualViewport; return { list: Math.round(scrollY), seenFrom: Math.round(v.offsetTop), seen: Math.round(v.height), page: document.documentElement.scrollHeight, box: [Math.round(r.top), Math.round(r.bottom)], typed: document.querySelector('#search').value, rows: document.querySelectorAll('#rows>li').length }; })()"
    for n in (1, 2, 3):
        p.go("?zip=98103#powday"); p.say("search", n, "before", p.js(see)); p.tap("#search"); time.sleep(2); p.say("search", n, "tapped", p.js(see)); p.look(f"search-{n}-tapped", False)
        p.keys("crystal" if n == 3 else "beach mo"); time.sleep(1.5); p.say("search", n, "typed", p.js(see)); p.look(f"search-{n}-typed", False); time.sleep(4); p.say("search", n, "6 seconds later", p.js(see))
        p.js("document.activeElement.blur()"); time.sleep(2); p.say("search", n, "keyboard away", p.js(see)); p.look(f"search-{n}-away", False)
def w_found(p):
    """The fixes of Dec 26, 6:37 AM PT: the search box stays in view (#311), Show all resorts brings no keyboard (#309), the bars tip stands above the bars (#310)"""
    import moves
    see = "(() => { const r = document.querySelector('#search').getBoundingClientRect(), v = visualViewport; return { list: Math.round(scrollY), seenFrom: Math.round(v.offsetTop), seen: Math.round(v.height), page: document.documentElement.scrollHeight, boxSeenAt: [Math.round(r.top - v.offsetTop), Math.round(r.bottom - v.offsetTop)], typed: document.querySelector('#search').value, rows: document.querySelectorAll('#rows>li').length, focus: document.activeElement.id || document.activeElement.tagName }; })()"
    def words(tag, w, away=True):
        p.tap("#search"); time.sleep(2); a = p.js(see); p.keys(w); time.sleep(1.5); p.say("BOX", tag, w, "| tapped", a, "| typed", p.js(see)); p.look(f"box-{tag}", False); time.sleep(3); p.say("BOX", tag, w, "| later", p.js(see))
        if away: p.js("document.activeElement.blur()"); time.sleep(2); p.say("BOX", tag, w, "| away", p.js(see)); p.look(f"box-{tag}-away", False)
    clear = "(() => { const e = document.querySelector('#search'); e.value = ''; e.dispatchEvent(new Event('input', { bubbles: true })); e.blur(); })()"
    p.dark(True); time.sleep(5); p.fresh(True); p.go("?zip=30301#powday"); time.sleep(3); moves.tour(3)(p); p.js("scrollTo(0, 0)"); words("first-after-tour", "beach moutain", False); p.js(clear); time.sleep(1); words("second-same-visit", "beech", False); p.js(clear); time.sleep(1); words("third-same-visit", "crystal")
    p.dark(False); time.sleep(5); p.js("localStorage.setItem('powday.v1.toured', '1')")
    for n, w in enumerate(("beach mo", "crystal", "alpental night", "crystal", "zz")): p.go("?zip=98103#powday"); words(f"fresh-{n + 1}", w)
    p.go("?zip=98103&pass=snow#powday"); p.tap("#onlyHeadlines"); time.sleep(1.5); p.look("all-before", False); p.tap("#clear"); time.sleep(2.5); p.say("ALL", "after Show all resorts", p.js(see)); p.look("all-after", False)
    p.js("localStorage.removeItem('powday.v1.tips')"); p.go("?zip=98103#powday"); p.js("Object.keys(localStorage)"); p.say("kept", p.js("JSON.stringify(Object.keys(localStorage))"))
    for n in range(5): moves.resort(nth=n, swipe=0, close="x")(p)
LOG = """(() => { window.scrolls = []; const t0 = performance.now(), put = (who, x) => { if (scrolls.length < 60) scrolls.push([Math.round(performance.now() - t0), who, Math.round(scrollY), Math.round(visualViewport.offsetTop), x ?? '']); };
 for (const k of ['scrollTo', 'scrollBy']) { const f = window[k].bind(window); window[k] = (...a) => { put('page calls ' + k, JSON.stringify(a).slice(0, 40)); f(...a); }; }
 addEventListener('scroll', () => put('scrolled')); visualViewport.addEventListener('scroll', () => put('seen part moved')); visualViewport.addEventListener('resize', () => put('seen part resized', Math.round(visualViewport.height)));
 const q = document.querySelector('#search'); for (const k of ['focus', 'blur', 'keydown', 'input']) q.addEventListener(k, e => put(k, q.value)); })()"""
HOLD = "(() => { const q = document.querySelector('#search'); q.addEventListener('focus', () => { const y = Math.round(scrollY), stay = () => { if (document.activeElement === q) { if (Math.round(scrollY) !== y) scrollTo(0, y); } else { removeEventListener('scroll', stay); visualViewport.removeEventListener('scroll', stay); } }; addEventListener('scroll', stay); visualViewport.addEventListener('scroll', stay); }); })()"
FIXED = "(() => { document.head.insertAdjacentHTML('beforeend', '<style>.top.held{position:fixed!important;top:0!important;left:0;right:0;margin:0!important;padding:8px 16px 0!important;z-index:9}</style>'); const q = document.querySelector('#search'), h = document.querySelector('.top'), m = document.querySelector('main'); q.addEventListener('focus', () => { const b = h.getBoundingClientRect(); h.classList.add('held'); m.style.paddingTop = b.height + 'px'; }); q.addEventListener('blur', () => { h.classList.remove('held'); m.style.paddingTop = ''; }); })()"
QUIET = "addEventListener('input', e => e.stopImmediatePropagation(), true)"
def w_moves(p):
    """What moves the search box on an iPhone while typing (#311), and what stops it? Each way is put into the test phone's page only"""
    see = "(() => { const r = document.querySelector('#search').getBoundingClientRect(), v = visualViewport; return { list: Math.round(scrollY), seenFrom: Math.round(v.offsetTop), boxSeenAt: Math.round(r.top - v.offsetTop), typed: document.querySelector('#search').value, rows: document.querySelectorAll('#rows>li').length, bar: document.querySelector('main').className }; })()"
    p.dark(False); time.sleep(4)
    for name, change in (("0-as-it-is", "1"), ("1-list-stays", QUIET), ("2-held", HOLD), ("3-header-fixed", FIXED)):
        for w in ("beach mo", "crystal", "beech"):
            p.go("?zip=98103#powday"); p.js(LOG); p.js(change); p.tap("#search"); time.sleep(2); a = p.js(see); p.keys(w); time.sleep(2); b = p.js(see); p.say("MOVES", name, w, "| tapped", json.dumps(a), "| typed", json.dumps(b)); p.say("LOG", name, w, json.dumps(p.js("scrolls")))
        p.look(name, False)
def w_fingers(p):
    """Does the search box stay when a visitor taps the phone's own keys, so the keyboard never leaves (#311)? Also with the fix of Dec 26 taken out"""
    see = "(() => { const r = document.querySelector('#search').getBoundingClientRect(), v = visualViewport; return { list: Math.round(scrollY), seenFrom: Math.round(v.offsetTop), seen: Math.round(v.height), page: document.documentElement.scrollHeight, boxSeenAt: Math.round(r.top - v.offsetTop), typed: document.querySelector('#search').value, rows: document.querySelectorAll('#rows>li').length }; })()"
    kind = p.keys; p.dark(False); time.sleep(4)
    def one(name, w):
        p.tap("#search"); time.sleep(2); a = p.js(see); kind(w); time.sleep(1.5); b = p.js(see); p.say("FINGERS", name, w, "| tapped", json.dumps(a), "| typed", json.dumps(b)); p.say("LOG", name, w, json.dumps([x for x in p.js("scrolls") if x[1] not in ("keydown",)]))
    for name, change in (("live", "1"), ("without-the-fix", "document.head.insertAdjacentHTML('beforeend', '<style>body{min-height:0!important}</style>')")):
        for n, w in enumerate(("beach mo", "crystal", "alpental night", "zz", "beech", "crystal")):
            p.go("?zip=98103#powday"); p.js(LOG); p.js(change); one(name, w)
            if n < 2: p.look(name + "-" + str(n + 1), False)
            if n == 1: # puts the keyboard away and taps the box again, twice
                for again in ("back-1", "back-2"): p.js("document.activeElement.blur()"); time.sleep(2); p.say("AWAY", name, json.dumps(p.js(see))); p.js("(document.querySelector('#search').value = '', document.querySelector('#search').dispatchEvent(new Event('input', { bubbles: true })))"); one(name + "-" + again, w)
def w_rest(p):
    """w_found without the five fresh searches, for a slow Mac: the search box stays in view (#311), Show all resorts brings no keyboard (#309), the bars tip stands above the bars (#310)"""
    import moves
    see = "(() => { const r = document.querySelector('#search').getBoundingClientRect(), v = visualViewport; return { list: Math.round(scrollY), seenFrom: Math.round(v.offsetTop), seen: Math.round(v.height), page: document.documentElement.scrollHeight, boxSeenAt: [Math.round(r.top - v.offsetTop), Math.round(r.bottom - v.offsetTop)], typed: document.querySelector('#search').value, rows: document.querySelectorAll('#rows>li').length, focus: document.activeElement.id || document.activeElement.tagName }; })()"
    def words(tag, w, away=True):
        p.tap("#search"); time.sleep(2); a = p.js(see); p.keys(w); time.sleep(1.5); p.say("BOX", tag, w, "| tapped", a, "| typed", p.js(see)); p.look(f"box-{tag}", False); time.sleep(3); p.say("BOX", tag, w, "| later", p.js(see))
        if away: p.js("document.activeElement.blur()"); time.sleep(2); p.say("BOX", tag, w, "| away", p.js(see)); p.look(f"box-{tag}-away", False)
    clear = "(() => { const e = document.querySelector('#search'); e.value = ''; e.dispatchEvent(new Event('input', { bubbles: true })); e.blur(); })()"
    p.dark(True); time.sleep(5); p.fresh(True); p.go("?zip=30301#powday"); time.sleep(3); moves.tour(3)(p); p.js("scrollTo(0, 0)"); words("first-after-tour", "beach moutain", False); p.js(clear); time.sleep(1); words("second-same-visit", "beech", False); p.js(clear); time.sleep(1); words("third-same-visit", "crystal")
    p.dark(False); time.sleep(5); p.js("localStorage.setItem('powday.v1.toured', '1')")
    p.go("?zip=98103&pass=snow#powday"); p.tap("#onlyHeadlines"); time.sleep(1.5); p.look("all-before", False); p.tap("#clear"); time.sleep(2.5); p.say("ALL", "after Show all resorts", p.js(see)); p.look("all-after", False)
    p.js("localStorage.removeItem('powday.v1.tips')"); p.go("?zip=98103#powday"); p.js("Object.keys(localStorage)"); p.say("kept", p.js("JSON.stringify(Object.keys(localStorage))"))
    for n in range(5): moves.resort(nth=n, swipe=0, close="x")(p)
HOOK = """(() => { window.glog = []; const make = HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext = function (kind, o) { const g = make.call(this, kind, kind === 'webgl' && window.keepit ? { ...o, preserveDrawingBuffer: true } : o); if (kind === 'webgl') { window.gg = g; window.gc = this; if (!g) glog.push('no webgl'); else { const d = g.getExtension('WEBGL_debug_renderer_info'); glog.push(d ? g.getParameter(d.UNMASKED_RENDERER_WEBGL) : 'renderer unknown', 'largest texture ' + g.getParameter(g.MAX_TEXTURE_SIZE)); const link = g.linkProgram.bind(g), pic = g.texImage2D.bind(g), arr = g.drawArrays.bind(g); window.draws = 0;
 g.linkProgram = p => { link(p); if (!g.getProgramParameter(p, g.LINK_STATUS)) glog.push('link failed ' + g.getProgramInfoLog(p)); }; g.texImage2D = (...a) => { pic(...a); const e = g.getError(); if (e) glog.push('texture error ' + e); };
 g.drawArrays = (...a) => { arr(...a); draws++; if (draws > 400 && draws % 50 > 1) return; const w = Math.min(g.drawingBufferWidth, 300), h = Math.min(g.drawingBufferHeight, 300), small = !!g.getParameter(g.FRAMEBUFFER_BINDING), b = new Uint8Array(w * h * 4); g.readPixels(0, 0, w, h, g.RGBA, g.UNSIGNED_BYTE, b); let n = 0; for (let i = 0; i < b.length; i += 4) if (b[i] || b[i + 1]) n++; (small ? window.inField ??= [] : window.onScreen ??= []).push(n); const e = g.getError(); if (e && glog.length < 12) glog.push('draw error ' + e); }; } } return g; }; })()"""
FALL = "(() => { const b = document.querySelector('.fell'), c = window.gc, s = c && getComputedStyle(c); return { says: b?.innerText.replace(/\\s+/g, ' '), label: b?.getAttribute('aria-label'), draws: window.draws, field: (window.inField ?? []).slice(-3), screen: (window.onScreen ?? []).slice(-3), size: c && [c.width, c.height, c.clientWidth, c.clientHeight], seen: s && [s.visibility, s.opacity, s.display, s.transform, s.mixBlendMode], log: window.glog, less: matchMedia('(prefers-reduced-motion:reduce)').matches }; })()"
def w_fall(p):
    """Does the last 24 hours of snow show on the map (#316) on a phone, also as a still? Missoula's Android showed none on Dec 27"""
    p.dark(True); time.sleep(4)
    for name, keep in (("as-it-is", False), ("kept-buffer", True)):
        p.go("?zip=59801#powday"); p.js(HOOK); p.js("window.keepit = " + str(keep).lower()); p.tap("#ways [data-to=map]")
        for n in range(4): time.sleep(2); p.say("FALL", name, n, json.dumps(p.js(FALL))); p.look(f"{name}-{n}", False)
        p.js("document.querySelector('.fell')?.scrollIntoView({ block: 'center' })"); time.sleep(1); p.tap(".fell"); time.sleep(.6); p.say("FALL", name, "tapped", json.dumps(p.js(FALL))); p.look(name + "-tapped", False); time.sleep(12); p.say("FALL", name, "later", json.dumps(p.js(FALL))); p.look(name + "-later", False)
def w_blackout(p):
    """With Ikon Base in the holiday week: how does a blacked out day without snow look, in the list and in the popup?"""
    from moves import resort
    for dark in (True, False):
        p.dark(dark); time.sleep(4); p.go("?zip=84101&pass=ikon-base#powday"); p.look("list")
        for n in ("Snowbird", "Steamboat", "Big Sky"):
            p.js("(() => { const e = document.querySelector('#search'); e.value = %s; e.dispatchEvent(new Event('input', { bubbles: true })); })()" % json.dumps(n)); time.sleep(1.5); resort(n, swipe=1)(p)
            p.say("OFF", n, json.dumps(p.js("[...document.querySelectorAll('#rows>li:first-child .spot')].map(e => [e.className, e.innerText.trim(), getComputedStyle(e.querySelector('b') ?? e).color, getComputedStyle(e.querySelector('b') ?? e).opacity, e.title || e.closest('[title]')?.title || ''])"))[:900])
PLAIN = """(() => { const c = document.createElement('canvas'); c.width = c.height = 120; c.id = 'plain'; c.style.cssText = 'position:fixed;left:40px;top:%dpx;width:120px;height:120px;z-index:99999;%s'; document.body.append(c); const g = c.getContext('webgl', { alpha: %s, antialias: false, depth: false }); g.clearColor(1, 0, 0, 1); g.clear(g.COLOR_BUFFER_BIT); const b = new Uint8Array(4); g.readPixels(5, 5, 1, 1, g.RGBA, g.UNSIGNED_BYTE, b); return [...b]; })()"""
def w_plain(p):
    """Is a plain red WebGL square seen on this device at all? If not, a WebGL picture that is missing is the device's doing, not the page's (Dec 27)"""
    p.go("?zip=59801#powday"); p.say("PLAIN with alpha", p.js(PLAIN % (300, "", "true")), "without", p.js(PLAIN % (450, "", "false"))); p.js("(() => { const c = document.createElement('canvas'); c.width = c.height = 120; c.style.cssText = 'position:fixed;left:220px;top:300px;z-index:99999'; document.body.append(c); const x = c.getContext('2d'); x.fillStyle = 'lime'; x.fillRect(0, 0, 120, 120); })()"); time.sleep(2); p.look("plain-squares", False); time.sleep(3); p.look("plain-squares-later", False)
    p.js(HOOK); p.tap("#ways [data-to=map]"); time.sleep(6); p.look("map-with-squares", False)
    p.js("(() => { const c = document.querySelector('.board canvas'); const d = document.createElement('canvas'); d.width = c.width; d.height = c.height; d.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;z-index:50;pointer-events:none'; c.parentElement.append(d); d.getContext('2d').drawImage(c, 0, 0); })()"); time.sleep(1); p.look("copied-to-a-flat-canvas", False)
def w_clock(p):
    """the clock's bar 2, 5 and 15 seconds after the tour closes, with the line at the top edge and without it (#286)"""
    p.dark(False); time.sleep(6)
    for line in (True, False, True):
        p.fresh(True); p.go("?zip=98103#powday"); time.sleep(2.5); w = ("line" if line else "asitis")
        if line: p.js("(() => { document.head.insertAdjacentHTML('beforeend', '<style>#tourTop{position:fixed;top:0;left:0;right:0;height:6px;z-index:71;pointer-events:none;background:color-mix(in srgb,#03121e 85%,var(--bg))}</style>'); const t = document.createElement('div'); t.id = 'tourTop'; document.body.append(t); })()"); time.sleep(1.5)
        p.look(f"clock-{w}-during", False); p.tap("#tour .end"); p.js("document.querySelector('#tourTop')?.remove()"); t = time.time()
        for s in (2, 5, 15): time.sleep(max(0, s - (time.time() - t))); a = time.time() - t; p.look(f"clock-{w}-after-{s}", False); p.say("clock", w, "picture asked at", round(a, 1), "had at", round(time.time() - t, 1), "seconds after closing, tour gone:", p.js("!document.querySelector('#tour') || !document.querySelector('#tour').offsetHeight"))
        p.js("localStorage.setItem('powday.v1.toured', '1')")
# The same walk every night on one iPhone, beside the ten (Dec 25, 2026): shows when Safari starts to draw something differently. Don't change its steps; a new part of the page goes at the end
MEASURE = """(() => { const out = {}, W = innerWidth, H = innerHeight; for (const q of %s) { const e = [...document.querySelectorAll(q)].find(e => { const r = e.getBoundingClientRect(); return r.width && r.height; }); if (!e) { out[q] = null; continue; } const r = e.getBoundingClientRect(), s = getComputedStyle(e); out[q] = [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height), s.fontSize, s.color, s.backgroundColor]; } out.window = [W, H, document.documentElement.scrollWidth, Math.round(scrollY)]; return out; })()"""
PARTS = ["header.top", "#skier", "#ways", "#search", "#all", "#region", "#pass", "#date", "#days", "#rows>li", "#rows>li .name", "#rows>li .star", "#rows>li .snow", "#feedback"]
def same_look(p, what, *more, top=True):
    if top: p.js("scrollTo(0, 0)"); time.sleep(.6)
    p.say("SAME", what, json.dumps(p.js(MEASURE % json.dumps(PARTS + list(more))))); p.look("same-" + what, False)
def same_tour(p):
    p.go("#powday"); time.sleep(3)
    for i in range(1, 8): same_look(p, f"tour-{i}", "#tour .words", "#tour .next", "#tour .prev", "#tour .end", "#tourBelow", top=False); r = p.rect("#tour .next"); p.press(r[0] + r[2] / 2, r[1] + r[3] / 2); time.sleep(1.6)
    same_look(p, "after-the-tour", "#tour", "#tourBelow")
def same_kinds(p):
    for k in ("powday", "bluebird", "groomerday", "greatday"): p.go("#" + k); same_look(p, k)
    p.go("#powday"); p.down(); time.sleep(1); same_look(p, "list-lower", top=False)
def same_popup(p):
    for k in ("powday", "bluebird", "groomerday"): p.go("#" + k); p.tap('li[data-id="crystal-mountain-wa"] .snow'); time.sleep(1); same_look(p, k + "-popup", "#popup", "#popup .x", "#popup .scr", "#hint", top=False); p.over("#popup .scr", -230, at=.75) if p.rect("#popup .scr") else None; same_look(p, k + "-popup-hours", "#popup", "#popup .scr", top=False); p.tap("#popup .x")
def same_region(p): p.go("#powday"); p.tap("#region"); time.sleep(3); same_look(p, "regions"); p.go("#powday"); p.tap("#ways [data-to=map]"); time.sleep(3); same_look(p, "map", ".board", ".daypick", "#world")
def same_menus(p):
    p.go("#powday"); p.tap("#skier"); same_look(p, "picker", "#skiers"); p.tap("#skiers .gear"); same_look(p, "settings", "#skiers", "#skiers .fold", "#skiers [data-tips=On]"); p.tap("#skier"); p.tap("#pass"); same_look(p, "passes", "#passes"); p.tap("#pass")
def same_tip(p): p.go("#powday"); p.hold("#rows>li .snow", 1); same_look(p, "tip", "[role=tooltip]", ".tip", top=False)
def same_feedback(p): p.go("#powday"); p.tap("#feedback"); time.sleep(2); same_look(p, "feedback", "#tell", "#tellText", top=False); p.tap("#tellText"); time.sleep(2.5); same_look(p, "feedback-keyboard", "#tell", "#tellText", top=False); p.tap("#tell .x"); time.sleep(1.2); same_look(p, "feedback-closed", "#tell", top=False)
def same_dark(p): p.dark(True); time.sleep(5); p.go("#powday"); same_look(p, "dark-list"); p.tap('li[data-id="crystal-mountain-wa"] .snow'); time.sleep(1); same_look(p, "dark-popup", "#popup", "#hint", top=False); p.tap("#popup .x"); p.js("scrollTo(0, document.body.scrollHeight)"); time.sleep(1.5); same_look(p, "dark-page-end", top=False)
def same_days(p):
    """the hours' arrows, two days on (#298)"""
    p.dark(False); time.sleep(5); p.go("#powday"); p.tap('li[data-id="crystal-mountain-wa"] .snow'); time.sleep(1.5)
    for n in (1, 2): p.tap("#popup .arr.r"); time.sleep(.8); same_look(p, f"arrow-{n}", "#popup", "#popup .arr.r", "#popup .sure", "#popup .blow", "#popup .heat", top=False)
def w_missed(p):
    """Seattle, Dec 29, Android: from a friend's link a tap on a resort opened nothing, and with Headlines on a tap on Map switched Headlines off. What does the page get?"""
    log = "(() => { window.got = []; for (const k of ['pointerdown', 'pointerup', 'pointercancel', 'click']) addEventListener(k, e => got.push([k, Math.round(e.clientX), Math.round(e.clientY), (e.target.id || e.target.className?.baseVal || e.target.className || e.target.tagName) + '']), true); })()"
    see = "(() => { const g = window.got; window.got = []; return { got: g, on: [...document.querySelectorAll('#ways [aria-pressed=true], .chips [aria-pressed=true]')].map(e => e.innerText.replace(/\\s+/g, ' ')), popup: !!document.querySelector('#popup[open]'), at: location.search, y: Math.round(scrollY), high: innerHeight, seen: [visualViewport.height, visualViewport.offsetTop, visualViewport.scale] }; })()"
    def do(what, sel): r = p.rect(sel); p.tap(sel); time.sleep(1); p.say("MISSED", what, "| there", [round(v) for v in r[:4]] if r else r, "|", json.dumps(p.js(see), ensure_ascii=False))
    for n, link in enumerate(("?pass=epic#powday", "?pass=epic#powday", "#powday", "?pass=epic#greatday")):
        if n == 1: # as Seattle did: a popup, the list scrolled, then the link
            p.go(""); p.down(); p.js("scrollTo(0, 0)"); p.tap("#rows>li .snow", 2); p.tap("#popup .x")
        p.go(link); p.js(log); do(f"{n} resort", 'li[data-id="stevens-pass-wa"] .snow'); p.look(f"missed-{n}-resort", False); p.close(); p.js(see)
        do(f"{n} headlines", "#onlyHeadlines"); p.js("(() => { const e = document.querySelector('#sort'); e.value = 'pow'; e.dispatchEvent(new Event('change', { bubbles: true })); })()"); time.sleep(1.5)
        do(f"{n} reach", "[data-reach='600']"); do(f"{n} map", "#ways [data-to=map]"); time.sleep(3); p.look(f"missed-{n}-map", False); do(f"{n} map again", "#ways [data-to=map]"); do(f"{n} list", "#ways [data-to=list]"); p.look(f"missed-{n}-list", False)
CHECKS = {
 "missed": dict(dark=True, at=(47.66, -122.34), country="US", steps=[w_missed]),
 "same": dict(dark=False, first=True, at=(47.66, -122.34), country="US", steps=[same_tour, same_kinds, same_popup, same_region, same_menus, same_tip, same_feedback, same_dark, same_days]),
 "blackout": dict(dark=True, steps=[w_blackout]), "plain": dict(dark=True, steps=[w_plain]), "fall": dict(dark=True, steps=[w_fall]), "rest": dict(dark=False, steps=[w_rest]), "fingers": dict(dark=False, steps=[w_fingers]), "moves": dict(dark=False, steps=[w_moves]), "found": dict(dark=False, steps=[w_found]), "glance": dict(dark=False, steps=[w_search, w_clock]), "live": dict(dark=False, steps=[w_tour, w_live]), "why": dict(steps=[w_feedback]), "last": dict(dark=False, steps=[w_tour, w_top]), "strip": dict(dark=False, steps=[w_strip]), "below": dict(dark=False, steps=[w_below]),
}
