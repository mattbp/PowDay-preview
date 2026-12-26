"""Tonight's six new people: where they live, what they ski on, who they are and what they came for. All made up, all drawn at random.
A place isn't drawn again for 8 rounds. slug: name, latitude, longitude, clock, what they'd type to search, country"""
PLACES = {k: v.split("|") for k, v in (l.split("=") for l in """
calgary=Calgary, AB|51.05|-114.07|America/Edmonton|alberta|CA
edmonton=Edmonton, AB|53.55|-113.49|America/Edmonton|alberta|CA
lethbridge=Lethbridge, AB|49.69|-112.84|America/Edmonton|alberta|CA
vancouver=Vancouver, BC|49.26|-123.11|America/Vancouver|british|CA
kelowna=Kelowna, BC|49.89|-119.50|America/Vancouver|british|CA
princegeorge=Prince George, BC|53.92|-122.75|America/Vancouver|british|CA
victoria=Victoria, BC|48.43|-123.37|America/Vancouver|british|CA
winnipeg=Winnipeg, MB|49.90|-97.14|America/Winnipeg|manitoba|CA
regina=Regina, SK|50.45|-104.61|America/Regina|saskatchewan|CA
toronto=Toronto, ON|43.65|-79.38|America/Toronto|ontario|CA
ottawa=Ottawa, ON|45.42|-75.70|America/Toronto|quebec|CA
sudbury=Sudbury, ON|46.49|-81.01|America/Toronto|ontario|CA
thunderbay=Thunder Bay, ON|48.38|-89.25|America/Thunder_Bay|ontario|CA
montreal=Montreal, QC|45.50|-73.57|America/Toronto|quebec|CA
quebec=Quebec City, QC|46.81|-71.21|America/Toronto|quebec|CA
halifax=Halifax, NS|44.65|-63.58|America/Halifax|nova|CA
moncton=Moncton, NB|46.09|-64.77|America/Moncton|new brunswick|CA
stjohns=St. John's, NL|47.56|-52.71|America/St_Johns|newfoundland|CA
whitehorse=Whitehorse, YT|60.72|-135.06|America/Whitehorse|yukon|CA
anchorage=Anchorage, AK|61.22|-149.90|America/Anchorage|alaska|US
juneau=Juneau, AK|58.30|-134.42|America/Juneau|alaska|US
spokane=Spokane, WA|47.66|-117.43|America/Los_Angeles|washington|US
bellingham=Bellingham, WA|48.75|-122.48|America/Los_Angeles|washington|US
yakima=Yakima, WA|46.60|-120.51|America/Los_Angeles|washington|US
bend=Bend, OR|44.06|-121.31|America/Los_Angeles|oregon|US
medford=Medford, OR|42.33|-122.87|America/Los_Angeles|oregon|US
boise=Boise, ID|43.62|-116.20|America/Boise|idaho|US
sacramento=Sacramento, CA|38.58|-121.49|America/Los_Angeles|california|US
sanfrancisco=San Francisco, CA|37.77|-122.42|America/Los_Angeles|california|US
losangeles=Los Angeles, CA|34.05|-118.24|America/Los_Angeles|california|US
sandiego=San Diego, CA|32.72|-117.16|America/Los_Angeles|california|US
fresno=Fresno, CA|36.74|-119.79|America/Los_Angeles|california|US
reno=Reno, NV|39.53|-119.81|America/Los_Angeles|nevada|US
lasvegas=Las Vegas, NV|36.17|-115.14|America/Los_Angeles|utah|US
saltlake=Salt Lake City, UT|40.76|-111.89|America/Denver|utah|US
stgeorge=St. George, UT|37.10|-113.57|America/Denver|utah|US
phoenix=Phoenix, AZ|33.45|-112.07|America/Phoenix|arizona|US
flagstaff=Flagstaff, AZ|35.20|-111.65|America/Phoenix|arizona|US
albuquerque=Albuquerque, NM|35.08|-106.65|America/Denver|new mexico|US
elpaso=El Paso, TX|31.76|-106.49|America/Denver|new mexico|US
dallas=Dallas, TX|32.78|-96.80|America/Chicago|colorado|US
houston=Houston, TX|29.76|-95.37|America/Chicago|colorado|US
bozeman=Bozeman, MT|45.68|-111.04|America/Denver|montana|US
missoula=Missoula, MT|46.87|-113.99|America/Denver|montana|US
billings=Billings, MT|45.78|-108.50|America/Denver|montana|US
jackson=Jackson, WY|43.48|-110.76|America/Denver|wyoming|US
casper=Casper, WY|42.85|-106.33|America/Denver|wyoming|US
grandjunction=Grand Junction, CO|39.06|-108.55|America/Denver|colorado|US
coloradosprings=Colorado Springs, CO|38.83|-104.82|America/Denver|colorado|US
durango=Durango, CO|37.28|-107.88|America/Denver|colorado|US
rapidcity=Rapid City, SD|44.08|-103.23|America/Denver|south dakota|US
fargo=Fargo, ND|46.88|-96.79|America/Chicago|north dakota|US
omaha=Omaha, NE|41.26|-95.93|America/Chicago|iowa|US
kansascity=Kansas City, MO|39.10|-94.58|America/Chicago|missouri|US
stlouis=St. Louis, MO|38.63|-90.20|America/Chicago|missouri|US
minneapolis=Minneapolis, MN|44.98|-93.27|America/Chicago|minnesota|US
duluth=Duluth, MN|46.79|-92.10|America/Chicago|minnesota|US
madison=Madison, WI|43.07|-89.40|America/Chicago|wisconsin|US
chicago=Chicago, IL|41.88|-87.63|America/Chicago|wisconsin|US
marquette=Marquette, MI|46.54|-87.40|America/Detroit|michigan|US
grandrapids=Grand Rapids, MI|42.96|-85.67|America/Detroit|michigan|US
detroit=Detroit, MI|42.33|-83.05|America/Detroit|michigan|US
cleveland=Cleveland, OH|41.50|-81.69|America/New_York|ohio|US
indianapolis=Indianapolis, IN|39.77|-86.16|America/Indiana/Indianapolis|indiana|US
nashville=Nashville, TN|36.16|-86.78|America/Chicago|tennessee|US
atlanta=Atlanta, GA|33.75|-84.39|America/New_York|north carolina|US
charlotte=Charlotte, NC|35.23|-80.84|America/New_York|north carolina|US
miami=Miami, FL|25.76|-80.19|America/New_York|colorado|US
pittsburgh=Pittsburgh, PA|40.44|-80.00|America/New_York|pennsylvania|US
philadelphia=Philadelphia, PA|39.95|-75.17|America/New_York|pennsylvania|US
washingtondc=Washington, DC|38.91|-77.04|America/New_York|virginia|US
newyork=New York, NY|40.71|-74.01|America/New_York|new york|US
buffalo=Buffalo, NY|42.89|-78.88|America/New_York|new york|US
albany=Albany, NY|42.65|-73.76|America/New_York|new york|US
hartford=Hartford, CT|41.76|-72.69|America/New_York|connecticut|US
burlington=Burlington, VT|44.48|-73.21|America/New_York|vermont|US
concord=Concord, NH|43.21|-71.54|America/New_York|new hampshire|US
portlandmaine=Portland, ME|43.66|-70.26|America/New_York|maine|US
bangor=Bangor, ME|44.80|-68.77|America/New_York|maine|US
""".strip().splitlines())}
PASSES = [None] * 6 + ["ikon", "ikon", "ikon-base", "epic", "epic", "epic-local", "indy", "indy", "indy-base", "snow", "power", "collective", "alliance", "freedom"]
WHO = ["a beginner on a snowboard", "a retired couple, both in their 70s", "a parent of two under 8", "a teenager who races", "a college student without a car", "an expert who skis trees", "a nurse with only weekdays off", "a photographer after clear views",
       "a skier back after a knee injury", "a group of friends, one of them on their first day", "a snowboarder who skips icy days", "a couple planning a week away", "someone who skis alone before work", "a grandparent taking the kids", "a new arrival who has never seen a ski area"]
DECIDING = ["whether Saturday is worth getting up at 5 for", "which of two hills to take the kids to", "whether to book a hotel for next week tonight", "whether to call in sick tomorrow", "where a group of six can all have fun", "whether to go today or wait for a better day", "which day off to swap at work", "whether the drive is worth it for one day",
            "where to go on a day with sun and no wind", "whether there's enough snow yet to go at all", "which region to fly to in two weeks", "whether a friend's tip about a hill is right", "where the lifts will still run in this wind", "how to use the last days of a pass before a blackout"]
PATIENCE = ["gives up after one screen that makes no sense", "reads everything twice", "taps first and reads later", "has two minutes in a lift line", "is half watching TV", "is on a lunch break and gets interrupted", "wants one answer and leaves", "enjoys poking at every button"]
BELIEF = ["believes that more inches always means a better day", "thinks a forecast past two days is a guess", "trusts only what the resort itself says", "thinks % open is about how crowded it is", "believes that wind only matters on the summit", "reads any snowflake as snowing now", "thinks of snow in centimeters", "expects every app to want an account",
          "always checks three sources", "thinks that rain at the base means rain everywhere", "believes that Sunday is always empty", "takes gray for closed"]
TWISTS = ["comes in midweek with only Saturday in mind", "compares two resorts back and forth", "changes their mind about the kind of day halfway", "opens a friend's link", "comes back later as if it were the next morning", "puts the phone away in the middle and returns", "turns the phone sideways", "misspells a resort", "searches for a place we don't have", "taps things that aren't buttons",
          "skips the tour at once", "leaves the tour in the middle", "is on a slow connection", "taps imprecisely, with gloves on or one hand", "stars two places and looks at only those", "wants other units", "looks for help at the bottom of the page", "starts to write Feedback and thinks better of it", "pulls down to refresh, again and again", "taps twice because nothing seemed to happen", "plays with the map and gets lost in it", "looks for hills nobody has heard of", "looks for the pass and what it covers"]
def draw(rnd, past, regulars):
    """six new people, at least one in Canada, in places not used in the last 8 rounds. And for all ten: who they are, what they're deciding, how patient, what they believe, and two twists, none given twice in a night"""
    used = {p for r in past[-8:] for p in r}; free = [k for k in PLACES if k not in used]; ca = [k for k in free if PLACES[k][5] == "CA"]
    a = [rnd.choice(ca)]; a += rnd.sample([k for k in free if k not in a], 5); rnd.shuffle(a); out = {}
    for k in a: name, lat, lon, zone, find, country = PLACES[k]; out[k] = {"place": name, "at": [float(lat), float(lon)], "zone": zone, "find": find, "country": country, "pass": rnd.choice(PASSES), "dark": rnd.random() < .5}
    ten = regulars + a; tw = rnd.sample(TWISTS, 20); de = rnd.sample(DECIDING, 10); be = rnd.sample(BELIEF, 10); wh = rnd.sample(WHO, 6)
    seeds = {n: {"who": wh[i - len(regulars)] if i >= len(regulars) else "the regular", "deciding": de[i], "patience": rnd.choice(PATIENCE), "believes": be[i], "twists": tw[2 * i:2 * i + 2]} for i, n in enumerate(ten)}
    return out, seeds
