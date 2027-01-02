window.powdayPicture = (() => {

const HEAVIEST = 200e3, WIDEST = 1600;
const asData = blob => new Promise((yes, no) => { const f = new FileReader(); f.onload = () => yes(f.result); f.onerror = () => no(f.error); f.readAsDataURL(blob); });
const inside = async url => { const res = await fetch(url); if (!res.ok) throw new Error(`${res.status} for ${url}`); return asData(await res.blob()); };
let font = null;
function rules(list) {
  let out = '';
  for (const r of list) {
    if (r instanceof CSSMediaRule) { if (matchMedia(r.media.mediaText).matches) out += rules(r.cssRules); }
    else if (r instanceof CSSSupportsRule) { if (CSS.supports(r.conditionText)) out += rules(r.cssRules); }
    else if (r instanceof CSSStyleRule) out += r.cssText.replaceAll(':root', '.root');
  }
  return out;
}
function stuck() {
  const all = [...document.querySelectorAll('body *')].filter(e => getComputedStyle(e).position === 'sticky').map(e => ({ e, was: e.getAttribute('style'), at: e.getBoundingClientRect() }));
  for (const { e } of all) { e.style.position = 'relative'; e.style.inset = 'auto'; }
  const off = new Map(all.map(({ e, at }) => { const own = e.getBoundingClientRect(); return [e, [at.left - own.left, at.top - own.top]]; }));
  for (const { e, was } of all) was === null ? e.removeAttribute('style') : e.setAttribute('style', was);
  return off;
}
function copy(root, tall) {
  const off = stuck(), logos = [], over = [];
  const one = el => {
    if (el.matches('script,style,noscript,#tell,#feedback,#tip:not(.on)') || el.matches('dialog:not([open])')) return null;
    const twin = el.cloneNode(false), at = el.getBoundingClientRect();
    if (el.matches('li,details,footer') && (at.bottom < 0 || at.top > tall)) { twin.style.height = `${at.height}px`; return twin; } // out of view: only its room
    if (el.localName === 'img') { twin.removeAttribute('loading'); twin.removeAttribute('srcset'); if (el.complete && el.naturalWidth) logos.push([twin, el.currentSrc || el.src]); else twin.removeAttribute('src'); }
    if (el.localName === 'input') twin.setAttribute('value', el.value);
    if (el.matches('.fall i,#days .five')) twin.style.transform = getComputedStyle(el).transform; // falling snow, which rests behind Feedback, and the names of days that were moved sideways: where they are right now
    for (const c of el.childNodes) { const t = c.nodeType === 1 ? one(c) : c.nodeType === 3 ? c.cloneNode() : null; if (t) twin.append(t); }
    if (el.localName === 'select') [...twin.options].forEach((o, i) => o.toggleAttribute('selected', i === el.selectedIndex));
    if ((el.scrollLeft || el.scrollTop) && el !== document.body) { // scrolled inside: its first child moves up or aside by as much, and with it every row of the list, which stand under each other (#468)
      if (el.scrollLeft && getComputedStyle(el).display === 'block') for (const c of [...twin.children].slice(1)) c.style.marginLeft = `${-el.scrollLeft}px`;
      const first = [...twin.children].find(c => !c.hidden), own = first && getComputedStyle([...el.children].find(c => !c.hidden));
      twin.style.overflow = 'hidden';
      if (first) { first.style.marginLeft = `${parseFloat(own.marginLeft) - el.scrollLeft}px`; first.style.marginTop = `${parseFloat(own.marginTop) - el.scrollTop}px`; }
    }
    if (off.has(el)) { const [x, y] = off.get(el); Object.assign(twin.style, { position: 'relative', inset: 'auto', left: `${x}px`, top: `${y}px` }); }
    if (getComputedStyle(el).position === 'fixed') {
      Object.assign(twin.style, { position: 'absolute', inset: 'auto', left: `${at.left}px`, top: `${at.top}px`, width: `${at.width}px`, height: `${at.height}px`, margin: '0', transform: 'none' });
      if (at.width && at.bottom > 0 && at.top < tall && getComputedStyle(el).visibility === 'visible') over.push([el, twin]);
      return null;
    }
    return twin;
  };
  return { body: one(root), logos, over };
}
async function takePicture(root = '') {
  const wide = document.documentElement.clientWidth, tall = window.innerHeight, page = document.documentElement.cloneNode(false), { body, logos, over } = copy(document.body, tall);
  const style = document.createElement('style'), own = [...document.styleSheets].map(s => { try { return rules(s.cssRules); } catch { return ''; } }).join('\n');
  font ??= inside(`${root}fonts/dm-sans.woff2`).catch(err => { font = null; throw err; });
  await Promise.all([font.then(f => { style.textContent = `@font-face{font-family:"DM Sans";src:url(${f}) format("woff2");font-weight:100 1000}\n${own}\n*,::before,::after{animation:none!important;transition:none!important}`; }),
    ...logos.map(async ([twin, url]) => { try { twin.src = await inside(url); } catch { twin.removeAttribute('src'); } })]);
  page.classList.add('root');
  Object.assign(page.style, { display: 'block', position: 'relative', overflow: 'hidden', width: `${wide}px`, height: `${tall}px`, background: 'var(--bg)', color: 'var(--ink)', font: getComputedStyle(document.body).font }); // the popup stands beside the body in here, not in it
  Object.assign(body.style, { position: 'absolute', left: '0', top: `${-window.scrollY}px`, width: `${wide}px`, margin: '0' });
  page.append(style, body);
  for (const [el, twin] of over.sort(([a], [b]) => (a.localName === 'dialog') - (b.localName === 'dialog'))) {
    if (el.localName === 'dialog') page.append(Object.assign(document.createElement('div'), { style: `position:absolute;inset:0;z-index:98;background:${getComputedStyle(el, '::backdrop').backgroundColor}` })), twin.style.zIndex = 99;
    page.append(twin);
  }
  const drawing = `<svg xmlns="http://www.w3.org/2000/svg" width="${wide}" height="${tall}"><foreignObject x="0" y="0" width="${wide}" height="${tall}">${new XMLSerializer().serializeToString(page)}</foreignObject></svg>`;
  const img = new Image(); img.width = wide; img.height = tall;
  await new Promise((yes, no) => { img.onload = yes; img.onerror = () => no(new Error('the page could not be drawn')); img.src = `data:image/svg+xml;charset=utf-8,${encodeURIComponent(drawing)}`; });
  await img.decode?.().catch(() => {});
  const canvas = document.createElement('canvas'), draw = scale => {
    canvas.width = Math.round(wide * scale); canvas.height = Math.round(tall * scale);
    const c = canvas.getContext('2d'); c.fillStyle = getComputedStyle(document.body).backgroundColor; c.fillRect(0, 0, canvas.width, canvas.height);
    c.drawImage(img, 0, 0, canvas.width, canvas.height);
  };
  let scale = Math.min(WIDEST / wide, Math.max(1, Math.min(2, devicePixelRatio, 1000 / wide)));
  if ('GestureEvent' in window) for (let i = 0; i < 4; i++) { draw(scale); await new Promise(r => setTimeout(r, 120)); } // Safari has the font and logos only some moments after the drawing
  for (const quality of [.85, .75, .62, .5, .5, .4]) {
    draw(scale);
    const blob = await new Promise(r => canvas.toBlob(r, 'image/jpeg', quality));
    if (blob?.type !== 'image/jpeg') throw new Error('no JPEG');
    if (blob.size <= HEAVIEST) return asData(blob);
    if (quality <= .5) scale *= .75;
  }
  throw new Error('the picture stays too heavy');
}
return takePicture;
})();
