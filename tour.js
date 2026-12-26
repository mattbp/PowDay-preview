window.powdayTour = (() => {
const CSS = "@font-face{font-family:\"Tour\";src:url(fonts/caveat-tour.woff2) format(\"woff2\");font-weight:700;font-display:swap}\n#tour{position:fixed;inset:0;z-index:70;color:#fff;--dim:#03121ed9;-webkit-user-select:none;user-select:none;pointer-events:none}\n#tour :is(button,.shade,.guard){pointer-events:auto}\n.art2{position:absolute;inset:0;width:100%;height:100%;stroke:none}\n.shade{fill:var(--dim);pointer-events:fill!important}.guard{fill:transparent;pointer-events:fill!important}\n#tourBelow{position:absolute;left:0;right:0;z-index:70;background:#03121ed9;pointer-events:none;animation:dim .55s ease-out both} \n.edge{stroke:#ffffff59;stroke-width:1.5}\n#tour .line,#tour .head{stroke:#fff;stroke-width:3.4}\n#tour .ring{stroke:var(--star);stroke-width:2.8}\n:is(#tour .line,#tour .head,#tour .ring){stroke-dasharray:1;animation:pen .42s .16s ease-out both}#tour .head{animation-duration:.16s;animation-delay:.54s}#tour .ring{animation-duration:.5s;animation-delay:.3s}\n@keyframes pen{from{stroke-dashoffset:1;opacity:0}12%{opacity:1}to{stroke-dashoffset:0}}\n.words{position:absolute;isolation:isolate;width:min(360px,calc(100vw - 36px));animation:words .3s .08s ease-out both}\n.words::before{content:\"\";position:absolute;z-index:-1;inset:-4px -10px;border-radius:22px;background:#03121ec7;box-shadow:0 0 14px 7px #03121ec7} \n.words h2{font:700 34px/1 \"Tour\",\"DM Sans\",sans-serif;letter-spacing:0;text-wrap:balance}\n.words p{margin-top:8px;font-size:17px;line-height:24px;color:#eaf4fb;text-wrap:pretty}\n@keyframes words{from{opacity:0;transform:translateY(6px)}}\n.turning :is(.words,.line,.head,.ring){animation:none!important;opacity:0}\n#tour .nav{position:absolute;display:flex;align-items:center;gap:14px;width:min(360px,calc(100vw - 36px))}\n#tour .nav button{height:46px;min-width:92px;padding:0 20px;border-radius:23px;font-size:16px;font-weight:700}\n#tour .prev{background:#0d2a3d;box-shadow:inset 0 0 0 1.5px #a9c3d4}#tour .prev:disabled{visibility:hidden}\n#tour .next{background:#fff;color:#08283f}\n#tour .count{flex:none;margin:auto;padding:3px 10px;border-radius:12px;background:#03121ec7;box-shadow:0 0 8px 4px #03121ec7;text-align:center;font-size:14px;font-weight:600;color:#cfe0ec;white-space:nowrap}\n#tour .end{position:absolute;top:10px;right:10px;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;background:#0d2a3d;box-shadow:inset 0 0 0 1.5px #a9c3d4}\n#tour .end svg{stroke-width:1.9}\n#tour button:focus{outline:0}#tour.keys button:focus{outline:3px solid #ffc935;outline-offset:3px}\n@media(hover:hover){#tour .next:hover{background:#dcebf5}#tour :is(.prev,.end):hover{background:#1c4159}}\n@media(max-width:699px){#tour .nav{left:18px;right:18px;bottom:16px;width:auto}#tour .nav button{height:48px;min-width:104px}.words h2{font-size:32px}.words p{font-size:16.5px;line-height:23px}}\n\n.coming .art2{animation:dim .55s ease-out both}.coming :is(.nav,.end){animation:dim .4s .35s ease-out both}.touring:has(.coming) #skiers{animation:dim .4s .2s ease-out both}\n.coming .words{animation-delay:.4s}#tour.coming .line{animation-delay:.55s}#tour.coming .head{animation-delay:.93s}\n@keyframes dim{from{opacity:0}}\n@media(prefers-reduced-motion:reduce){:is(#tour .line,#tour .head,#tour .ring),.words{animation:none!important}}\n#popup[open]:not(:modal){z-index:50}\n@media(max-width:399px) and (max-height:700px){.touring #skiers button>span:not(.n,.glyph){display:none}} \n@media(max-width:339px) and (max-height:600px){.words h2{font-size:28px}.words p{font-size:15.5px;line-height:21px}} \n@media(max-width:399px) and (max-height:600px){.touring #skiers button{padding-block:4px}.touring #skiers button .n{display:none}}";

const $ = id => document.getElementById(id);
const still = matchMedia('(prefers-reduced-motion:reduce)');
const box = (l, t, r, b) => ({ l, t, r, b });
const rect = e => { const r = e.getBoundingClientRect(); return box(r.left, r.top, r.right, r.bottom); };
const around = list => { const r = list.filter(e => e?.getClientRects().length).map(rect); return r.length ? box(Math.min(...r.map(a => a.l)), Math.min(...r.map(a => a.t)), Math.max(...r.map(a => a.r)), Math.max(...r.map(a => a.b))) : null; };
const grow = (r, by) => box(r.l - by, r.t - by, r.r + by, r.b + by);
const keep = (v, lo, hi) => Math.max(lo, Math.min(v, Math.max(lo, hi)));
const small = () => document.documentElement.clientWidth < 700;
const parts = li => [li.querySelector('.who'), li.querySelector('.snow')];
const each = (view, pow, blue, groom, great) => ({ pow, blue, groom, great })[view] ?? pow;
const tap = () => matchMedia('(hover:none)').matches;
const STOPS = [
  { name: 'personas', sides: ['right', 'below'], ready: app => app.menu(true), done: app => app.menu(false), live: '#skiers', pad: 0,
    title: () => "What's your kind of day?",
    text: () => 'Fresh snow, sun, smooth runs, or only the best of all three. Switch any time from the name at the top left.',
    lit: [() => [$('skiers')]] },
  { name: 'nearest', sides: ['right', 'below', 'above'], row: app => app.order()[0],
    title: app => app.located() || app.looking() ? 'Closest to you, first' : app.view() === 'pow' ? 'Best pow days, first' : 'Best days, first',
    text: (app, li) => {
      if (!app.located() && app.looking()) return 'Your drive times are on their way. The resorts closest to you come first.';
      if (!app.located()) return 'Share your location, and the resorts closest to you come first.';
      const drive = li.querySelector('.drive').firstChild.textContent, share = li.querySelector('.open:not(.lifts)'), open = share?.offsetWidth ? share.textContent.match(/^\d+%/)?.[0] : null, runs = app.view() === 'groom';
      if (!small() || !/^\d+:\d\d$/.test(drive) || !(open || runs)) return `Every resort shows your own drive time and ${runs ? 'its groomed runs' : 'how much of it is open'}.`;
      return `${drive} is your drive in hours and minutes, and ${open ? `${open} is how much of the resort is open` : 'the other number is how many runs are groomed'}.`;
    },
    lit: [3, 2, 1].map(n => (app, li) => [...li.parentNode.children].slice(0, n).flatMap(r => small() ? parts(r) : [r.querySelector('.star'), r.querySelector('.who h2 .name'), r.querySelector('.facts')])),
    ring: (app, li) => { const r = around([...li.querySelectorAll('.drive,.open,.runs')]); return small() ? box(r.l + 1, r.t + 8, r.r - 3, r.b - 8) : box(r.l, r.t + 6, r.r, r.b); } },
  { name: 'mountains', sides: ['above', 'below'], row: app => app.example(),
    title: app => each(app.view(), 'Taller mountain, more snow', 'More sun, better day', 'Taller mountain, firmer snow', 'The best days stand out'),
    text: app => each(app.view(), `The number is ${app.inches() ? 'inches' : 'cm'}. A snowcap marks a pow day, and so does a snow emoji by the name. Two mean epic.`, '3h means 3 sunny hours from 9 to 4, and a % is how much cloud there is. Rays mark a bluebird day.', 'The number is how many hours from 9 to 4 stay cold and dry. A bright trail marks a groomer day.', `A white peak is an epic pow day, with its ${app.inches() ? 'inches' : 'cm'}. A sun is a bluebird day on new snow, and a trail is a great groomer day. The other days are low and gray.`),
    lit: [(app, li) => parts(li)],
    ring: (app, li) => {
      const every = [...li.querySelectorAll('.spot b:not(.none,.plain b)')], hours = every.filter(x => x.textContent.includes('h')), all = app.view() !== 'pow' && hours.length ? hours : every, b = all.find(x => x.matches('.hot')) ?? all.toSorted((x, y) => parseFloat(y.textContent) - parseFloat(x.textContent))[0];
      if (!b) return null;
      const n = b.querySelector('.d'), r = rect(n ?? b), c = (r.l + r.r) / 2, blue = app.view() === 'blue', half = app.view() === 'great' && small() ? 16 : n ? Math.max(25, (r.r - r.l) / 2 + 12) : 25; // a sun is over its number, a mountain is under it
      return box(c - half, blue ? r.t - 34 : r.t, c + half, blue ? r.b : r.b + 24);
    } },
  { name: 'wind', sides: ['below', 'above'], row: app => app.windy(),
    title: () => 'Watch for the wind', text: app => `A number under a mountain is wind in ${app.wind()} that could close chairlifts. Wavy lines mean fog, and stripes mean we don't know.`,
    lit: [(app, li) => parts(li)], ring: (app, li) => { const f = li.querySelector('.under .sw'); return f && grow(rect(f), 2); } },
  { name: 'popup', sides: ['below', 'above'], ready: app => app.popup(app.example()), done: app => app.shut(), live: '#popup .hours', pad: 0,
    title: app => `${tap() ? 'Tap' : 'Click'} any ${['blue', 'great'].includes(app.view()) ? 'day' : 'mountain'} for more`,
    text: app => app.view() === 'pow' ? `Snow by the hour for all 8 days, with the temperature. ${tap() ? 'Swipe' : 'Drag'} the bars to look ahead.` : 'All 8 days, with the numbers behind each one.',
    lit: [() => [$('popup')], () => [document.querySelector('#popup .hours') ?? $('popup')], () => [$('popupTitle'), document.querySelector('#popup .grid')?.previousElementSibling]] }, // the last for the smallest phones
  { name: 'star', sides: ['below', 'above'], ready: app => app.star(true), done: app => app.star(false), row: app => app.starred(),
    title: () => 'Star your favorites',
    text: app => app.view() === 'pow' ? 'They move to the top, each with a short report on the best day to go.' : 'They move to the top of the list, and stay there on this device.',
    lit: [(app, li) => [li]], ring: (app, li) => grow(rect(li.querySelector('.star svg')), 5) },
  { name: 'pass', sides: ['below'], ready: () => { scrollTo(0, 0); const s = document.querySelector('.chips'), p = $('pass'); s.scrollLeft = p.offsetLeft + p.offsetWidth + 60 - s.clientWidth; }, done: () => { document.querySelector('.chips').scrollLeft = 0; }, pad: 3,
    title: () => 'Have a season pass?',
    text: app => `Pick it to see only its resorts. Days it doesn't work turn gray. Headlines shows just the ${each(app.view(), 'pow', 'bluebird', 'groomer', 'best')} days coming.`,
    lit: [() => small() ? [document.querySelector('.strip')] : [$('onlyHeadlines'), $('pass')]], ring: () => { const r = rect($('pass')); return box(r.l + 7, r.t + 7, r.r - 7, r.b - 7); } },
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
  const r = shaky(seed), cx = (b.l + b.r) / 2, cy = (b.t + b.b) / 2, rx = (b.r - b.l) / 2 * 1.12 + 7, ry = (b.b - b.t) / 2 * 1.08 + 6, n = 14;
  return curve(Array.from({ length: n + 1 }, (_, i) => { const a = -2.2 + i / n * (Math.PI * 2 + .45), k = .97 + i / n * .07 + r() * .012; return [cx + Math.cos(a) * rx * k, cy + Math.sin(a) * ry * k]; }));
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
  Object.assign(el, { id: 'tour', innerHTML: `<svg class="art2" aria-hidden="true"><path class="shade" fill-rule="evenodd"/><path class="guard"/><path class="edge"/></svg>
<div class="words" aria-live="polite"><h2 id="tourTitle"></h2><p id="tourText"></p></div>
<svg class="art2" aria-hidden="true"><path class="ring" pathLength="1"/><path class="line" pathLength="1"/><path class="head" pathLength="1"/></svg>
<div class="nav"><button type="button" class="prev">Prev</button><span class="count"></span><button type="button" class="next">Next</button></div>
<button type="button" class="end" aria-label="Close the tour"><svg width="16" height="16" viewBox="0 0 12 12" aria-hidden="true"><path d="M1.500 1.500l9 9M10.500 1.500l-9 9"/></svg></button>` });
  for (const [k, v] of Object.entries({ role: 'dialog', 'aria-modal': 'true', 'aria-labelledby': 'tourTitle', 'aria-describedby': 'tourText' })) el.setAttribute(k, v);
  const q = s => el.querySelector(s), words = q('.words'), nav = q('.nav');
  let i = -1, li = null, spot = null, moving = 0, busy = false, quieted = [], due = 0, stands = '';
  now = { el, stop: end };
  scrollTo(0, 0);
  const letters = prepareTour();
  below.id = 'tourBelow'; document.body.append(below, el); under(); el.classList.add('turning', 'coming'); document.body.classList.add('touring');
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
    const vw = document.documentElement.clientWidth, vh = innerHeight, phone = small(), wide = words.offsetWidth, m = phone ? 18 : 24, foot = phone ? vh - nav.offsetHeight - 18 : vh - 20, x = (aim.l + aim.r) / 2, y = (aim.t + aim.b) / 2;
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
      for (const gap of phone ? [56, 44, 36] : [84, 56]) for (const f of s.lit) for (const side of s.sides) {
        lit = around(f(app, li)); if (!lit || lit.t < 0) continue;
        lit = grow(lit, s.pad ?? 8); const vw = document.documentElement.clientWidth; lit.l = Math.max(4, lit.l); lit.r = Math.min(vw - 4, lit.r); lit.t = Math.max(4, lit.t);
        if (phone) for (const n of document.querySelectorAll('#rows .who h2 .name')) { const { t } = rect(n); if (t > lit.b - 26 && t < lit.b + 3) lit.b = t - 3; } // a low row's snow reaches as far as the next resort's name
        if (lit.b > innerHeight - (phone ? nav.offsetHeight + 24 : 8)) continue; // out of sight, or under the buttons
        if (at = fit(lit, side, gap, s.ring?.(app, li) ?? lit, high)) return true;
      }
    };
    if (!seek() && s.row) { // bring the row to where the words fit
      const r = around(s.lit[0](app, li)), top = Math.max($('days').getBoundingClientRect().bottom + 12, 62 + high + 60);
      scrollBy(0, r.t - top); app.paint(); li = app.element(s.row(app)); seek();
    }
    if (!at) { lit = grow(around(s.lit.at(-1)(app, li)), 8); at = { left: 18, top: innerHeight - nav.offsetHeight - 24 - high, a: null }; } // never seen in a test
    watch.takeRecords(); // what this moved itself is no news
    const mark = s.ring?.(app, li), stand = JSON.stringify([i, lit, at, mark, innerWidth, innerHeight].map(x => x && JSON.stringify(x, (k, v) => typeof v === 'number' ? Math.round(v) : v)));
    if (calm && stand === stands) return;
    stands = stand;
    Object.assign(words.style, { left: `${at.left}px`, top: `${at.top}px` });
    Object.assign(nav.style, phone ? { left: '', top: '' } : { left: `${at.left}px`, top: `${at.top + words.offsetHeight + 16}px` });
    const line = at.a && arrow(at.a, at.b, at.bend, i + 3);
    q('.ring').setAttribute('d', mark ? ring(mark, i + 5) : '');
    q('.line').setAttribute('d', line?.line ?? ''); q('.head').setAttribute('d', line?.head ?? '');
    cancelAnimationFrame(moving);
    const from = spot, start = performance.now(), full = `M0 0H${innerWidth}V${innerHeight}H0z`;
    const show = r => { spot = r; const h = hole(r); q('.shade').setAttribute('d', full + h); q('.edge').setAttribute('d', h); q('.guard').setAttribute('d', s.live ? '' : h); };
    if (jump || !from || still.matches) return show(lit);
    const step = t => { const k = Math.min(1, (t - start) / 260), e = 1 - (1 - k) ** 3; show(k < 1 ? Object.fromEntries(Object.keys(lit).map(a => [a, from[a] + (lit[a] - from[a]) * e])) : lit); if (k < 1) moving = requestAnimationFrame(step); };
    moving = requestAnimationFrame(step);
  }
  async function go(to) {
    if (busy || !STOPS[to]) return;
    busy = true;
    const back = to < i, s = STOPS[to];
    el.classList.add('turning');
    if (i >= 0) { el.classList.remove('coming'); await STOPS[i].done?.(app); app.moveOn(); }
    i = to; li = null;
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
    const s = STOPS[i];
    for (const [e, text] of [[q('h2'), s.title(app)], [q('p'), s.text(app, li)]]) if (e.textContent !== text) e.textContent = text;
    q('.count').textContent = `${i + 1} of ${STOPS.length}`;
    q('.prev').disabled = i === 0; q('.next').textContent = i === STOPS.length - 1 ? 'Done' : 'Next';
    el.dataset.stop = s.name;
  }
  async function end() {
    if (!now) return;
    now = null;
    watch.disconnect(); cancelAnimationFrame(due); cancelAnimationFrame(moving);
    for (const [k, f] of Object.entries(on)) (k === 'resize' ? window : document).removeEventListener(k, f, true);
    for (const e of quieted) e.inert = false;
    el.remove(); below.remove(); document.body.classList.remove('touring');
    await STOPS[i]?.done?.(app); app.moveOn();
    scrollTo(0, 0); app.paint();
    (before?.isConnected && before !== document.body ? before : $('skier')).focus({ preventScroll: true });
    onEnd();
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
    if (e.target.closest('.end')) end(); else if (e.target.closest('.prev')) go(i - 1); else if (e.target.closest('.next')) i === STOPS.length - 1 ? end() : go(i + 1);
  });
  await Promise.race([letters, new Promise(r => setTimeout(r, 800))]).catch(() => {}); // the words are measured in their own letters
  if (now) await go(0);
  for (const id of ['rows', 'skiers', 'popupBody']) if (now) watch.observe($(id), { childList: true, subtree: true });
}
return { startTour, stopTour, touring, roomForTour, prepareTour };
})();
