// 样张三态截图 + 顶部高度实测（psplit-sample）
import { spawn } from "node:child_process";
import fs from "node:fs"; import os from "node:os"; import path from "node:path";
const CHROME = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe";
const SUF = process.argv[5] || "";
const URL = "http://127.0.0.1:8099/archive/psplit-sample.html" + SUF;
const OUT = "C:\\Users\\Owner\\.antigravity\\archive";

const profile = fs.mkdtempSync(path.join(os.tmpdir(), "psv-"));
const PORT = 9531 + Math.floor(Math.random()*400);
const ch = spawn(CHROME, ["--headless=new", `--remote-debugging-port=${PORT}`, `--user-data-dir=${profile}`, "--no-first-run", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1"], { stdio: "ignore" });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const wsUrl = await (async () => { for (let i = 0; i < 80; i++) { try { const l = await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json(); const p = l.find((t) => t.type === "page"); if (p) return p.webSocketDebuggerUrl; } catch {} await sleep(300); } throw new Error("no devtools"); })();
const ws = new WebSocket(wsUrl); let id = 0; const pend = new Map();
ws.addEventListener("message", (e) => { const m = JSON.parse(e.data); if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); } });
await new Promise((r) => ws.addEventListener("open", r));
const send = (m, p = {}) => new Promise((res) => { const i = ++id; pend.set(i, res); ws.send(JSON.stringify({ id: i, method: m, params: p })); });
const ev = async (x) => { const r = await send("Runtime.evaluate", { expression: x, awaitPromise: true, returnByValue: true }); if (r.result?.exceptionDetails) return "ERR:" + (r.result.exceptionDetails.exception?.description || r.result.exceptionDetails.text); return r.result?.result?.value; };
const shot = async (n) => { const r = await send("Page.captureScreenshot", { format: "png" }); fs.writeFileSync(path.join(OUT, n), Buffer.from(r.result.data, "base64")); };
await send("Page.enable"); await send("Runtime.enable");

const W = Number(process.argv[2] || 1366), H = Number(process.argv[3] || 900), tag = process.argv[4] || "1366";
await send("Emulation.setDeviceMetricsOverride", { width: W, height: H, deviceScaleFactor: 1, mobile: false });
await send("Page.navigate", { url: URL });
await sleep(1600);

const geo = `(()=>{const g=s=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();return {h:Math.round(r.height),top:Math.round(r.top),bottom:Math.round(r.bottom)}};
 const c=document.querySelector('.qcard');
 return {top:g('.top'),head:g('.pagehead'),strip:g('.strip'),stage:g('.stage'),cardTop:c?Math.round(c.getBoundingClientRect().top):null,headToCard:c?Math.round(c.getBoundingClientRect().top):null,
  docScroll:[document.documentElement.scrollHeight, document.documentElement.clientHeight], bodyOverflow:getComputedStyle(document.body).overflowY,
  errs:(window.__errs||[])}})()`;
console.log("GEO " + tag + " " + JSON.stringify(await ev(geo)));
await shot(`ps-${tag}-1-collapsed.png`);

await ev(`document.querySelector('.dtrig[data-open=hint]').click();1`);
await sleep(600);
console.log("OPEN " + tag + " " + JSON.stringify(await ev(`(()=>{const l=document.querySelector('.left').getBoundingClientRect(),r=document.querySelector('.right').getBoundingClientRect(),d=document.querySelector('.split').getBoundingClientRect();
 return {leftW:Math.round(l.width),rightW:Math.round(r.width),splitW:Math.round(d.width),rightOpacity:getComputedStyle(document.querySelector('.right')).opacity}})()`)));
await shot(`ps-${tag}-2-hint.png`);

await ev(`document.querySelector('.part[data-part="b"]').click();1`);
await sleep(700);
console.log("PART " + tag + " " + JSON.stringify(await ev(`(()=>{const hits=[...document.querySelectorAll('.solrow.hit')].map(e=>e.dataset.sol);const vis=[...document.querySelectorAll('.solrow')].filter(e=>{const r=e.getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight}).map(e=>e.dataset.sol);
 return {hits,vis,partHit:!!document.querySelector('.part.hit')}})()`)));
await shot(`ps-${tag}-3-part-b.png`);

// 再点同一小问 → 收回
await ev(`document.querySelector('.part[data-part="b"]').click();1`);
await sleep(500);
console.log("CLOSE " + tag + " " + JSON.stringify(await ev(`(()=>({open:document.getElementById('work').classList.contains('open'),rightW:Math.round(document.querySelector('.right').getBoundingClientRect().width),hit:document.querySelectorAll('.solrow.hit').length}))()`)));

// Q16 选择题态
await ev(`document.querySelector('.dtrig[data-q="q16"][data-open="sol"]').click();1`);
await sleep(400);
await ev(`document.querySelector('.qcard[data-q="q16"] .opt').click();1`);
await sleep(700);
console.log("Q16 " + tag + " " + JSON.stringify(await ev(`(()=>{const l=document.querySelector('.left').getBoundingClientRect(),r=document.querySelector('.right').getBoundingClientRect();const o=[...document.querySelectorAll('.opt')].map(e=>Math.round(e.getBoundingClientRect().width));
 return {leftW:Math.round(l.width),rightW:Math.round(r.width),optW:o,hscroll:document.documentElement.scrollWidth>innerWidth}})()`)));
await shot(`ps-${tag}-4-mcq-open.png`);
ws.close(); ch.kill(); process.exit(0);





