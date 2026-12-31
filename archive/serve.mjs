/* 常驻本地预览：带 gzip 和线上同款缓存头，用于人工点检
   用法：node archive/serve.mjs [port]
*/
import { createServer } from "node:http";
import { gzipSync } from "node:zlib";
import { readFileSync, existsSync } from "node:fs";
import { join, extname, dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const PORT = Number(process.argv[2] || 8767);
const MIME = {
  ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8",
  ".css": "text/css; charset=utf-8", ".json": "application/json; charset=utf-8",
  ".svg": "image/svg+xml", ".png": "image/png", ".webp": "image/webp",
  ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".woff2": "font/woff2",
  ".md": "text/markdown; charset=utf-8",
};

createServer((req, res) => {
  const u = new URL(req.url, "http://x");
  let p = decodeURIComponent(u.pathname);
  if (p.endsWith("/")) p += "index.html";
  const fp = join(ROOT, p);
  if (!existsSync(fp)) { res.writeHead(404, { "content-type": "text/plain" }); res.end("404"); return; }
  try {
    const data = readFileSync(fp);
    const mime = MIME[extname(fp).toLowerCase()] || "application/octet-stream";
    const gzOk = /^(text\/|application\/json|image\/svg)/.test(mime) && /gzip/.test(req.headers["accept-encoding"] || "");
    const body = gzOk ? gzipSync(data) : data;
    const h = { "content-type": mime, "content-length": body.length };
    if (gzOk) h["content-encoding"] = "gzip";
    if (/^\/(assets|api)\//.test(p)) h["cache-control"] = "public, max-age=604800";
    else h["cache-control"] = "no-store, no-cache, must-revalidate";
    res.writeHead(200, h);
    res.end(body);
  } catch { res.writeHead(500); res.end("500"); }
}).listen(PORT, process.env.HOST || "127.0.0.1", () => {
  console.log(`preview: http://127.0.0.1:${PORT}/chapters/practice-22.html`);
  if ((process.env.HOST || "") === "0.0.0.0") console.log(`LAN: http://<本机IP>:${PORT}/  （手机同一 Wi-Fi 可访问）`);
});