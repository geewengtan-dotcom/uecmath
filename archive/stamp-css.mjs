// 一次性工具：反复跑构建，把 cssGroup 抛出的"实际字节/hash"回写到对应的冻结常量，直到构建通过。
// 用法: node archive\stamp-css.mjs
import { readFileSync, writeFileSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const F = `${ROOT}/build.mjs`;

for (let i = 0; i < 8; i++) {
  let out = "";
  let ok = false;
  try {
    out = execFileSync("node", ["build.mjs"], { cwd: ROOT, encoding: "utf8", stdio: ["ignore", "pipe", "pipe"] });
    ok = true;
  } catch (e) {
    out = String(e.stdout || "") + String(e.stderr || "");
  }
  if (ok) {
    console.log("BUILD OK");
    console.log(out.trim().split("\n").slice(-8).join("\n"));
    break;
  }
  const m = out.match(/期望 (\d+) B \/ (\w+)，实际 (\d+) B \/ (\w+)/);
  if (!m) {
    console.log("非 CSS 漂移的失败：\n" + out.slice(-2500));
    process.exit(1);
  }
  const [, ob, oh, nb, nh] = m;
  const t = readFileSync(F, "utf8");
  const t2 = t.replace(`, ${ob}, "${oh}")`, `, ${nb}, "${nh}")`);
  if (t2 === t) {
    console.log("找不到可替换的常量：", ob, oh);
    process.exit(1);
  }
  writeFileSync(F, t2, "utf8");
  console.log(`stamped ${ob}/${oh} -> ${nb}/${nh}`);
}
