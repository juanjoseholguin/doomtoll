// Prueba guiada: node tools/play.mjs <nombre> <cols> "<js>||<js>" [w h touch]. Los pasos con "shot" salen en la lámina.
import { open, wait } from './cdp.mjs'; import { spawnSync } from 'node:child_process'; import fs from 'node:fs';
const [, , name, cols, js, w = 1280, h = 720, touch] = process.argv; const url = process.env.URL0 || 'http://localhost:5317/'; const b = await open(`${url}?dev&step&lang=${process.env.LG || 'en'}${touch ? '&touch' : ''}`, { w: +w, h: +h, mobile: !!touch, port: 9437 });
const D = 'avances/v2/_p'; fs.rmSync(D, { recursive: true, force: true }); fs.mkdirSync(D, { recursive: true });
for (let i = 0; i < 160; i++) { await wait(250); if (await b.ev('!!document.querySelector(".menu,.book")')) break; }
await b.ev(`window.run=(n,f)=>{for(let i=0;i<n;i++){f&&f(__g,i);__g.tick(1/30)}};window.go=async(id,o={})=>{document.querySelectorAll('.boon').forEach(m=>m.remove());document.querySelectorAll('.menu').forEach(m=>m.style.display='none');document.querySelector('.hud').hidden=false;await __g.go(id,{fast:1,...o});__H.labels();run(3)};window.at=(x,z,yaw=0,p=0)=>{const g=__g;g.h.pos.set(x,g.b.floor(x,z,99),z);g.h.safe.copy(g.h.pos);g.cam.yaw=yaw;g.cam.pitch=p;g.h.vel.set(0,0,0)};window.god=()=>{__g.hurt=()=>false}`);
await b.ev(fs.readFileSync("tools/bot.js","utf8"));
let n = 0; for (const s of js.split('||')) { const r = await b.ev(`(async()=>{${s.replace(/\bshot\b;?/g, '')}})()`); if (r !== undefined) console.log(JSON.stringify(r)); if (/\bshot\b/.test(s)) { await wait(80); fs.writeFileSync(`${D}/${String(n++).padStart(2, '0')}.jpg`, await b.shot()); } }
console.log([...new Set(b.logs)].filter((l) => !/X3595|vite|GPU stall/.test(l)).slice(0, 8).map((l) => l.slice(0, 500)).join('\n')); b.close();
if (n) { const r = spawnSync('python', ['tools/grid.py', `avances/v2/${name}.jpg`, cols, ...fs.readdirSync(D).sort().map((f) => D + '/' + f)], { encoding: 'utf8' }); if (r.status) console.log(r.stderr); } process.exit(0);
