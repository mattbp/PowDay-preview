window.powdayAbout = (() => {
const CSS = "#us{width:min(460px,calc(100% - 12px));max-width:none;max-height:calc(100dvh - 12px);margin:auto;border:0;border-radius:14px;padding:0 18px 16px;background:var(--bg);color:var(--ink);box-shadow:0 0 0 1px var(--ht),0 8px 40px rgba(3,20,33,.45);outline:none;overflow-y:auto;font-size:15px;line-height:20px}\n#us::backdrop{background:rgba(3,20,33,.55)}\n#us .shut{margin:0 -18px}\n#us .us-name{display:flex;align-items:center;gap:11px;padding:12px 44px 0 0}\n#us .us-name .logomark{flex:none;width:46px;height:46px}\n#us h2{font-size:24px;line-height:27px;font-weight:800;letter-spacing:-.035em}\n#us p{margin-top:10px}\n#us .us-slogan{margin:0;line-height:19px;font-weight:600;color:var(--view)}\n#us .us-who{display:flex;gap:14px;align-items:center;margin-top:13px}\n#us img{flex:none;width:142px;height:auto;border-radius:12px;background:var(--panel)}\n#us .us-who>div{flex:1;min-width:0}\n#us .us-by{margin:0;font-size:14px;line-height:18px;color:var(--mut)}\n#us .us-line{margin-top:2px;font-size:16px;font-weight:600}\n#us .us-mail{display:inline-block;margin:-4px 0 -12px;padding:12px 0;text-decoration:underline;text-underline-offset:3px;overflow-wrap:anywhere}\n#us h3{margin-top:13px;font-size:16px;line-height:21px;font-weight:700}\n#us h3+p{margin-top:2px}#us h3+p a{text-decoration:underline;text-underline-offset:2px}\n#us .us-do{display:flex;justify-content:space-between;gap:10px;margin-top:15px}\n#us .us-do button{flex:none;height:44px;padding:0 19px;border-radius:22px;font-size:15px;font-weight:700;white-space:nowrap}\n#us .around{box-shadow:inset 0 0 0 1px var(--ht)}\n#us .tellit{margin-left:auto;background:var(--ink);color:var(--bg)}\n@media(max-width:374px){#us .us-who{align-items:flex-start}#us img{width:116px}#us .us-do button{padding:0 12px}}\n@media(min-width:600px){#us img{width:200px}}\n@media(max-width:340px){#us .us-do button{padding:0 10px;font-size:14px}}\n@media(max-height:700px){#us{padding-bottom:12px;line-height:18.5px}#us .us-name{padding-top:6px}#us p{margin-top:6px}#us h3{margin-top:9px}#us .us-who{margin-top:8px}#us .us-do{margin-top:10px}}", PICTURE = 'about.webp?v=27bfb078b351';

const LETTERS = ['matt', 'RipLaps.com'];
const X = '<svg width="14" height="14" viewBox="0 0 12 12" aria-hidden="true"><path d="M1.500 1.500l9 9M10.500 1.500l-9 9"/></svg>';
const site = (url, name) => `<a href="${url}" target="_blank" rel="noopener">${name}</a>`;
const THANKS = `${site('https://open-meteo.com/', 'Open-Meteo')}, ${site('https://www.onthesnow.com/', 'OnTheSnow')}, ${site('https://www.openstreetmap.org/copyright', 'OpenStreetMap contributors')}, ${site('https://www.geonames.org/', 'GeoNames')} and ${site('https://openskimap.org/', 'OpenSkiMap')}`;
let box = null;
function openAbout(lends) {
  if (!box) make();
  const mail = LETTERS.join('@');
  box.innerHTML = `<div class="shut"><button type="button" class="x" aria-label="Close">${X}</button></div>
<div class="us-name">${lends.mark}<div><h2 id="usTitle">RipLaps</h2><p class="us-slogan">${lends.line}</p></div></div>
<p>Skier and snowboarder centric weather prediction; Pow, bluebird and groomer forecasts for over 700 ski resorts and hills across the US and Canada.</p>
<div class="us-who"><img src="${lends.root}${PICTURE}" width="600" height="588" alt="Skiers in helmets and goggles, smiling in the snow"><div><p class="us-by">RipLaps was made by Matt...</p><p class="us-line">A family man who loves to ski on Great Days and wants the world to RipLaps with him!</p><a class="us-mail" href="mailto:${mail}">${mail}</a></div></div>
<h3>Where the numbers come from</h3><p>Snow and % open come from each resort’s own page and Avalanche Center Telemetry (where available). Forecasts come from the National Weather Service, NOAA and Environment Canada. Everything is updated throughout the day. Also with thanks to ${THANKS}.</p>
<h3>What it knows about you</h3><p>There’s no account. Your favorites, passes and settings are kept in this browser. Your exact location is never sent or kept. Feedback email: replies only. Google Analytics counts visits and taps, and roughly how long since your last visit.</p>
<div class="us-do">${lends.tour ? '<button type="button" class="around">Show me around</button>' : ''}${lends.tell ? '<button type="button" class="tellit">Send feedback</button>' : ''}</div>`;
  box.querySelector('img').addEventListener('error', e => e.target.remove());
  box.lends = lends;
  if (!box.open) box.showModal();
  box.scrollTop = 0; box.focus({ preventScroll: true });
}
function make() {
  document.head.insertAdjacentHTML('beforeend', `<style>${CSS}</style>`);
  document.body.insertAdjacentHTML('beforeend', '<dialog id="us" tabindex="-1" aria-labelledby="usTitle"></dialog>');
  box = document.getElementById('us');
  box.addEventListener('click', e => {
    e.stopPropagation();
    const r = e.target === box && box.getBoundingClientRect(), { tour, tell } = box.lends;
    if (e.target.closest('.x') || r && (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom)) return box.close();
    if (e.target.closest('.around')) { box.close(); tour(); } else if (e.target.closest('.tellit')) { box.close(); tell(); }
  });
}
return { openAbout };
})();
