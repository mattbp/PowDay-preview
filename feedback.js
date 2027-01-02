window.powdayFeedback = (() => {
const CSS = "#tell{position:fixed;inset:auto 0 var(--kb,0px);width:100%;max-width:none;max-height:calc(100dvh - var(--kb,0px));overflow-y:auto;overscroll-behavior:contain;margin:0;border:0;border-radius:16px 16px 0 0;padding:0;background:var(--bg);color:var(--ink);box-shadow:0 10px 44px rgba(3,20,33,.45),0 0 0 1px var(--ln);outline:0}\n#tell::backdrop{background:rgba(3,20,33,.12)}\n#tell form{padding:0 16px 10px}#tell .said:not(:empty){padding:0 16px 14px}#tell .head{display:flex;align-items:center;min-height:40px;padding-right:34px}\n#tell h2{font-size:18px;line-height:22px;font-weight:700;padding:12px 0 8px;text-wrap:balance}\n#tell .with{margin:-4px 0 8px;font-size:13px;line-height:17px;color:var(--mut)}\n#tell .oops{margin-bottom:8px;font-size:14px;line-height:19px;font-weight:600;color:var(--warn)}#tell .ask{margin-bottom:8px;font-size:14px;line-height:19px;font-weight:600}#tell .oops:empty,#tell .ask:empty{display:none}#tell .human:not(:empty){margin-bottom:8px}\n\n#tell .mail{display:flex;flex-wrap:wrap;align-items:center;gap:2px 10px;margin:0 0 8px}#tell .mail label{font-size:14px;line-height:18px;font-weight:600}#tell .mail label span{font-weight:400;color:var(--mut)}#tell .mail input{flex:1 1 180px;min-width:0;height:40px;padding:0 10px;border:1px solid var(--ht);border-radius:8px;background:var(--bg);font-size:16px}\n#tell .pic{display:flex;align-items:center;gap:10px;margin:-2px 0 8px}#tell .pic label{display:flex;align-items:center;gap:9px;min-height:36px;font-size:14px;line-height:18px;font-weight:600;cursor:pointer}#tell .pic input{width:20px;height:20px;margin:0;flex:none;appearance:auto;accent-color:var(--ink)}\n#tell .shot{display:flex;align-items:center;gap:12px;margin:-2px 0 10px;font-size:13px;line-height:17px;color:var(--mut)}#tell .shot:empty{display:none}#tell .shot button{flex:none;border-radius:6px;box-shadow:0 0 0 1px var(--ht);overflow:hidden;cursor:zoom-in}#tell .shot img{display:block;width:auto;height:auto;max-width:150px;max-height:128px}\n#tell .shot.big{flex-direction:column;align-items:flex-start;gap:8px}#tell .shot.big button{align-self:center;cursor:zoom-out}#tell .shot.big img{max-width:100%;max-height:min(56vh,calc(100dvh - var(--kb,0px) - 280px))}\n#tell .line{position:relative;display:flex;align-items:flex-end;gap:8px}\n#tell textarea{flex:1;min-width:0;display:block;margin:0;padding:10px 16px;border:1px solid var(--ht);border-radius:22px;background:var(--panel);color:inherit;font:inherit;font-size:16px;line-height:22px;resize:none;outline:0}\n#tell textarea::placeholder{color:var(--mut);opacity:1}#tell textarea:focus{border-color:var(--ink);box-shadow:0 0 0 1px var(--ink)}\n#tell .go{flex:none;min-width:96px;height:44px;padding:0 16px;border-radius:22px;font-weight:700;background:var(--col);color:var(--ink)}#tell .go.on{background:var(--ink);color:var(--bg)}#tell .go[aria-disabled]{opacity:.6}\n#tell .said h2{display:flex;align-items:center;gap:10px;padding:14px 34px 0 0}#tell .said svg{color:var(--star);stroke-width:2.6}\n@media(max-width:380px){#tell h2{font-size:17px}}\n@media(min-width:900px){#tell{inset:auto 24px 20px auto;width:420px;border-radius:16px}#tell::backdrop{background:none}}\n@media(prefers-reduced-motion:no-preference){#tell[open]{animation:tell .18s ease-out}}\n@keyframes tell{from{transform:translateY(40px);opacity:0}}";

const KEEP = 'powday.feedback', LONGEST = 1000, CHECK = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit';
const NONE = { text: '', id: null };
const mailOf = s => typeof s === 'string' && s.trim().length <= 254 && /^[A-Za-z0-9._%+-]{1,64}@[A-Za-z0-9-]{1,63}(\.[A-Za-z0-9-]{1,63})+$/.test(s.trim()) ? s.trim() : null;
const withMail = (text, email) => { const all = email ? `${text}\n\nEmail: ${email}` : text; return all.length <= LONGEST ? all : null; };
let sheet = null, page = null, about = null, shown = null, back = false, opener = null, closing = 0, busy = false, popupTop = null, draft = NONE, shot = null;
const $ = q => sheet.querySelector(q);
const keep = () => { draft = draft.text ? { ...draft, about, shown, pic: !!$('#tellPic')?.checked, email: $('#tellMail')?.value.trim() ?? draft.email ?? '' } : NONE; try { localStorage.setItem(KEEP, JSON.stringify(draft)); } catch { /* here until the page closes */ } };
const X = '<button type="button" class="x" aria-label="Close"><svg width="14" height="14" viewBox="0 0 12 12" aria-hidden="true"><path d="M1.500 1.500l9 9M10.500 1.500l-9 9"/></svg></button>';
const telling = () => !!sheet?.open;
function tell(lends, resort, from) {
  if (!sheet) make();
  settle(new Error('opened again'));
  page = lends; opener = from; busy = false; clearTimeout(closing);
  try { draft = { ...NONE, ...JSON.parse(localStorage.getItem(KEEP)) ?? draft }; } catch { /* starts empty, or with what this page still has */ }
  back = !!(draft.text.trim() && draft.shown); // a note of an older form has only its words
  about = back ? draft.about : resort; shown = back ? draft.shown : page.along(resort);
  sheet.className = ''; shot = null;
  sheet.innerHTML = `<div class="said" role="status"></div><form novalidate><div class="head"><h2 id="tellTitle">Feedback on ${page.esc(about?.name ?? 'RipLaps')}</h2>${X}</div>
<p class="with" id="tellWith"></p>
<div class="mail"><label for="tellMail">Email <span>(Optional, in case we have questions)</span></label><input id="tellMail" type="email" inputmode="email" autocomplete="email" autocapitalize="off" spellcheck="false" maxlength="254" placeholder="you@example.com" aria-describedby="tellWith"></div>
<div class="pic"><label><input type="checkbox" id="tellPic">Include a picture of this page</label></div><div class="shot" role="status"></div>
<p class="oops" role="alert"></p><p class="ask" role="status"></p><div class="human"></div><div class="line"><label class="sr" for="tellText">Your feedback</label><textarea id="tellText" rows="1" maxlength="${LONGEST}" placeholder="What’s wrong, or better?" aria-describedby="tellWith"></textarea><button type="submit" class="go">Send</button></div></form>`;
  $('textarea').value = draft.text; $('#tellMail').value = typeof draft.email === 'string' ? draft.email : '';
  says();
  ready();
  if (!sheet.open) { sheet.showModal(); if (matchMedia('(pointer:coarse)').matches) hold(); }
  $('textarea').focus({ preventScroll: true });
  grow();
  if (page.popup.open && popupTop === null) { popupTop = page.popup.style.top; page.popup.style.top = '8px'; } // what the note is about stays in sight
  if (back && draft.pic) { $('#tellPic').checked = true; picture(true); } // a fresh one: the page may look different by now
  human();
}
let free = null;
function hold() {
  let y = Math.round(scrollY), wide = innerWidth; // whole pixels, or a part of one would scroll on and on
  const vv = window.visualViewport, stay = () => {
    if (innerWidth !== wide) { wide = innerWidth; y = null; setTimeout(() => { y = Math.round(scrollY); }, 500); }
    else if (y !== null && Math.round(scrollY) !== y) scrollTo({ top: y, behavior: 'instant' });
  };
  free?.(); addEventListener('scroll', stay); vv?.addEventListener('scroll', stay);
  free = () => { removeEventListener('scroll', stay); vv?.removeEventListener('scroll', stay); free = null; };
}
function says() {
  const mail = !!mailOf($('#tellMail')?.value);
  $('.with').textContent = `Sent with it: ${about ? `${about.name}, the numbers shown${back ? ' then' : ''}` : `the list you ${back ? 'had' : 'have'} open`}, the page’s version${shot ? `, your type of device${mail ? ', the picture and your email, to answer this note. Not your name.' : ' and the picture. Not your name or email.'}` : mail ? ', your type of device and your email, to answer this note. Not your name or location.' : ' and your type of device. Not your name, email or location.'}`;
}
function picture(on) {
  shot = null;
  const box = $('.shot'), mine = {}; box.classList.remove('big');
  box.textContent = on ? 'Taking the picture…' : '';
  if (on) {
    shot = mine;
    mine.taken = Promise.race([page.picture(), new Promise((_, no) => setTimeout(() => no(new Error('it took too long')), 12e3))]).then(p => {
      if (shot !== mine) return p;
      box.innerHTML = `<button type="button" aria-label="Show the picture larger"><img src="${p}" alt="This page as it will be sent"></button><span>It shows what’s on your screen, with drive times and stars. Tap it for a closer look.</span>`;
      return p;
    }).catch(err => {
      console.warn('No picture:', err.message);
      if (shot === mine) { shot = null; $('#tellPic').checked = false; keep(); box.textContent = 'The picture couldn’t be taken. Your note can go without it.'; says(); }
      return null;
    });
  }
  says();
}
const ready = () => $('.go')?.classList.toggle('on', !!draft.text.trim());
function grow() { const t = $('textarea'); if (!t) return; t.style.height = 'auto'; t.style.height = `${Math.min(t.scrollHeight + 2, 134)}px`; } // one line, up to six
async function send() {
  if (busy) return;
  if (!draft.text.trim()) { $('.oops').textContent = 'Write a few words first.'; return $('textarea').focus(); }
  if ($('#tellMail').value.trim() && !mailOf($('#tellMail').value)) { $('.oops').textContent = 'That email doesn’t look right. Fix it, or clear it to send without.'; return $('#tellMail').focus(); } // never sent without a word, and never lost without one
  if (withMail(draft.text.trim(), mailOf($('#tellMail').value)) === null) { $('.oops').textContent = 'With the email it is a little too long. Shorten your note by a few words.'; return $('textarea').focus(); }
  busy = true; keep();
  const go = $('.go'), mine = sheet.firstElementChild;
  $('.oops').textContent = ''; go.textContent = 'Sending'; go.setAttribute('aria-disabled', 'true');
  let late = false, text = null;
  const sent = await (async () => {
    const token = page.key ? await passed().catch(err => { late = true; throw err; }) : null;
    text = draft.text.trim(); // as it stands now: the box may have waited while they wrote on
    if (!text) throw new Error('emptied');
    const seen = await shot?.taken;
    $('#tellPic').disabled = true; // what is ticked now is what goes
    draft.id ??= crypto.randomUUID(); keep(); // the same note sent twice is filed once
    return post({ id: draft.id, text: withMail(text, mailOf($('#tellMail').value)), resort: about?.id ?? null, ...shown, ...(seen && { picture: seen.split(',')[1] }), token }); // the address as it stands now, like the words
  })().catch(err => { console.warn('Feedback not sent:', err.message); return false; });
  const same = sheet.firstElementChild === mine, here = same && sheet.open; // or it was closed meanwhile, or opened again
  if (same) busy = false;
  if (sent) page.sent?.();
  if (sent && draft.text.trim() === text) { draft = NONE; keep(); }
  if (!here) return;
  if (!sent) {
    $('.oops').textContent = text === '' ? 'Write a few words first.' : 'It didn’t send. Your words are still here.';
    $('#tellPic').disabled = false;
    go.textContent = 'Try again'; go.removeAttribute('aria-disabled'); grow();
    if (!late || !asked) human(); // a pass is good for one send. A box that still waits for them stays
    return;
  }
  $('form').hidden = true; sheet.classList.add('done');
  $('.said').innerHTML = '<h2><svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 13l5 5L20 6"/></svg>Sent. Thank you.</h2>';
  $('.said').insertAdjacentHTML('afterend', X); $('.said+.x').focus();
  closing = setTimeout(() => sheet.close(), 2600);
}
async function post(note) {
  const res = await fetch(page.to, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(note), signal: AbortSignal.timeout(note.picture ? 45e3 : 15e3) });
  if (!res.ok) throw new Error(`answer ${res.status}`);
  return true;
}
let checker = null, widget = null, pass = null, asks = false, asked = false, broken = false, wait = null, clock = 0;
function passed() {
  if (pass) { const p = pass; pass = null; return Promise.resolve(p); }
  if (broken) human();
  return new Promise((yes, no) => { wait = { yes, no }; asking(); });
}
function settle(err) {
  clearTimeout(clock); const w = wait; wait = null; if (!w) return;
  if (err) return w.no(err);
  const p = pass; pass = null; w.yes(p);
}
function asking() { // what the form says while a note waits for the check
  clearTimeout(clock);
  const on = !!wait && asks; $('.ask').textContent = on ? 'Tick the box, and your note sends by itself.' : '';
  if (!wait) return;
  $('.go').textContent = on ? 'Waiting' : 'Sending';
  if (!asks) clock = setTimeout(() => settle(new Error('no answer from the bot check')), 12e3);
}
async function human() {
  if (!page.key) return;
  const box = $('.human'), here = f => x => { if (box.isConnected) f(x); }, quit = err => { broken = true; settle(err); };
  pass = null; asks = asked = broken = false;
  try {
    checker ??= new Promise((yes, no) => { const s = document.createElement('script'); s.src = CHECK; s.async = true; s.onload = () => yes(window.turnstile); s.onerror = () => { checker = null; s.remove(); no(new Error('the bot check did not load')); }; document.head.append(s); });
    const t = await checker;
    if (!box.isConnected) return; // the form was opened again meanwhile
    if (widget != null) { try { t.remove(widget); } catch { /* went with the form before */ } }
    widget = t.render(box, { sitekey: page.key, appearance: 'interaction-only', size: 'flexible', theme: matchMedia('(prefers-color-scheme:dark)').matches ? 'dark' : 'light',
      'before-interactive-callback': here(() => { asks = asked = true; if (!sheet.open) return settle(new Error('closed')); asking(); }),
      'after-interactive-callback': here(() => { asks = false; asking(); }),
      'timeout-callback': here(() => { asks = false; asking(); }), // the box ran out, and comes back by itself
      'expired-callback': here(() => { pass = null; }),
      'unsupported-callback': here(() => quit(new Error('the bot check does not know this browser'))),
      'error-callback': here(code => { console.warn(`Bot check: ${code}`); asks = false; asking(); return true; }), // it tries again by itself
      callback: here(p => {
        pass = p; asks = false; asking(); settle();
        if (asked && !busy && $('.go').textContent === 'Try again') { $('.oops').textContent = ''; $('.go').textContent = 'Send'; } // they ticked it after a failed send
      }) });
  } catch (err) { if (box.isConnected) quit(err); }
}
function make() {
  document.head.insertAdjacentHTML('beforeend', `<style>${CSS}</style>`);
  sheet = document.body.appendChild(Object.assign(document.createElement('dialog'), { id: 'tell' }));
  sheet.setAttribute('aria-labelledby', 'tellTitle');
  sheet.addEventListener('input', e => { if (e.target.id === 'tellMail') { if ($('.go').textContent !== 'Try again') $('.oops').textContent = ''; says(); keep(); } });
  sheet.addEventListener('input', e => { if (e.target.id !== 'tellText') return; draft = { ...draft, text: e.target.value }; if ($('.go').textContent !== 'Try again') $('.oops').textContent = ''; grow(); ready(); keep(); });
  sheet.addEventListener('keydown', e => { if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); send(); } });
  sheet.addEventListener('submit', e => { e.preventDefault(); send(); });
  sheet.addEventListener('change', e => { if (e.target.id === 'tellPic') { keep(); picture(e.target.checked); } });
  sheet.addEventListener('click', e => { const b = e.target.closest('.shot button'); if (b) { const big = $('.shot').classList.toggle('big'); b.setAttribute('aria-label', big ? 'Show the picture smaller' : 'Show the picture larger'); } });
  sheet.addEventListener('click', e => { if (e.target === sheet || e.target.closest('.x')) sheet.close(); });
  sheet.addEventListener('close', () => {
    clearTimeout(closing); free?.();
    if (asks) settle(new Error('closed')); // nobody is there to tick it. The words stay
    if (popupTop !== null) { page.popup.style.top = popupTop; popupTop = null; }
    const back = opener?.isConnected ? opener : page.popup.open ? page.popup.querySelector('.tellus') : document.getElementById('feedback'); // the popup may have been drawn again
    back?.focus({ preventScroll: true });
  });
  const vv = window.visualViewport, over = () => sheet.style.setProperty('--kb', `${vv.scale > 1.01 ? 0 : Math.max(0, Math.round(innerHeight - vv.height - vv.offsetTop))}px`);
  if (vv) for (const t of ['resize', 'scroll']) vv.addEventListener(t, over);
}
return { tell, telling };
})();
