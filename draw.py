"""Who is who tonight. Four regulars and six new people (people.py): four on an iPhone (and beside them the fixed walk, "same", on a fifth, see checks.py), four on an Android, two at a desktop, all drawn anew each run.
draw.py drawn.json: draws the night. Writes who.json (the devices), people.json (the new people), seeds.json (what each story starts from) and the places used, in drawn.json.
DRAW="iphone:boston screen:calgary" draw.py: sets the devices by hand and keeps the people. draw.py --check: does stories.py have a story for everyone drawn?"""
import json, os, random, sys
import people
rnd, REGULARS = random.SystemRandom(), ["seattle", "boston", "denver", "portland"]
if "--check" in sys.argv:
    import stories; ten = [n for v in json.load(open("who.json")).values() for n in v]; gone = [n for n in ten if n not in stories.STORIES and n != "same"]
    if gone: sys.exit("no story yet for " + ", ".join(gone))
    sys.exit()
if os.environ.get("DRAW"): d = {k: v.split(",") for k, v in (x.split(":") for x in os.environ["DRAW"].split())}
else:
    kept = sys.argv[1]; past = json.load(open(kept)) if os.path.exists(kept) else []
    new, seeds = people.draw(rnd, past, REGULARS); json.dump(new, open("people.json", "w"), indent=1); json.dump(seeds, open("seeds.json", "w"), indent=1)
    a = REGULARS + list(new); rnd.shuffle(a); d = {"iphone": a[:4] + ["same"], "android": a[4:8], "desktop": a[8:]}; json.dump(past + [list(new)], open(kept, "w"))
json.dump(d, open("who.json", "w")); print("; ".join(f"{k}: {', '.join(v)}" for k, v in d.items()))
if not os.environ.get("DRAW"):
    for n, s in seeds.items(): v = new.get(n, {}); print(f"\n{n} ({next(k for k in d if n in d[k])}){': ' + v['place'] + ', ' + (v['pass'] or 'no pass') + (', dark' if v['dark'] else ', light') if v else ''}\n  {s['who']}; deciding {s['deciding']}; {s['patience']}; {s['believes']}\n  twists: {'; '.join(s['twists'])}")
