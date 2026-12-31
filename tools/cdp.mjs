// Chrome sin ventana, para hornear y probar. Solo cierra el proceso que abre.
import { spawn } from 'node:child_process';
export const wait = (t) => new Promise((r) => setTimeout(r, t));
export async function open(url, { port = 9400, w = 1280, h = 720, args = [], mobile = false, dpr = 1 } = {}) {
  const ch = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', [...(process.env.HEAD ? ['--window-position=60,40', '--disable-backgrounding-occluded-windows', '--disable-renderer-backgrounding'] : ['--headless=new']), `--remote-debugging-port=${port}`, `--user-data-dir=${process.env.TEMP}/dt${port}`, `--window-size=${w},${h}`, '--no-first-run', '--autoplay-policy=no-user-gesture-required', '--use-angle='+(process.env.ANGLE||'d3d11'), '--enable-gpu', '--ignore-gpu-blocklist', ...args, 'about:blank'], { stdio: 'ignore' });
  let p; for (let i = 0; !p && i < 80; i++) { await wait(200); try { p = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find((x) => x.type === 'page'); } catch {} }
  const ws = new WebSocket(p.webSocketDebuggerUrl); await new Promise((r) => (ws.onopen = r)); let id = 0; const q = new Map(), logs = [];
  ws.onmessage = (m) => { const d = JSON.parse(m.data); if (d.id) { q.get(d.id)?.(d.result ?? d); q.delete(d.id); } else if (d.method === 'Runtime.exceptionThrown') logs.push('EXC ' + (d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text)); else if (d.method === 'Runtime.consoleAPICalled') logs.push(d.params.type + ' ' + d.params.args.map((a) => a.value ?? a.description).join(' ')); else if (d.method === 'Log.entryAdded') logs.push('LOG ' + d.params.entry.level + ' ' + d.params.entry.text + ' ' + (d.params.entry.url || '')); };
  const cmd = (method, params = {}) => new Promise((r) => { q.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
  await cmd('Runtime.enable'); await cmd('Log.enable'); await cmd('Page.enable'); await cmd('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: dpr, mobile }); if (mobile) await cmd('Emulation.setTouchEmulationEnabled', { enabled: true, maxTouchPoints: 5 }); await cmd('Page.navigate', { url });
  const ev = async (e) => { const r = await cmd('Runtime.evaluate', { expression: e, awaitPromise: true, returnByValue: true }); if (r.exceptionDetails) logs.push('EV ' + (r.exceptionDetails.exception?.description || r.exceptionDetails.text)); return r.result?.value; };
  const shot = async (o = {}) => Buffer.from((await cmd('Page.captureScreenshot', { format: 'jpeg', quality: 88, ...o })).data, 'base64');
  return { cmd, ev, shot, logs, close: () => ch.kill() };
}
