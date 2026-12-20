/* 单题页引用体检：所有相对 href/src 是否真实存在 */
import { readdirSync, readFileSync, existsSync } from "node:fs";
import { join, resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const dir = join(ROOT, "q");
const files = readdirSync(dir).filter((f) => f.endsWith(".html"));
let refs = 0;
const missing = [];
const byKind = new Map();

for (const f of files) {
  const h = readFileSync(join(dir, f), "utf8");
  for (const m of h.matchAll(/\s(?:href|src)="([^"]*)"/g)) {
    const u = m[1];
    if (!u || /^(https?:|data:|#|mailto:|javascript:)/.test(u)) continue;
    refs++;
    const bare = u.split("#")[0].split("?")[0];
    if (!bare) continue;
    const kind = bare.startsWith("../papers/") ? "paper"
      : bare.startsWith("../chapters/") ? "chapter"
      : bare.startsWith("../assets/") ? "asset"
      : bare.endsWith(".html") ? "q"
      : "other";
    byKind.set(kind, (byKind.get(kind) || 0) + 1);
    const p = resolve(dir, bare);
    if (!existsSync(p)) missing.push(`${f} → ${u}`);
  }
}
console.log(JSON.stringify({
  pagesScanned: files.length,
  refs,
  byKind: Object.fromEntries(byKind),
  missing: missing.length,
  sample: missing.slice(0, 8),
}, null, 1));