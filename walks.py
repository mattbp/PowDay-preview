"""What each visitor does today. Change this file for each round: another phone, view and path every day. A step that fails doesn't stop the next one."""
ROW = "#rows>li"
def names(p, what="first resorts"): p.say(what, "#rows>li .who", 700)
# ---- Seattle powder chaser
def s_list(p): p.go("?zip=98103#powday"); names(p); p.look("list"); p.down(1); p.look("list-lower"); p.js("scrollTo(0,0)")
def s_filters(p): p.over("#show", -220) if p.p.locator("#show").count() else None; p.look("filters-swiped"); p.tap("#onlyHeadlines"); names(p, "headlines"); p.look("headlines"); p.tap("#all")
def s_sort(p): p.p.locator("#sort").select_option(index=2); p.wait(); names(p, "sorted"); p.look("sorted"); p.p.locator("#sort").select_option(index=0)
def s_popup(p): p.tap('li[data-id="crystal-mountain-wa"] .snow'); p.say("crystal", "#popup", 1500); p.look("popup")
def s_hours(p): p.over("#popup .scr", -260); p.look("hours-swiped"); p.over("#popup .scr", -260); p.look("hours-swiped-more")
def s_popup_down(p): p.down(1); p.look("popup-lower"); p.back(); print("SAY", p.name, "after Back", p.js("[location.href, !!document.querySelector('#popup[open]')]")); p.look("after-back")
def s_hold(p): p.go("?zip=98103#powday"); p.hold(ROW + " .snow", 0); p.look("held-a-day", False); p.lift(); p.look("held-then-lifted", False)
def s_map(p): p.go("?zip=98103#powday"); p.tap("#ways [data-to=map]"); p.look("map"); p.pinch(".board"); p.look("map-pinched"); p.over(".board", 120, 60); p.look("map-dragged")
def s_map_pick(p): p.tap('.areas [data-region="@central-cascades"]'); p.say("picked", "#picked"); p.look("map-picked"); p.tap(".daypick [data-day='1']"); p.look("map-saturday")
# ---- Boston parent, first visit, location refused
def b_first(p): p.go("", wait=2500); p.look("first-visit"); names(p)
def b_tour(p):
    for i in range(9):
        if not p.p.locator("#tour .next").count() or not p.p.locator("#tour .next").is_visible(): break
        p.say(f"tour {i+1}", "#tour"); p.look(f"tour-{i+1}"); p.tap("#tour .next", True)
def b_views(p): p.go("?zip=02139#bluebird"); names(p); p.look("bluebird"); p.persona("great"); names(p); p.look("greatday"); p.down(1); p.look("greatday-lower")
def b_picker(p): p.tap("#skier"); p.look("picker"); p.p.keyboard.press("Escape")
def b_popup(p): p.go("?zip=02139#bluebird"); p.tap(ROW + " .snow", n=1); p.say("popup", "#popup", 1200); p.look("popup"); p.over("#popup .scr", -240); p.look("popup-swiped"); p.tap("#popup .x"); p.look("closed")
def b_search(p): p.tap("#search"); p.p.locator("#search").fill("vermont"); p.wait(); names(p, "vermont"); p.look("search-vermont")
def b_region(p): p.go("?zip=02139#bluebird"); p.tap("#region"); names(p, "regions"); p.look("regions"); p.tap(ROW + " .snow"); p.look("inside-a-region")
# ---- Denver Ikon holder
def d_list(p): p.go("?zip=80202&pass=ikon#groomerday"); names(p); p.look("groomer"); p.down(1); p.look("groomer-lower")
def d_popup(p): p.go("?zip=80202&pass=ikon#groomerday"); p.tap(ROW + " .snow", n=1); p.say("popup", "#popup", 1200); p.look("popup"); p.turn(); p.look("popup-turned"); p.turn()
def d_turn(p): p.go("?zip=80202&pass=ikon#groomerday"); p.turn(); p.look("list-turned"); p.tap("#ways [data-to=map]"); p.look("map-turned"); p.turn(); p.look("map-upright")
def d_pass(p): p.go("?zip=80202&pass=ikon#groomerday"); p.tap("#pass"); p.look("pass-list"); p.tap("[data-pass=epic]"); p.look("pass-two"); p.p.keyboard.press("Escape"); names(p, "two passes")
def d_map(p): p.go("?zip=80202&pass=ikon&region=map#groomerday"); p.look("map"); p.tap("[data-zoom='1.6'], [data-zoom]"); p.look("map-closer")
# ---- Portland, a slow connection
def p_slow(p): p.go("?zip=97201#powday", rows=False, wait=1500); p.look("slow-1.5s", False); p.wait(2000); p.look("slow-3.5s", False); p.p.wait_for_function("document.querySelector('#rows .name')", timeout=90000); print("SAY", p.name, "ms on the page when the rows came", p.js("Math.round(performance.now())")); p.look("slow-ready")
def p_region(p): p.tap("#region"); p.wait(3500); p.look("regions"); p.tap('li[data-id="@oregon-cascades"] .snow'); names(p, "oregon cascades"); p.look("oregon-cascades")
def p_popup(p): p.tap('li[data-id="mt-hood-meadows-or"] .snow'); p.wait(2500); p.say("meadows", "#popup", 1500); p.look("popup"); p.down(1); p.look("popup-lower"); p.tap("#popup .x")
def p_fav(p): p.back(); p.look("back-to-regions"); p.back(); p.look("back-again")
# ---- New person: a family near Minneapolis, first visit, location allowed, the smallest phone
def n_first(p): p.go("", wait=2500); p.look("first-visit"); names(p); p.say("tour", "#tour"); p.tap("#tour .end", True); p.look("tour-left")
def n_small(p): p.over("#show", -200) if p.p.locator("#show").count() else None; p.tap("#onlySmall"); names(p, "small hills"); p.look("small-hills"); p.tap(ROW + " .snow"); p.say("popup", "#popup", 1000); p.look("small-hill-popup"); p.tap("#popup .x")
def n_groom(p): p.go("#groomerday"); names(p); p.look("groomer"); p.persona("great"); p.look("greatday")
def n_map(p): p.tap("#ways [data-to=map]"); p.look("map"); p.tap('.areas [data-region="@twin-cities"]'); p.say("picked", "#picked"); p.look("map-picked")
def n_feedback(p):
    p.go("#powday"); p.tap("#feedback", True); p.look("feedback"); p.tap("#tellText"); v = p.p.viewport_size; p.p.set_viewport_size({"width": v["width"], "height": 330}); p.look("feedback-over-a-keyboard"); p.p.set_viewport_size(v); p.tap("#tell .x")
def n_help(p): p.js("scrollTo(0, document.body.scrollHeight)"); p.wait(600); p.look("page-end")
WALKS = {
 "seattle": dict(size=(412, 915), scheme="dark", steps=[s_list, s_filters, s_sort, s_popup, s_hours, s_popup_down, s_hold, s_map, s_map_pick]),
 "boston": dict(engine="webkit", size=(375, 667), scheme="light", zone="America/New_York", first=True, denied=True, near=(42.36, -71.06), steps=[b_first, b_tour, b_views, b_picker, b_popup, b_search, b_region]),
 "denver": dict(engine="webkit", size=(430, 932), scheme="dark", zone="America/Denver", steps=[d_list, d_popup, d_turn, d_pass, d_map]),
 "portland": dict(size=(360, 740), scheme="light", slow=(300, 1600), steps=[p_slow, p_region, p_popup, p_fav]),
 "new": dict(size=(320, 640), scheme="dark", zone="America/Chicago", first=True, at=(44.98, -93.27), steps=[n_first, n_small, n_groom, n_map, n_feedback, n_help]),
}
