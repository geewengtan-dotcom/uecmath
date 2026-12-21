/*
 * 图注双语的唯一判定口径（build.mjs / tools/audit.mjs / tools/check-figcap.mjs 共用）
 *
 * 数据里图注走过两套写法，不要再按「哪个键先出现」猜：
 *   159 条  caption(中) + captionEn(英)
 *    30 条  captionZh(中) + caption(英)
 *
 * 判定以「槽里到底是不是中文」为准：中文槽必须含 CJK，英文槽必须不含 CJK。
 * 这样第三套写法（比如只有 caption、只有 captionEn）不会静默显示错语言，
 * 而是由 tools/check-figcap.mjs 在 CI 上报红。
 *
 * 允许的键只有四个：src / alt / caption / captionZh / captionEn。
 */
const CJK = /[\u4e00-\u9fff]/;

export const hasCJK = (s) => CJK.test(String(s ?? ""));

/* w/h 不是录入字段：build.mjs 与 tools/drill.mjs 从 SVG 的 viewBox 现算出来写进产物，
   用来给 <img> 预留高度。白名单放行，但要求是正整数，别让脏值混进来。 */
export const FIG_KEYS = new Set(["src", "alt", "caption", "captionZh", "captionEn", "w", "h"]);

/** 中文槽：优先 captionZh，其次「含中文的 caption」。都没有就返回空串（由巡检报错）。 */
export const figZh = (f) => {
  if (!f) return "";
  const zh = String(f.captionZh ?? "").trim();
  if (zh) return zh;
  const c = String(f.caption ?? "").trim();
  return hasCJK(c) ? c : "";
};

/** 英文槽：优先 captionEn，其次「不含中文的 caption」，再次 captionZh 时借用 caption。 */
export const figEn = (f) => {
  if (!f) return "";
  const en = String(f.captionEn ?? "").trim();
  if (en) return en;
  const c = String(f.caption ?? "").trim();
  if (c && !hasCJK(c)) return c;
  return "";
};

/** 有没有图注（三种键任意一个非空就算）。 */
export const hasCaption = (f) => !!(f && (String(f.caption ?? "").trim() || String(f.captionZh ?? "").trim() || String(f.captionEn ?? "").trim()));

/**
 * 巡检单条 figure，返回违规原因数组（空数组 = 合格）。
 * 用在 tools/check-figcap.mjs（CI 闸门）与 tools/audit.mjs（报告）。
 */
export const scanFigure = (f, where) => {
  const bad = [];
  if (!hasCaption(f)) return bad;
  for (const k of Object.keys(f)) if (!FIG_KEYS.has(k)) bad.push(`${where} 未知键 fig.${k}`);
  const zh = figZh(f);
  const en = figEn(f);
  if (!zh) bad.push(`${where} 中文槽为空或不是中文（caption=${JSON.stringify(String(f.caption ?? "").slice(0, 40))}）`);
  if (!en) bad.push(`${where} 英文槽为空`);
  if (en && hasCJK(en)) bad.push(`${where} 英文槽含中文：${JSON.stringify(en.slice(0, 40))}`);
  return bad;
};
