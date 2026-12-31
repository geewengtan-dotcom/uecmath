import { spawn } from "node:child_process";
import fs from "node:fs"; import os from "node:os"; import path from "node:path";
const CHROME = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe";
const profile = fs.mkdtempSync(path.join(os.tmpdir(), "psg-"));
const PORT = 9600 + Math.floor(Math.random()*90);
const ch = spawn(CHROME, ["--headless=new", `--remote-debugging-port=${PORT}`, `--user-data-dir=${profile}`, "--no-first-run", "--disable-gpu", "--hide-scrollbars"], { stdio: "ignore" });
const sleep=(ms)=>new Promise(r=>setTimeout(r,ms));
const wsUrl = await (async()=>{for(let i=0;i<80;i++){try{const l=await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json();const p=l.find(t=>t.type==="page");if(p)return p.webSocketDebuggerUrl;}catch{}await sleep(300);}throw new Error("no devtools");})();
const ws=new WebSocket(wsUrl);let id=0;const pend=new Map();
ws.addEventListener("message",(e)=>{const m=JSON.parse(e.data);if(m.id&&pend.has(m.id)){pend.get(m.id)(m);pend.delete(m.id);}});
await new Promise(r=>ws.addEventListener("open",r));
const send=(m,p={})=>new Promise(res=>{const i=++id;pend.set(i,res);ws.send(JSON.stringify({id:i,method:m,params:p}));});
const ev=async(x)=>{const r=await send("Runtime.evaluate",{expression:x,awaitPromise:true,returnByValue:true});if(r.result?.exceptionDetails)return "ERR:"+(r.result.exceptionDetails.exception?.description||"");return r.result?.result?.value;};
const shot=async(n)=>{const r=await send("Page.captureScreenshot",{format:"png"});fs.writeFileSync(path.join("C:\\Users\\Owner\\.antigravity\\archive",n),Buffer.from(r.result.data,"base64"));};
await send("Page.enable");await send("Runtime.enable");
await send("Emulation.setDeviceMetricsOverride",{width:390,height:844,deviceScaleFactor:1,mobile:true});
await send("Emulation.setTouchEmulationEnabled",{enabled:true,maxTouchPoints:5});
await send("Page.navigate",{url:"http://127.0.0.1:8099/archive/psplit-sample.html"});
await sleep(1600);
await ev(`document.querySelector('.dtrig[data-q="q10"][data-open="sol"]').click();1`); await sleep(700);
const geo = await ev(`(()=>{const w=document.getElementById('work').getBoundingClientRect();return {top:Math.round(w.top),h:Math.round(w.height),clamp:Math.round(w.top+w.height*0.64)}})()`);
console.log("GEO "+JSON.stringify(geo));

const drag = async (targetY, label) => {
  const r = await ev(`(()=>{const b=document.getElementById('split').getBoundingClientRect();return {x:Math.round(b.left+b.width/2),y:Math.round(b.top+b.height/2)}})()`);
  const out = await ev(`(()=>{
    const s=document.getElementById('split'), r=s.getBoundingClientRect();
    const opt={pointerId:1,bubbles:true,cancelable:true,pointerType:'touch',isPrimary:true,clientX:${r.x},clientY:${r.y}};
    s.dispatchEvent(new PointerEvent('pointerdown',opt));
    return 1})()`);
  for (let y = r.y + 40; y <= targetY; y += 40) { await ev(`window.dispatchEvent(new PointerEvent('pointermove',{pointerId:1,bubbles:true,pointerType:'touch',isPrimary:true,clientX:${r.x},clientY:${y}}));1`); }
  await ev(`window.dispatchEvent(new PointerEvent('pointermove',{pointerId:1,bubbles:true,pointerType:'touch',isPrimary:true,clientX:${r.x},clientY:${targetY}}));1`);
  await sleep(120);
  const mid = await ev(`({top:getComputedStyle(document.getElementById('work')).getPropertyValue('--ps-top'),tf:document.querySelector('.right').style.transform,hint:document.querySelector('.pullhint').classList.contains('on')})`);
  await shot(label+"-mid.png");
  await ev(`window.dispatchEvent(new PointerEvent('pointerup',{pointerId:1,bubbles:true,pointerType:'touch',isPrimary:true,clientX:${r.x},clientY:${targetY}}));1`);
  await sleep(700);
  const after = await ev(`({open:document.getElementById('work').classList.contains('open'),rightW:Math.round(document.querySelector('.right').getBoundingClientRect().width),tf:document.querySelector('.right').style.transform,top:getComputedStyle(document.getElementById('work')).getPropertyValue('--ps-top')})`);
  console.log(label+" mid="+JSON.stringify(mid)+" after="+JSON.stringify(after));
};

// A) 往下一小段 30px → 只让位，不收起
await drag(480, "psg-a-small");
// B) 往下 70px → 让位更深，松手弹回
await drag(522, "psg-b-short");
// C) 往下 120px → 松手收起
await drag(572, "psg-c-close");
ws.close(); ch.kill(); process.exit(0);


