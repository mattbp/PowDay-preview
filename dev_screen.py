"""A phone-sized screen in a desktop browser, for a visitor whose phone didn't start. It isn't a phone: say so in the report."""
import time
from dev_desktop import Desktop
class Screen(Desktop):
    kind, touch, how = "screen", True, dict(viewport={"width": 402, "height": 760}, is_mobile=True, has_touch=True, device_scale_factor=2)
    def about(s): return "a phone-sized screen, not a phone, Chromium " + s.b.version + ", 402 wide"
    def fresh(s, first): super().fresh(first); s.t = s.c.new_cdp_session(s.p)
    def finger(s, kind, *xy): s.t.send("Input.dispatchTouchEvent", {"type": kind, "touchPoints": [{"x": x, "y": y, "id": i} for i, (x, y) in enumerate(xy)]})
    def press(s, x, y): s.p.touchscreen.tap(x, y)
    def drag(s, x0, y0, x1, y1): s.finger("touchStart", (x0, y0)); [(s.finger("touchMove", (x0 + (x1 - x0) * i / 12, y0 + (y1 - y0) * i / 12)), time.sleep(.016)) for i in range(1, 13)]; s.finger("touchEnd"); time.sleep(.8)
    def held(s, x, y): s.finger("touchStart", (x, y)); time.sleep(.9); s.finger("touchEnd")
    def pinch(s, x, y): s.t.send("Input.synthesizePinchGesture", {"x": x, "y": y, "scaleFactor": 2.2, "gestureSourceType": "touch"}); time.sleep(1)
    def turn(s, on): s.p.set_viewport_size({"width": 760, "height": 402} if on else {"width": 402, "height": 760}); time.sleep(.6)
    def back(s): s.p.go_back() if s.js("history.state && history.length > 2") else s.tap("#popup .x"); time.sleep(.8)
make = Screen
