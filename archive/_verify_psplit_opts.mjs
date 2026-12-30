// 验证：选项点击不跳位 / 展开后判对错 / 窄屏横抓手可拖
import { spawn } from "node:child_process";
import fs from "node:fs"; import os from "node:os"; import path from "node:path";
const CHROME = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe";
const profile = fs.mkdtempSync(path.join(os.tmpdir(), "psq-"));
const PORT = 9700 + Math.floor(Math.random()*200);
const ch = spawn(CHROME, ["--headless=new", `--remote-debugging-port=${PORT}`, `--user-data-dir=${profile}`, "--no-first-run", "--disable-gpu", "--hide-scrollbars"], { stdio: "ignore" });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const wsUrl = await (async () => { for (let i = 0; i < 80; i++) { try { const l = await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json(); const p = l.find((t) => t.type === "page"); if (p) return p.webSocketDebuggerUrl; } catch {} await sleep(300); } throw new Error("no devtools"); })();
const ws = new WebSocket(wsUrl); let id = 0; const pend = new Map();
ws.addEventListener("message", (e) => { const m = JSON.parse(e.data); if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); } });
await new Promise((r) => ws.addEventListener("open", r));
const send = (m, p = {}) => new Promise((res) => { const i = ++id; pend.set(i, res); ws.send(JSON.stringify({ id: i, method: m, params: p })); });
const ev = async (x) => { const r = await send("Runtime.evaluate", { expression: x, awaitPromise: true, returnByValue: true }); if (r.result?.exceptionDetails) return "ERR:" + (r.result.exceptionDetails.exception?.description||r.result.exceptionDetails.text); return r.result?.result?.value; };
const shot = async (n) => { const r = await send("Page.captureScreenshot", { format: "png" }); fs.writeFileSync(path.join("C:\\Users\\Owner\\.antigravity\\archive", n), Buffer.from(r.result.data, "base64")); };
await send("Page.enable"); await send("Runtime.enable");
await send("Emulation.setDeviceMetricsOverride", { width: 390, height: 844, deviceScaleFactor: 1, mobile: true });
await send("Emulation.setTouchEmulationEnabled", { enabled: true, maxTouchPoints: 5 });
await send("Page.navigate", { url: "http://127.0.0.1:8099/archive/psplit-sample.html" });
await sleep(1500);

// 1) 选项点击：不应展开、不应滚动
console.log("BEFORE " + JSON.stringify(await ev(`({open:document.getElementById('work').classList.contains('open'),scrollY:Math.round(scrollY),leftScroll:Math.round(document.getElementById('leftPane').scrollTop)})`)));
await ev(`(()=>{const o=document.querySelector('.qcard[data-q="q16"] .opt[data-k="A"]');o.scrollIntoView({block:'center'});return 1})()`);
await sleep(300);
const before = await ev(`({open:document.getElementById('work').classList.contains('open'),scrollY:Math.round(scrollY),leftScroll:Math.round(document.getElementById('leftPane').scrollTop)})`);
await ev(`document.querySelector('.qcard[data-q="q16"] .opt[data-k="A"]').click();1`);
await sleep(400);
const after = await ev(`({open:document.getElementById('work').classList.contains('open'),scrollY:Math.round(scrollY),leftScroll:Math.round(document.getElementById('leftPane').scrollTop),sel:document.querySelector('.qcard[data-q="q16"] .opt[data-k="A"]').className})`);
console.log("OPT before=" + JSON.stringify(before) + " after=" + JSON.stringify(after));
await shot("psq-1-opt-picked.png");

// 2b) 「对答案」只露答案，不展开
await ev(`document.querySelector('.ansbtn[data-q="q16"]').scrollIntoView({block:'center'});1`);
await sleep(200);
const b2 = await ev(`({open:document.getElementById('work').classList.contains('open'),leftScroll:Math.round(document.getElementById('leftPane').scrollTop),scrollY:Math.round(scrollY)})`);
await ev(`document.querySelector('.ansbtn[data-q="q16"]').click();1`);
await sleep(300);
const a2 = await ev(`({open:document.getElementById('work').classList.contains('open'),leftScroll:Math.round(document.getElementById('leftPane').scrollTop),scrollY:Math.round(scrollY),btn:document.querySelector('.ansbtn[data-q="q16"]').textContent,val:document.querySelector('.ansv').className,optD:document.querySelector('.qcard[data-q="q16"] .opt[data-k="D"]').className})`);
console.log("ANSBTN before=" + JSON.stringify(b2) + " after=" + JSON.stringify(a2));
await shot("psq-2b-answer-only.png");
// 2) 打开参考解后判对错
await ev(`document.querySelector('.dtrig[data-q="q16"][data-open="sol"]').click();1`);
await sleep(700);
console.log("REVEAL " + JSON.stringify(await ev(`({optA:document.querySelector('.qcard[data-q="q16"] .opt[data-k="A"]').className,optD:document.querySelector('.qcard[data-q="q16"] .opt[data-k="D"]').className,note:document.getElementById('picknote')?.textContent.trim()})`)));
await shot("psq-2-reveal-wrong.png");

// 3) 换成正确答案
await ev(`document.querySelector('.qcard[data-q="q16"] .opt[data-k="D"]').click();1`);
await sleep(400);
console.log("FIX " + JSON.stringify(await ev(`({optD:document.querySelector('.qcard[data-q="q16"] .opt[data-k="D"]').className,note:document.getElementById('picknote')?.textContent.trim(),open:document.getElementById('work').classList.contains('open')})`)));
await shot("psq-3-reveal-right.png");

// 4) 横抓手拖拽（模拟指针拖动 120px）
const drag = await ev(`(()=>{
  const s=document.getElementById('split'); const r=s.getBoundingClientRect();
  const before=getComputedStyle(document.getElementById('work')).getPropertyValue('--ps-top');
  const cx=r.left+r.width/2, cy=r.top+r.height/2;
  const opt={pointerId:1,bubbles:true,cancelable:true,pointerType:'touch',isPrimary:true,clientX:cx,clientY:cy};
  s.dispatchEvent(new PointerEvent('pointerdown',opt));
  window.dispatchEvent(new PointerEvent('pointermove',{...opt,clientY:cy-80}));
  window.dispatchEvent(new PointerEvent('pointerup',{...opt,clientY:cy-80}));
  return {before, after:getComputedStyle(document.getElementById('work')).getPropertyValue('--ps-top'), label:document.getElementById('rread').textContent, dragging:document.getElementById('work').classList.contains('drag')};
})()`);
console.log("DRAG " + JSON.stringify(drag));
await sleep(400);
console.log("AFTERDRAG " + JSON.stringify(await ev(`({leftH:Math.round(document.querySelector('.left').getBoundingClientRect().height),rightH:Math.round(document.querySelector('.right').getBoundingClientRect().height)})`)));
await shot("psq-4-after-drag.png");

ws.close(); ch.kill(); process.exit(0);


