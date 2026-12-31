// Sin 3D: el mismo cuento con los fondos y figuras ya dibujados, y golpes a tiempo.
const PAGES = [
  { bg: 'shore', f: 'muffler', n: 4, m: 52, sp: 1.5, a: ['i1', 'i2', 'i3', 'i4'], z: ['sh1'] },
  { bg: 'wood', f: 'snuffer', n: 5, m: 49, sp: 1.35, a: ['w1'], z: ['w2'] },
  { bg: 'road', f: 'muffler', n: 5, m: 54, sp: 1.2, a: ['r1', 'r2'], z: ['r3'] },
  { bg: 'kitchen', f: 'ladle', n: 6, m: 48, sp: 1.1, a: ['k1'], z: ['k3'] },
  { bg: 'belfry', f: 'hush', n: 7, m: 50, sp: 1.05, a: ['b1', 'b2', 'b3'], z: ['b4'] },
];
const SIZE = { muffler: '40%', snuffer: '58%', ladle: '66%', hush: '84%' }, SCALE = [0, 3, 5, 7, 10, 12, 15], AT = 0.34, WIN = 0.13;
export default function book({ $, ui, t, au, L, candle }) {
  document.getElementById('c').hidden = true; ui.style.pointerEvents = 'auto';
  const el = $(`<div class="book"><div class="bk"></div><img class="sp f" alt=""><img class="sp h" src="b/hero.webp" alt="Dagra"><div class="aim" hidden><i></i><i></i></div><div class="wx"></div><div class="say" aria-live="polite"></div><div class="name"></div><button class="go"></button></div>`), $$ = (s) => el.querySelector(s);
  const bk = $$('.bk'), foe = $$('.f'), hero = $$('.h'), aim = $$('.aim'), sayE = $$('.say'), go = $$('.go'), nm = $$('.name'); ui.append(el);
  let page = 0, q = [], mode = 'title', left = 0, wax = 6, hits = 0, r = 1, after;
  const show = (k) => { const [w, s] = L().s[k]; sayE.className = 'say ' + (w === 'Dagra' ? 'dagra' : w === 'Wick' ? '' : 'foe'); sayE.innerHTML = `<b>${w}</b>${s}`; };
  const wx = () => ($$('.wx').innerHTML = candle(Math.max(0, wax) / 6));
  const talk = (k, f) => { mode = 'talk'; aim.hidden = true; q = [...k]; after = f; go.textContent = t('go'); show(q.shift()); };
  const fight = () => { mode = 'fight'; sayE.className = 'say'; sayE.textContent = t('beat'); aim.hidden = false; go.textContent = t('hit'); r = 1; };
  const open = (i) => {
    page = i; const p = PAGES[i]; $$('.tt')?.remove(); hero.style.left = ''; bk.style.backgroundImage = `url(s/${p.bg}.webp)`; foe.hidden = false; foe.style.opacity = 1; foe.src = `b/${p.f}.webp`; foe.style.height = SIZE[p.f]; left = p.n; wx();
    nm.textContent = t('n_' + p.bg); nm.classList.remove('on'); void nm.offsetWidth; nm.classList.add('on'); au.song(p.bg); talk(p.a, fight);
  };
  const end = () => { bk.style.backgroundImage = 'url(s/belfry-dawn.webp)'; au.song('dawn'); talk(['e1', 'e2', 'e3'], () => { mode = 'over'; sayE.className = 'say fin'; sayE.innerHTML = `<b>Doomtoll</b>${t('credits')}`; go.textContent = t('play'); }); };
  const win = () => { foe.style.opacity = 0; const p = PAGES[page]; au.bell(p.m - 12, 0.5, 5); talk(p.z, () => (page < 4 ? open(page + 1) : end())); };
  const miss = () => { wax--; hits = 0; r = 1; au.sfx('hurt'); wx(); if (wax <= 0) { wax = 6; talk(['i1'], () => open(page)); sayE.innerHTML = `<b>Wick</b>${t('out')}.`; } };
  const strike = () => {
    hero.src = 'b/hit.webp'; setTimeout(() => (hero.src = 'b/hero.webp'), 260); au.sfx('swing'); if (Math.abs(r - AT) >= WIN) return miss();
    au.bell(PAGES[page].m + 12 + SCALE[hits % 7], 0.3, 2); au.sfx('thud'); hits++; left--; foe.animate?.([{ filter: 'brightness(3)', translate: '-50% 0' }, { translate: '-42% 0' }, { translate: '-50% 0' }], 300); r = 1; if (left <= 0) win();
  };
  const act = () => { au.boot(); if (mode === 'title') open(0); else if (mode === 'talk') (q.length ? show(q.shift()) : after()); else if (mode === 'fight') strike(); else location.reload(); };
  go.onclick = act; addEventListener('keydown', (e) => { if (!e.repeat && ['j', 'J', ' ', 'Enter'].includes(e.key) && document.activeElement !== go) { e.preventDefault(); act(); } });
  bk.style.backgroundImage = 'url(s/road.webp)'; foe.hidden = true; hero.style.left = '70%'; go.textContent = t('new');
  el.append($(`<div class="tt"><h1><img src="title.webp" alt="Doomtoll"></h1><p>${t('sub')}</p><p class="nt">${t('no3d')}</p></div>`)); go.focus();
  let last = performance.now(); const loop = (n) => { requestAnimationFrame(loop); const d = Math.min(0.05, (n - last) / 1000); last = n; if (mode !== 'fight') return; r -= d / PAGES[page].sp; if (r < 0.12) miss(); aim.children[1].style.setProperty('--r', 96 * (0.05 + r * 2.8) + 'px'); aim.children[0].style.borderColor = Math.abs(r - AT) < WIN ? '#fff' : ''; }; requestAnimationFrame(loop);
}
