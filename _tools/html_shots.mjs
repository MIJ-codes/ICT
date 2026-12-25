// Browser outputs of HTML pages, printed to vector PDF by one real Chrome over the DevTools protocol
// (real waiting time, so a marquee is caught moving). Used by html_shots.py.
// node _tools/html_shots.mjs <jobs.json>
// jobs.json: [{url, out, width, wait, height}]  width in CSS px; height 0 = the whole page.
// The PDF is one page exactly as wide as the window, drawn as the screen shows it (screen media, backgrounds).
// A page wider than the window (a wide table) gets a wider window, just wide enough, so nothing is cut off.
// Prints one line per job: out, the width used.
import { spawn } from 'node:child_process';
import { writeFileSync, readFileSync, mkdtempSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const jobs = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const CHROME = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const port = 9300 + Math.floor(Math.random() * 500);
const chrome = spawn(CHROME, ['--headless=new', '--disable-gpu', '--hide-scrollbars', `--remote-debugging-port=${port}`,
  '--autoplay-policy=user-gesture-required', '--user-data-dir=' + mkdtempSync(join(tmpdir(), 'ictshots-')),
  '--window-size=800,1400', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let target;
for (let i = 0; i < 75 && !target; i++) {
  await sleep(200);
  try { target = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === 'page'); } catch {}
}
const ws = new WebSocket(target.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map();
ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (pending.has(m.id)) { pending.get(m.id)(m.result); pending.delete(m.id); } });
const send = (method, params = {}) => new Promise(r => { pending.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
const metrics = (w, h) => send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 2, mobile: false });
const value = async expr => (await send('Runtime.evaluate', { expression: expr, returnByValue: true })).result.value;

for (const j of jobs) {
  let w = j.width;
  await metrics(w, j.height || 1400);
  await send('Page.navigate', { url: j.url });
  await sleep(j.wait || 700);
  const sw = await value('Math.max(document.documentElement.scrollWidth, document.body ? document.body.scrollWidth : 0)');
  if (sw > w) { w = sw; await metrics(w, j.height || 1400); await sleep(300); }
  let h = j.height;
  if (!h) { h = await value('Math.max(document.documentElement.scrollHeight, document.body ? document.body.scrollHeight : 0)'); }
  h = Math.max(40, Math.min(h, 3000));
  await metrics(w, h); await sleep(150);
  await send('Emulation.setEmulatedMedia', { media: 'screen' });
  const pdf = await send('Page.printToPDF', { printBackground: true, paperWidth: w / 96, paperHeight: (h + 4) / 96,
    marginTop: 0, marginBottom: 0, marginLeft: 0, marginRight: 0, pageRanges: '1', scale: 1, preferCSSPageSize: false });
  writeFileSync(j.out, Buffer.from(pdf.data, 'base64'));
  console.log(j.out, w);
}
ws.close(); chrome.kill();
