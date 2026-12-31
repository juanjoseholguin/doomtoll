// Recorta a los personajes del propio juego para la versión sin 3D
import { open, wait } from './cdp.mjs';
import sharp from 'sharp';
import fs from 'node:fs';
fs.mkdirSync('public/b', { recursive: true });
const BIG = process.argv[2] ? { hero: [.5, .27, .42], hit: [.5, .27, .42], snuffer: [.5, .3, .5], muffler: [.5, .22, .3], ladle: [.5, .6, .5], hush: [.62, .5, .8] } : null, OUT = BIG ? 'avances/big' : 'public/b'; fs.mkdirSync(OUT, { recursive: true });
const b = await open('http://localhost:5317/?dev&step&lang=en', { port: 9396, w: 1600, h: 800 });
for (let i = 0; i < 80 && !(await b.ev('!!window.__g')); i++) await wait(300);
const setup = () => {
  const half = (h) => { const e = (h >> 10) & 31, f = h & 1023; return (h >> 15 ? -1 : 1) * (e ? 2 ** (e - 15) * (1 + f / 1024) : (2 ** -14 * f) / 1024); };
  window.cap = (only, big) => {
    const s = window.__g.st;
    if (window.BIG) { const [x, y, z] = window.BIG; s.v = { x, y, z }; s.want = { x, y, z }; window.__g.S = { ...window.__g.S, fix: 1 }; s.render(0); }
    const W = 3000, H = 1500, kids = s.actors.children;
    kids.forEach((o) => { o._v = o.visible; if (!only.includes(o)) o.visible = false; });
    s.maxH = 1500; s.scale = 1; s.W = 0; s.resize(1600, 800); s.cRT.setSize(W, H);
    s.r.setRenderTarget(s.cRT); s.r.setClearColor(0, 0); s.r.clear(); s.r.render(s.actors, s.cam);
    const p = new Uint16Array(W * H * 4); s.r.readRenderTargetPixels(s.cRT, 0, 0, W, H, p);
    kids.forEach((o) => (o.visible = o._v)); s.W = 0;
    let x0 = W, y0 = H, x1 = 0, y1 = 0;
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (p[(y * W + x) * 4 + 3] > 0) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); }
    const w = x1 - x0 + 1, h = y1 - y0 + 1, c = document.createElement('canvas'); c.width = w; c.height = h; const im = new ImageData(w, h);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const i = ((y1 - y) * W + x0 + x) * 4, o = (y * w + x) * 4; if (!p[i + 3]) continue; for (let k = 0; k < 3; k++) im.data[o + k] = 255 * (1 - Math.exp(-Math.max(0, half(p[i + k]) * 1.25))) ** 0.4545; im.data[o + 3] = 255; }
    c.getContext('2d').putImageData(im, 0, 0); return c.toDataURL('image/png');
  };
  window.run = (s, f) => { for (let i = 0; i < s * 30; i++) { f && f(i); window.__g.tick(1 / 30); } };
  window.go = async (id) => { document.querySelector('.menu')?.remove(); window.__g.mode = 'play'; await window.__g.go(id); };
};
await b.ev(`(${setup})()`);
const S = {
  hero: `await go('shore');const g=__g,h=g.hero;h.pos.set(0,0,2.2);h.yaw=.95;run(.6);h.yaw=.95;run(.05);return cap([h.rig.mesh,h.toll.mesh,h.wick.mesh])`,
  hit: `const g=__g,h=g.hero;h.pos.set(0,0,2.2);h.yaw=1.2;g.in.hit=.2;run(.27);return cap([h.rig.mesh,h.toll.mesh,h.wick.mesh])`,
  snuffer: `await go('wood');const g=__g;g.after=[];g.mode='title';const f=g.spawn('snuffer',0,2);run(1.4);f.yaw=-.8;run(.03);return cap([f.rig.mesh,f.arm.mesh])`,
  muffler: `const g=__g;g.foes.forEach(f=>g.drop(f));g.foes=[];const f=g.spawn('muffler',0,2.6);run(1.4);f.yaw=-.7;run(.03);return cap([f.rig.mesh,f.arm.mesh])`,
  ladle: `await go('kitchen');const g=__g;run(3.4,()=>g.hero.inv=1);return cap([g.boss.rig.mesh,g.boss.arm.mesh])`,
  hush: `await go('belfry');const g=__g;g.hero.pos.x=3;run(4,()=>g.hero.inv=1);return cap([g.boss.rig.mesh])`,
};
for (const [n, c] of Object.entries(S)) {
  const u = await b.ev(`(async()=>{window.BIG=${BIG ? JSON.stringify(BIG[n]) : 0};${c}})()`); if (!u) { console.log(n, 'nada', b.logs.slice(-2)); continue; }
  const o = await sharp(Buffer.from(u.split(',')[1], 'base64')).resize({ height: BIG ? 1500 : 620 }).webp({ quality: 84 }).toFile(`${OUT}/${n}.webp`); console.log(n, o.width, o.height, o.size >> 10);
}
await b.close();
