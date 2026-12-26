"""Who has which device today: two on an iPhone, two on an Android, one at a desktop, drawn anew each run. DRAW="iphone:boston,new android:seattle,denver desktop:portland" sets it by hand, for a test."""
import json, os, random
if os.environ.get("DRAW"): d = {k: v.split(",") for k, v in (x.split(":") for x in os.environ["DRAW"].split())}
else: a = ["seattle", "boston", "denver", "portland", "new"]; random.SystemRandom().shuffle(a); d = {"iphone": a[:2], "android": a[2:4], "desktop": a[4:]}
json.dump(d, open("who.json", "w")); print("; ".join(f"{k}: {', '.join(v)}" for k, v in d.items()))
