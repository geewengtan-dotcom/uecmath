import fs from "fs";

// 选项双语化：把「中文 / English」混排的单字符串改成 {zh,en}
const patches = {
  "2024-hinhua-II": {
    15: { 3: { zh: "不存在", en: "does not exist" } },
  },
  "2026-hinhua-II": {
    1: {
      0: { zh: "$f(x)$ 是奇函数", en: "$f(x)$ is odd" },
      1: { zh: "$f(x)$ 既非奇函数也非偶函数", en: "$f(x)$ is neither even nor odd" },
      2: { zh: "$f(x)$ 是偶函数", en: "$f(x)$ is even" },
      3: { zh: "$f(x)$ 既是奇函数也是偶函数", en: "$f(x)$ is both odd and even" },
    },
    6: {
      0: { zh: "$1$ 弧度", en: "$1$ rad" },
      1: { zh: "$2$ 弧度", en: "$2$ rad" },
      2: { zh: "$3$ 弧度", en: "$3$ rad" },
      3: { zh: "$4$ 弧度", en: "$4$ rad" },
    },
    15: {
      2: {
        zh: "与 $x$ 轴围成的面积 $=2\\displaystyle\\int_{-4}^{0}f(x)\\,dx$",
        en: "Area enclosed with the $x$-axis $=2\\displaystyle\\int_{-4}^{0}f(x)\\,dx$",
      },
      3: {
        zh: "绕 $x$ 轴旋转所得体积 $=2\\pi\\displaystyle\\int_{2}^{8}[f(x)]^{2}\\,dx$",
        en: "Volume from rotating the region about the $x$-axis $=2\\pi\\displaystyle\\int_{2}^{8}[f(x)]^{2}\\,dx$",
      },
    },
  },
  "2026-jitsin-I": {
    6: {
      0: { zh: "$3$ 或 $1$", en: "$3$ or $1$" },
      1: { zh: "$3$ 或 $-1$", en: "$3$ or $-1$" },
      2: { zh: "$-3$ 或 $1$", en: "$-3$ or $1$" },
      3: { zh: "$-3$ 或 $-1$", en: "$-3$ or $-1$" },
    },
    15: {
      0: { zh: "$3$ 或 $-\\dfrac{5}{2}$", en: "$3$ or $-\\dfrac52$" },
      1: { zh: "$-3$ 或 $\\dfrac{5}{2}$", en: "$-3$ or $\\dfrac52$" },
      2: { zh: "$3$ 或 $\\dfrac{5}{2}$", en: "$3$ or $\\dfrac52$" },
      3: { zh: "$-3$ 或 $-\\dfrac{5}{2}$", en: "$-3$ or $-\\dfrac52$" },
    },
  },
  "2026-peihua": {
    17: { 3: { zh: "极限不存在", en: "does not exist" } },
  },
  "2026-tsunjin-I": {
    5: {
      0: { zh: "小明去了吉隆坡", en: "Xiao Ming went to Kuala Lumpur" },
      1: { zh: "小明没去吉隆坡", en: "Xiao Ming did not go to Kuala Lumpur" },
      2: { zh: "小明去了槟城", en: "Xiao Ming went to Penang" },
      3: { zh: "小王去了吉隆坡", en: "Xiao Wang went to Kuala Lumpur" },
    },
    11: { 3: { zh: "以上皆非", en: "None of the above" } },
    12: {
      0: { zh: "$a<\\dfrac13$ 或 $a>2$", en: "$a<\\dfrac13$ or $a>2$" },
      2: { zh: "$a<\\dfrac13$ 或 $a\\ge2$", en: "$a<\\dfrac13$ or $a\\ge2$" },
    },
  },
};

let changed = 0;
for (const [slug, perQ] of Object.entries(patches)) {
  const p = "data/questions-" + slug + ".json";
  const d = JSON.parse(fs.readFileSync(p, "utf8"));
  for (const [no, opts] of Object.entries(perQ)) {
    const q = d.questions.find((x) => x.no === Number(no));
    if (!q) throw new Error(slug + " Q" + no + " not found");
    for (const [i, val] of Object.entries(opts)) {
      const before = q.options[Number(i)];
      if (typeof before !== "string") throw new Error(slug + " Q" + no + " opt" + i + " already object");
      q.options[Number(i)] = val;
      changed++;
      console.log(`${slug} Q${no} ${"ABCD"[i]}  ${before}  ->  ${JSON.stringify(val)}`);
    }
  }
  fs.writeFileSync(p, JSON.stringify(d, null, 2));
}
console.log("patched", changed, "options");