window.powdayTour = (() => {
const CSS = "@font-face{font-family:\"Tour\";src:url(fonts/caveat-tour.woff2) format(\"woff2\");font-weight:700;font-display:swap}\n#tour{position:fixed;inset:0;z-index:70;color:#fff;--dim:#03121ed9;-webkit-user-select:none;user-select:none;pointer-events:none}\n#tour :is(button,.shade,.guard){pointer-events:auto}\n.art2{position:absolute;inset:0;width:100%;height:100%;stroke:none}\n#tour .shade{fill:var(--dim);pointer-events:fill!important}#tour .guard{fill:transparent;pointer-events:fill!important}\n#tourBelow{position:absolute;left:0;right:0;z-index:70;background:#03121ed9;pointer-events:none;animation:dim .55s ease-out both} \n.edge{stroke:#ffffff59;stroke-width:1.5}\n#tour .line,#tour .head{stroke:#fff;stroke-width:3.4}\n#tour .ring{stroke:var(--star);stroke-width:2.8}\n:is(#tour .line,#tour .head,#tour .ring){stroke-dasharray:1;animation:pen .42s .16s ease-out both}#tour .head{animation-duration:.16s;animation-delay:.54s}#tour .ring{animation-duration:.5s;animation-delay:.3s}\n@keyframes pen{from{stroke-dashoffset:1;opacity:0}12%{opacity:1}to{stroke-dashoffset:0}}\n.words{position:absolute;isolation:isolate;width:min(360px,calc(100vw - 36px));animation:words .3s .08s ease-out both}\n.words::before{content:\"\";position:absolute;z-index:-1;inset:-4px -10px;border-radius:22px;background:#03121ec7;box-shadow:0 0 14px 7px #03121ec7} \n.words h2{font:700 34px/1 \"Tour\",\"DM Sans\",sans-serif;letter-spacing:0;text-wrap:balance}\n.words p{margin-top:8px;font-size:17px;line-height:24px;color:#eaf4fb;text-wrap:pretty}\n@keyframes words{from{opacity:0;transform:translateY(6px)}}\n.turning :is(.words,.line,.head,.ring){animation:none!important;opacity:0}\n#tour .nav{position:absolute;display:flex;align-items:center;gap:14px;width:min(360px,calc(100vw - 36px))}\n#tour .nav button{height:46px;min-width:92px;padding:0 20px;border-radius:23px;font-size:16px;font-weight:700}\n#tour .prev{background:#0d2a3d;box-shadow:inset 0 0 0 1.5px #a9c3d4}#tour .prev:disabled{visibility:hidden}\n#tour .next{background:#fff;color:#08283f}\n#tour .count{flex:none;margin:auto;padding:3px 10px;border-radius:12px;background:#03121ec7;box-shadow:0 0 8px 4px #03121ec7;text-align:center;font-size:14px;font-weight:600;color:#cfe0ec;white-space:nowrap}\n#tour .end{position:absolute;top:10px;right:10px;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;background:#0d2a3d;box-shadow:inset 0 0 0 1.5px #a9c3d4}\n#tour .end svg{stroke-width:1.9}\n#tour button:focus{outline:0}#tour.keys button:focus{outline:3px solid #ffc935;outline-offset:3px}\n@media(hover:hover){#tour .next:hover{background:#dcebf5}#tour :is(.prev,.end):hover{background:#1c4159}}\n@media(max-width:699px){#tour .nav{left:18px;right:18px;bottom:16px;width:auto}#tour .nav button{height:48px;min-width:104px}.words h2{font-size:32px}.words p{font-size:16.5px;line-height:23px}}\n\n.coming .art2{animation:dim .55s ease-out both}.coming :is(.nav,.end){animation:dim .4s .35s ease-out both}.touring:has(.coming) #skiers{animation:dim .4s .2s ease-out both}\n.coming .words{animation-delay:.4s}#tour.coming .line{animation-delay:.55s}#tour.coming .head{animation-delay:.93s}\n@keyframes dim{from{opacity:0}}\n@media(prefers-reduced-motion:reduce){:is(#tour .line,#tour .head,#tour .ring),.words{animation:none!important}}\n#popup[open]:not(:modal){z-index:50}\n[data-tight] #skiers button>span:not(.n,.glyph){display:none} \n@media(max-width:339px) and (max-height:600px){.words h2{font-size:28px}.words p{font-size:15.5px;line-height:21px}} \n[data-tight=\"2\"] #skiers button{padding-block:3px}:is([data-tight=\"2\"],[data-tight=\"3\"]) #skiers button .n{display:none}\n:is([data-tight=\"2\"],[data-tight=\"3\"]) #skiers button>b{grid-row:1/4}[data-tight=\"3\"] #skiers button{height:40px;padding-block:0}[data-tight=\"3\"] #skiers .glyph{transform:scale(.72);margin-block:-12px} \n\n#tourDemo{list-style:none;margin:0 0 12px;padding:0}#tourDemo .row{border-bottom:1px solid var(--ln)}\n@media(max-width:599px){.all #tourDemo{overflow:hidden;margin:0 -16px 12px;padding-left:16px}.all #tourDemo .row{width:calc(var(--wide) + 16px);padding-right:16px}.all #tourDemo .who{width:calc(100vw - 32px)}}\n#tour .tline{display:flex;align-items:flex-start;gap:9px;margin-top:6px;font-size:15px;line-height:20px}#tour .tline:first-child{margin-top:0}#tour .tline b{color:#fff}\n#tour .tfoot{display:block;margin-top:6px;font-size:13.5px;line-height:18px;color:#b8d4e6}\n#tour .tico{flex:none;position:relative;display:inline-block;width:32px;height:26px;margin-top:1px;--ridge:25px;--u:.38px;--peak:#479fd6;--c2:#58b4ec;--groom:#4d8dc2;--cap:#f6fcff;--caps:#d0e8f6;--sun:#ffc935;--hot:#ffab80;--ln:rgba(255,255,255,.32);--here:#58b4ec;--g1:38%;--g2:22%}\n#tour .tico .ridge{height:25px}#tour .tico .spots{grid-template-columns:1fr}#tour .tico .spot{border-bottom-width:1.5px}#tour .tico .under,#tour .tico .tile b{display:none}\n@media(max-height:600px){#tour[data-stop=mountains] .words h2{font-size:24px}#tour[data-stop=mountains] .words p{margin-top:3px}#tour .tline{gap:7px;margin-top:3px;font-size:12.5px;line-height:15.5px}#tour .tfoot{margin-top:3px;font-size:11.5px;line-height:14px}#tour .tico{width:26px;height:20px;--ridge:19px;--u:.3px}#tour .tico .ridge{height:19px}}\n\n.tprog{position:fixed;height:2.5px;border-radius:999px;background:rgba(255,155,107,.28);overflow:hidden;pointer-events:none;z-index:2}\n.tprog i{display:block;height:100%;background:var(--star);transform-origin:0 50%;animation:tprog 3s linear forwards}\n@keyframes tprog{from{transform:scaleX(0)}to{transform:scaleX(1)}}";

const $ = id => document.getElementById(id);
const still = matchMedia('(prefers-reduced-motion:reduce)');
const box = (l, t, r, b) => ({ l, t, r, b });
const edge = () => document.documentElement.clientWidth - 16, inView = e => e.getBoundingClientRect().right <= edge() + 1; // a week can go on past the right edge (#468)
const rect = e => { const r = e.getBoundingClientRect(); return box(r.left, r.top, e.closest('#rows,#tourDemo') ? Math.min(r.right, Math.max(r.left, edge())) : r.right, r.bottom); };
const around = list => { const r = list.filter(e => e?.getClientRects().length).map(rect); return r.length ? box(Math.min(...r.map(a => a.l)), Math.min(...r.map(a => a.t)), Math.max(...r.map(a => a.r)), Math.max(...r.map(a => a.b))) : null; };
const whole = r => box(Math.min(...r.map(a => a.l)), Math.min(...r.map(a => a.t)), Math.max(...r.map(a => a.r)), Math.max(...r.map(a => a.b)));
const grow = (r, by) => box(r.l - by, r.t - by, r.r + by, r.b + by);
const keep = (v, lo, hi) => Math.max(lo, Math.min(v, Math.max(lo, hi)));
const small = () => document.documentElement.clientWidth < 700, wide = () => matchMedia('(min-width:900px)').matches; // wide: the filters stand in the top bar, as in app.css
const parts = li => [li.querySelector('.who'), li.querySelector('.snow')];
const each = (view, pow, blue, groom, great) => ({ pow, blue, groom, great })[view] ?? pow;
const tap = () => matchMedia('(hover:none)').matches;
const SWAP_MS = 3000;
let harsh = null, showMap = false; // harsh: wind/cold resort; showMap: active state in Step 6 Region <-> Map swap
const STOPS = [
  { name: 'personas', sides: ['right', 'below'], ready: app => app.menu(true), done: app => app.menu(false), live: '#skiers', pad: 0, tight: 3,
    title: () => "What's your kind of day?",
    text: () => "RipLaps AI reads resort pages, NOAA, Environment Canada, Avalanche Centers and more all for you to determine when there's the freshest snow, smoothest runs or all three at once. Switch any time from the name at the top left.",
    lit: [() => [$('skiers')]] },
  { name: 'nearest', sides: ['right', 'below', 'above'], row: app => app.order()[0],
    title: app => app.located() || app.looking() ? 'Closest to you, first' : app.view() === 'pow' ? 'Best Pow Days, first' : 'Best days, first',
    text: (app, li) => {
      if (!app.located() && app.looking()) return 'Your drive times are on their way. The resorts closest to you come first.';
      if (!app.located()) return 'Share your location, and the resorts closest to you come first.';
      const drive = li.querySelector('.drive').firstChild.textContent, share = li.querySelector('.open:not(.lifts)'), open = share?.offsetWidth ? share.textContent.match(/^\d+%/)?.[0] : null, runs = app.view() === 'groom';
      if (!small() || !/^\d+:\d\d$/.test(drive) || !(open || runs)) return `Every resort shows your own drive time and ${runs ? 'its groomed runs' : 'how much of it is open'}.`;
      return `${drive} is your drive in hours and minutes, and ${open ? `${open} is how much of the resort is open` : 'the other number is how many runs are groomed'}.`;
    },
    lit: [3, 2, 1].map(n => (app, li) => [...li.parentNode.children].slice(0, n).flatMap(r => small() ? parts(r) : [r.querySelector('.star'), r.querySelector('.who h2 .name'), r.querySelector('.facts')])),
    ring: (app, li) => { const r = around([...li.querySelectorAll('.drive,.open,.runs')]); return small() ? box(r.l + 1, r.t + 8, r.r - 3, r.b - 8) : box(r.l, r.t + 6, r.r, r.b); } },
  { name: 'mountains', sides: ['below', 'above'], ready: app => app.demoRow(true), done: app => app.demoRow(false), pad: 4,
    title: app => each(app.view(), 'Taller mountain, more snow', 'More sun, better day', 'Taller mountain, firmer snow', 'The best days stand out'),
    html: app => {
      const ic = app.icons(), u = app.inches() ? 'inches' : 'cm';
      return each(app.view(),
        `<span class="tline">${ic.pow}<span><b>Pow Day</b> — fresh snow (${u} on top). A snowcap marks a pow day, and two snow emoji mean epic.</span></span>`,
        `<span class="tline">${ic.blue}<span><b>Bluebird Day</b> — bright sun and light wind. 6h is sunny hours from 9 to 4, and % is cloud cover.</span></span>`,
        `<span class="tline">${ic.groom}<span><b>Groomer Day</b> — cold, dry, freshly groomed firm snow (fast corduroy). The number is firm hours from 9 to 4.</span></span>`,
        `<span class="tline">${ic.pow}<span><b>Epic Pow Day</b> — deep fresh snow (${u} on top).</span></span>`
        + `<span class="tline">${ic.groom}<span><b>Great Groomer Day</b> — cold, dry, freshly groomed firm snow (corduroy).</span></span>`
        + `<span class="tline">${ic.blue}<span><b>Bluebird Day</b> — bright sun &amp; light wind (6h = sun).</span></span>`
        + `<span class="tfoot">Other days stay low and gray.</span>`);
    },
    lit: [() => $('tourDemo')?.firstElementChild ? parts($('tourDemo').firstElementChild) : []] },
  { name: 'wind', sides: ['below', 'above'], ready: app => app.bring(harsh = app.harsh()), done: app => app.bring(null), row: app => app.order().includes(harsh) ? harsh : app.harsh(), // the same resort for as long as it stands there
    title: () => 'RipLaps watches out for you', text: () => 'So you can focus on having a Great Day.',
    lit: [(app, li) => parts(li)],
    ring: (app, li) => { // one around the wind and one around the cold, best on two days that each have only that. A ring stays halfway to any other mark over or under it. On one day, one ring around both. A resort with only one of them has one
      const seen = q => [...li.querySelectorAll(`.under ${q}`)].filter(inView), winds = seen('.sw'), colds = seen('.tp.ice'), one = (a, b) => a.closest('.under>span') === b.closest('.under>span'), others = marks => [...marks[0].closest('.under>span').children].filter(e => !marks.includes(e) && e.offsetHeight);
      const near = ([w, c]) => 8 * one(w, c) + others([w]).length + others([c]).length, pair = winds.flatMap(w => colds.map(c => [w, c])).sort((a, b) => near(a) - near(b))[0] ?? [winds[0] ?? colds[0]];
      if (!pair[0]) return null;
      return (pair.length > 1 && one(...pair) ? [pair] : pair.map(e => [e])).map(marks => {
        const r = grow(whole(marks.map(rect)), 2), mid = e => (rect(e).t + rect(e).b) / 2, at = marks.map(mid), all = (r.t + r.b) / 2; // up and down: how far the ring may go from its middle
        for (const y of others(marks).map(mid)) if (y < at[0]) r.up = Math.min(r.up ?? 99, all - (Math.min(...at) + y) / 2); else r.down = Math.min(r.down ?? 99, (Math.max(...at) + y) / 2 - all);
        r.over = all - Math.min(...at) + 15; // and clear of the number over the line
        return r;
      });
    } },
  { name: 'popup', sides: ['below', 'above'], ready: app => app.popupDemo(), done: app => app.shut(), live: '#popup .hours', pad: 0,
    title: app => `${tap() ? 'Tap' : 'Click'} any ${['blue', 'great'].includes(app.view()) ? 'day' : 'mountain'} for more`,
    text: () => `Snow by the hour for the days ahead, with the temperature, wind and clouds. ${tap() ? 'Swipe' : 'Drag'} the bars to look ahead.`,
    lit: [() => [$('popup')], () => [document.querySelector('#popup .hours') ?? $('popup')], () => [$('popupTitle'), document.querySelector('#popup .grid')?.previousElementSibling]] }, // the last for the smallest phones
  { name: 'regions', sides: ['below'], ready: app => { showMap = false; return app.regions(true); }, done: app => app.regions(false), pad: 0,
    title: () => 'See the big picture',
    text: () => `Region sums up each area in one row, and Map shows them all at once. ${tap() ? 'Tap' : 'Click'} one for its resorts.`,
    lit: [4, 3, 2, 1, 0].map(n => () => [...(wide() ? [] : [document.querySelector('.strip')]), $('days'), ...[...$('rows').children].filter(li => li.matches('.region')).slice(0, n)]),
    more: () => [grow(rect($('ways')), 2), ...(wide() ? [grow(rect($('region')), 4)] : [])],
    ring: () => showMap ? [grow(rect($('ways').lastElementChild), -6)] : [grow(rect($('region')), -9)] },
];
const shaky = seed => { let s = seed * 9301 + 49297; return () => ((s = (s * 9301 + 49297) % 233280) / 233280 - .5) * 2; };
function curve(p) { // a smooth line through points
  let d = `M${p[0].map(n => n.toFixed(1))}`;
  for (let i = 0; i < p.length - 1; i++) {
    const a = p[i - 1] ?? p[i], b = p[i], c = p[i + 1], e = p[i + 2] ?? c;
    d += `C${[b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6, c[0] - (e[0] - b[0]) / 6, c[1] - (e[1] - b[1]) / 6, ...c].map(n => n.toFixed(1))}`;
  }
  return d;
}
function arrow([x1, y1], [x2, y2], bend, seed) {
  const r = shaky(seed), dx = x2 - x1, dy = y2 - y1, long = Math.hypot(dx, dy), mx = (x1 + x2) / 2 - dy * bend, my = (y1 + y2) / 2 + dx * bend, n = 7;
  const p = Array.from({ length: n + 1 }, (_, i) => { const t = i / n, u = 1 - t, w = i % n ? 1.1 : 0; return [u * u * x1 + 2 * u * t * mx + t * t * x2 + r() * w, u * u * y1 + 2 * u * t * my + t * t * y2 + r() * w]; });
  const way = Math.atan2(y2 - my, x2 - mx), wing = Math.min(17, 9 + long * .09), side = (a, l) => { const at = way + Math.PI + a; return [[x2 + Math.cos(at) * l, y2 + Math.sin(at) * l], [x2 + Math.cos(at * .5 + (way + Math.PI) * .5) * l * .45 + r(), y2 + Math.sin(at * .5 + (way + Math.PI) * .5) * l * .45 + r()], [x2, y2]]; };
  return { line: curve(p), head: curve(side(.55, wing)) + curve(side(-.48, wing * .92)) };
}
function ring(b, seed) { // round and a bit further, so its ends pass each other as a pen's do
  const r = shaky(seed), cx = (b.l + b.r) / 2, cy = (b.t + b.b) / 2, rx = (b.r - b.l) / 2 * 1.12 + 7, tall = (b.b - b.t) / 2 * 1.08 + 6, up = Math.min(tall, b.up ?? b.over ?? tall), down = Math.min(tall, b.down ?? tall), full = (x, near) => Math.sign(x) * Math.abs(x) ** (near ? Math.min(.68, 7.5 / near) : 1), n = 14; // up and down stop at a mark close by, and that side is fuller at its corners
  return curve(Array.from({ length: n + 1 }, (_, i) => { const a = -2.2 + i / n * (Math.PI * 2 + .45), k = .97 + i / n * .07 + r() * .012, [side, near] = Math.sin(a) < 0 ? [up, b.up] : [down, b.down]; return [cx + full(Math.cos(a), near) * rx * k, cy + full(Math.sin(a), near) * side * k]; }));
}
const hole = ({ l, t, r, b }, c = 12) => `M${l + c} ${t}H${r - c}q${c} 0 ${c} ${c}V${b - c}q0 ${c} ${-c} ${c}H${l + c}q${-c} 0 ${-c} ${-c}V${t + c}q0 ${-c} ${c} ${-c}z`;
let now = null;
const low = () => innerHeight < 480; // a phone on its side has no room for a lit part and the words
const roomForTour = () => !low();
const touring = () => now != null;
const stopTour = () => now?.stop();
function prepareTour() {
  if (!$('tourLook')) document.head.insertAdjacentHTML('beforeend', `<style id="tourLook">${CSS}</style>`);
  return document.fonts?.load('700 32px Tour');
}
async function startTour(app, onEnd = () => {}) {
  if (now) return;
  const el = document.createElement('div'), below = document.createElement('div'), before = document.activeElement;
  Object.assign(el, { id: 'tour', innerHTML: `<svg class="art2" aria-hidden="true"><path class="shade" fill-rule="evenodd"/><path class="guard"/><path class="edge"/><path class="edge more"/></svg>
<div class="words" aria-live="polite"><h2 id="tourTitle"></h2><p id="tourText"></p></div>
<svg class="art2" aria-hidden="true"><path class="ring" pathLength="1"/><path class="ring" pathLength="1"/><path class="line" pathLength="1"/><path class="head" pathLength="1"/></svg>
<span class="tprog" aria-hidden="true" hidden><i></i></span>
<div class="nav"><button type="button" class="prev">Prev</button><span class="count"></span><button type="button" class="next">Next</button></div>
<button type="button" class="end" aria-label="Close the tour"><svg width="16" height="16" viewBox="0 0 12 12" aria-hidden="true"><path d="M1.500 1.500l9 9M10.500 1.500l-9 9"/></svg></button>` });
  for (const [k, v] of Object.entries({ role: 'dialog', 'aria-modal': 'true', 'aria-labelledby': 'tourTitle', 'aria-describedby': 'tourText' })) el.setAttribute(k, v);
  const q = s => el.querySelector(s), words = q('.words'), nav = q('.nav'), prog = q('.tprog');
  let i = -1, li = null, spot = null, moving = 0, busy = false, quieted = [], due = 0, stands = '', swapTimer = 0, swapBox = null, lastHtml = '';
  now = { el, stop: () => end() };
  scrollTo(0, 0);
  const letters = prepareTour();
  below.id = 'tourBelow'; document.body.append(below, el); under(); el.classList.add('turning', 'coming'); document.body.classList.add('touring');
  function stopSwap() { clearInterval(swapTimer); swapTimer = 0; swapBox = null; prog.hidden = true; }
  function showProg() {
    const target = showMap ? $('ways')?.lastElementChild : $('region');
    if (!target || !app.hasArea()) { prog.hidden = true; return; }
    const r = rect(target);
    Object.assign(prog.style, { left: `${r.l + 6}px`, top: `${r.b - 2}px`, width: `${Math.max(20, r.r - r.l - 12)}px` });
    prog.hidden = false;
    prog.innerHTML = '<i></i>'; // restart the 3-second progress line cleanly
  }
  function swapStep() {
    if (!now || STOPS[i]?.name !== 'regions' || !app.hasArea() || !swapBox) return;
    showMap = !showMap;
    app.tourMap(showMap, swapBox);
    const mark = STOPS[i].ring?.(app, li), rings = [mark ?? []].flat();
    el.querySelectorAll('.ring').forEach((e, k) => e.setAttribute('d', rings[k] ? ring(rings[k], i + 5 + k + +showMap) : ''));
    showProg();
  }
  function under() {
    const top = scrollY + innerHeight, room = document.body.getBoundingClientRect().bottom + scrollY - top;
    Object.assign(below.style, { top: `${top}px`, height: `${Math.max(0, Math.min(innerHeight / 2, room))}px` });
  }
  function only(live) {
    for (const e of quieted) e.inert = false;
    quieted = [];
    const off = e => { if (e !== el && !e.inert && !/^(SCRIPT|STYLE)$/.test(e.tagName)) { e.inert = true; quieted.push(e); } };
    let e = live && document.querySelector(live);
    if (!e) return [...document.body.children].forEach(off);
    for (; e !== document.body; e = e.parentNode) for (const s of e.parentNode.children) if (s !== e) off(s);
  }
  function fit(lit, side, gap, aim, high) {
    const vw = document.documentElement.clientWidth, vh = innerHeight, phone = small(), wide = words.offsetWidth, m = phone ? 18 : 24, foot = phone ? vh - nav.offsetHeight - 22 : vh - 20, x = (aim.l + aim.r) / 2, y = (aim.t + aim.b) / 2;
    if (side === 'below' || side === 'above') {
      const top = side === 'below' ? lit.b + gap : lit.t - gap - high;
      if (side === 'below' ? top + high > foot : top < 14) return null;
      const to = x < vw / 2 ? 1 : -1, left = keep(x + to * (phone ? 60 : 150) - wide / 2, m, vw - m - wide);
      if (top < 62 && left + wide > vw - 66) return null; // under the X
      const from = keep(x + to * (phone ? 62 : 92), left + 16, left + wide - 16), tip = keep(x, lit.l + 14, lit.r - 14);
      return side === 'below' ? { left, top, a: [from, top - 8], b: [tip, lit.b + 8], bend: to * .24 } : { left, top, a: [from, top + high + 8], b: [tip, lit.t - 8], bend: -to * .24 };
    }
    const left = side === 'right' ? lit.r + gap + 34 : lit.l - gap - 34 - wide, top = keep(y - 34, 70, foot - high);
    if (left < m || left + wide > vw - m) return null;
    const ay = top + 24, by = keep(y - 26, lit.t + 16, lit.b - 16);
    return side === 'right' ? { left, top, a: [left - 12, ay], b: [lit.r + 9, by], bend: -.2 } : { left, top, a: [left + wide + 12, ay], b: [lit.l - 9, by], bend: .2 };
  }
  function row(s) {
    li = app.element(s.row(app));
    if (!li) { scrollTo(0, 0); app.paint(); li = app.element(s.row(app)); }
    return li;
  }
  const aimOf = s => { const r = s.ring?.(app, li); return Array.isArray(r) ? r[0] && whole(r) : r; };
  const watch = new MutationObserver(() => { due ||= requestAnimationFrame(() => {
    due = 0;
    if (!now || busy || !STOPS[i]) return;
    if (STOPS[i].row && !row(STOPS[i])) return end();
    fill(); place(true, true);
  }); });
  function place(jump, calm) {
    const s = STOPS[i], phone = small();
    if (!s) return;
    under();
    if (phone) nav.style.cssText = ''; // a window that was wide a moment ago
    if (s.row && !li?.isConnected) li = app.element(s.row(app));
    const high = words.offsetHeight + (phone ? 0 : nav.offsetHeight + 16);
    let at = null, lit = null;
    const seek = () => {
      for (const f of s.lit) for (const gap of phone ? [56, 44, 36] : [84, 56, 40]) for (const side of s.sides) { // all that a stop shows, with less room for the arrow, before less of it
        lit = around(f(app, li)); if (!lit || lit.t < 0) continue;
        lit = grow(lit, s.pad ?? 8); const vw = document.documentElement.clientWidth; lit.l = Math.max(4, lit.l); lit.r = Math.min(vw - 4, lit.r); lit.t = Math.max(4, lit.t);
        if (phone && s.row) for (const n of document.querySelectorAll('#rows .who h2 .name')) { const { t } = rect(n); if (t > lit.b - 26 && t < lit.b + 3) lit.b = t - 3; } // a low row's snow reaches as far as the next resort's name
        if (phone && s.name === 'mountains') for (const n of document.querySelectorAll('#rows .who h2 .name')) { const { t } = rect(n); if (t > lit.b - 26 && t < lit.b + 3) lit.b = t - 3; }
        if (lit.b > innerHeight - (phone ? nav.offsetHeight + 24 : 8)) continue; // out of sight, or under the buttons
        if (at = fit(lit, side, gap, aimOf(s) ?? lit, high)) return true;
      }
    };
    const tighter = n => { if (n) document.body.dataset.tight = n; else delete document.body.dataset.tight; }, found = () => { for (let n = 0; n <= (s.tight ?? 0); n++) { tighter(n); if (seek()) return true; } };
    if (!found() && s.row) { // bring the row to where the words fit
      const bring = top => { const r = around(s.lit[0](app, li)); scrollBy(0, r.t - top); app.paint(); li = app.element(s.row(app)); return seek(); };
      if (!bring(Math.max($('days').getBoundingClientRect().bottom + 12, 62 + high + 60))) bring(Math.max($('days').offsetHeight + 14, 72)); // and clear of the X
    }
    if (!at) { lit = grow(around(s.lit.at(-1)(app, li)), 8); at = { left: 18, top: innerHeight - nav.offsetHeight - 24 - high, a: null }; } // never seen in a test
    watch.takeRecords(); // what this moved itself is no news
    const mark = s.ring?.(app, li), rings = [mark ?? []].flat(), more = s.more?.(app, li).map(r => ({ ...r, t: Math.max(4, r.t), b: Math.min(r.b, r.t < lit.t ? lit.t - 2 : r.b) })) ?? [], stand = JSON.stringify([i, lit, at, mark, more, innerWidth, innerHeight].map(x => x && JSON.stringify(x, (k, v) => typeof v === 'number' ? Math.round(v) : v)));
    if (calm && stand === stands) return;
    stands = stand;
    Object.assign(words.style, { left: `${at.left}px`, top: `${at.top}px` });
    Object.assign(nav.style, phone ? { left: '', top: '' } : { left: `${at.left}px`, top: `${at.top + words.offsetHeight + 16}px` });
    const line = at.a && arrow(at.a, at.b, at.bend, i + 3);
    el.querySelectorAll('.ring').forEach((e, k) => e.setAttribute('d', rings[k] ? ring(rings[k], i + 5 + k) : ''));
    q('.line').setAttribute('d', line?.line ?? ''); q('.head').setAttribute('d', line?.head ?? '');
    if (s.name === 'regions' && app.hasArea()) {
      const d = rect($('days'));
      swapBox = { left: lit.l, width: lit.r - lit.l, top: d.t, height: Math.max(120, lit.b - d.t) };
      app.tourMap(showMap, swapBox);
      showProg();
      if (!swapTimer) swapTimer = setInterval(swapStep, SWAP_MS);
    }
    cancelAnimationFrame(moving);
    const from = spot, start = performance.now(), full = `M0 0H${innerWidth}V${innerHeight}H0z`;
    const show = r => { spot = r; const h = hole(r), m = r === lit ? more.map(b => hole(b)).join('') : ''; q('.shade').setAttribute('d', full + h + m); q('.edge').setAttribute('d', h); q('.more').setAttribute('d', m); q('.guard').setAttribute('d', s.live ? '' : h + m); }; // the other lit parts once the light has come to rest
    if (jump || !from || still.matches) return show(lit);
    const step = t => { const k = Math.min(1, (t - start) / 260), e = 1 - (1 - k) ** 3; show(k < 1 ? Object.fromEntries(Object.keys(lit).map(a => [a, from[a] + (lit[a] - from[a]) * e])) : lit); if (k < 1) moving = requestAnimationFrame(step); };
    moving = requestAnimationFrame(step);
  }
  async function go(to) {
    if (busy || !STOPS[to]) return;
    busy = true;
    const back = to < i, s = STOPS[to];
    stopSwap();
    el.classList.add('turning');
    if (i >= 0) { el.classList.remove('coming'); await STOPS[i].done?.(app); app.moveOn(); }
    i = to; li = null; lastHtml = '';
    await s.ready?.(app);
    if (!now) return;
    if (s.row && !row(s)) { busy = false; return end(); } // the list is empty now
    fill();
    only(s.live);
    place();
    void el.offsetWidth; el.classList.remove('turning'); // the arrow is drawn again
    q(back && i ? '.prev' : '.next').focus({ preventScroll: true });
    busy = false;
  }
  function fill() {
    const s = STOPS[i], title = s.title(app);
    if (q('h2').textContent !== title) q('h2').textContent = title;
    if (s.html) { const h = s.html(app, li); if (h !== lastHtml) { q('p').innerHTML = lastHtml = h; } }
    else { const t = s.text(app, li); if (lastHtml || q('p').textContent !== t) { q('p').textContent = t; lastHtml = ''; } }
    q('.count').textContent = `${i + 1} of ${STOPS.length}`;
    q('.prev').disabled = i === 0; q('.next').textContent = i === STOPS.length - 1 ? 'Done' : 'Next';
    el.dataset.stop = s.name;
  }
  async function end(done = false) { // done: they came to its last stop and pressed Done
    if (!now) return;
    now = null;
    stopSwap();
    watch.disconnect(); cancelAnimationFrame(due); cancelAnimationFrame(moving);
    for (const [k, f] of Object.entries(on)) (k === 'resize' ? window : document).removeEventListener(k, f, true);
    for (const e of quieted) e.inert = false;
    el.remove(); below.remove(); document.body.classList.remove('touring'); delete document.body.dataset.tight;
    await STOPS[i]?.done?.(app); app.moveOn();
    scrollTo(0, 0); app.paint();
    (before?.isConnected && before !== document.body ? before : $('skier')).focus({ preventScroll: true });
    onEnd(done);
  }
  const free = e => e.target.closest?.('#popup .scr');
  const on = {
    pointerdown: () => el.classList.remove('keys'),
    keydown: e => {
      el.classList.add('keys'); // the ring around a button is only for who uses the keyboard
      if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); return end(); }
      if (free(e)) return;
      if (e.key === 'ArrowRight' && i < STOPS.length - 1) go(i + 1); else if (e.key === 'ArrowLeft') go(i - 1); else if (!['PageDown', 'PageUp', 'Home', 'End', 'ArrowUp', 'ArrowDown'].includes(e.key)) return;
      e.preventDefault(); e.stopPropagation();
    },
    wheel: e => { if (!free(e) || Math.abs(e.deltaY) > Math.abs(e.deltaX)) e.preventDefault(); },
    touchmove: e => { if (!free(e)) e.preventDefault(); },
    scroll: under,
    resize: () => { if (low()) return end(); under(); if (!busy) place(true); },
    click: e => { // a view picked at the first stop shows behind the menu, which stays open
      if (STOPS[i]?.name === 'popup' && e.target.closest('#popup') && !e.target.closest('.hours')) return e.stopPropagation(); // it would close
      const b = STOPS[i]?.live === '#skiers' && e.target.closest('#skiers button');
      if (!b) return;
      e.stopPropagation(); e.preventDefault();
      if (b.dataset.view) { app.setView(b.dataset.view); place(true); }
    },
  };
  for (const [k, f] of Object.entries(on)) (k === 'resize' ? window : document).addEventListener(k, f, { capture: true, passive: false });
  el.addEventListener('click', e => {
    e.stopPropagation(); // the menu closes on a click outside it
    if (e.target.closest('.end')) end(); else if (e.target.closest('.prev')) go(i - 1); else if (e.target.closest('.next')) i === STOPS.length - 1 ? end(true) : go(i + 1);
  });
  await Promise.race([letters, new Promise(r => setTimeout(r, 800))]).catch(() => {}); // the words are measured in their own letters
  if (now) await go(0);
  for (const id of ['rows', 'skiers', 'popupBody']) if (now) watch.observe($(id), { childList: true, subtree: true });
}
return { startTour, stopTour, touring, roomForTour, prepareTour };
})();
