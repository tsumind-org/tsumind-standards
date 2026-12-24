#!/usr/bin/env node
/**
 * check-products.mjs - cổng kiểm LỚP BẢN SẮC (tokens/products/*.json),
 * DESIGN_SYSTEM.md mục 1.2.
 *
 * Màu và giao diện website ĐƯỢC trùng giữa các sản phẩm (ADR-0033, ADR-0051); trường website không khai lấy ở
 * tokens/web-default.json. Cổng bắt:
 *   1. Khai thiếu/sai trường (bố cục, bo góc, hoạ tiết, font ngoài danh sách).
 *   2. Bảng nhấn trượt WCAG trên lớp nền chung, kể cả chữ trên mọi điểm của nút gradient.
 *   3. Màu chính trông như nút "Xoá" (quá gần sắc độ danger).
 *   4. Bảng màu dùng chung (tokens/color-presets.json, mục 1.2.0): mỗi mục sinh được bảng đạt WCAG, cách danger; sản phẩm khai
 *      seed.preset thì hue/chroma đúng bảng. KHÔNG bắt trùng màu giữa các sản phẩm.
 */
import { readFileSync, readdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';
import { contrast, gradientContrast, hexToOklch, hueGap } from './color-lib.mjs';
import { palette } from './gen-product-palette.mjs';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const DIR = join(ROOT, 'tokens', 'products');
const base = JSON.parse(readFileSync(join(ROOT, 'tokens', 'design-tokens.json'), 'utf8')).color;
const schema = JSON.parse(readFileSync(join(DIR, 'product.schema.json'), 'utf8'));
const ENUM = (k) => schema.properties[k].enum;

/** Ngưỡng - đổi ở đây thì MUST đổi cùng DESIGN_SYSTEM.md mục 1.2. */
const DANGER_GAP = 15; // độ OKLCH tối thiểu giữa màu chính và danger
// Sàn độ bão hoà (ADR-0016 mục 5): dưới mức này nút chính trông như nút vô hiệu.
const MIN_CHROMA = 0.04;

const ROLES = ['text-link', 'primary', 'primary-hover', 'primary-active', 'on-primary', 'focus-ring', 'accent', 'glow', 'icon-info', 'icon-nav', 'primary-from', 'primary-to', 'primary-shadow', 'highlight'];
const TEXT_BGS = ['bg-base', 'bg-surface', 'bg-subtle', 'bg-hover'];
const STABLE_BGS = ['bg-base', 'bg-surface', 'bg-subtle'];

const errors = [];
const err = (m) => errors.push(m);

const { $comment: _, ...WEB } = JSON.parse(readFileSync(join(ROOT, 'tokens', 'web-default.json'), 'utf8'));
const WEB_KEYS = ['layout', 'shape', 'motif', 'fontDisplay', 'fontMono'];
for (const k of WEB_KEYS) if (!ENUM(k).includes(WEB[k])) err(`web-default.json ${k}="${WEB[k]}" ngoài danh sách: ${ENUM(k).join(', ')}`);
for (const k of Object.keys(WEB)) if (!WEB_KEYS.includes(k)) err(`web-default.json có trường lạ "${k}"`);

const products = readdirSync(DIR)
  .filter((f) => f.endsWith('.json') && !f.endsWith('.schema.json'))
  .map((f) => ({ file: f, ...WEB, ...JSON.parse(readFileSync(join(DIR, f), 'utf8')) }));

for (const p of products) {
  const at = `${p.file}:`;
  if (p.file !== `${p.id}.json`) err(`${at} tên tệp phải là ${p.id}.json`);
  if (!/^[a-z][a-z0-9-]*$/.test(p.id || '')) err(`${at} id "${p.id}" phải chữ thường a-z0-9-`);
  for (const k of Object.keys(p)) if (k !== 'file' && !(k in schema.properties)) err(`${at} trường lạ "${k}" - gõ nhầm tên thì sản phẩm âm thầm nhận giao diện chung`);
  for (const k of schema.required) if (p[k] === undefined) err(`${at} thiếu trường ${k}`);
  for (const k of WEB_KEYS) {
    if (!ENUM(k).includes(p[k])) err(`${at} ${k}="${p[k]}" ngoài danh sách: ${ENUM(k).join(', ')}`);
  }
  if (p.chroma !== undefined && (typeof p.chroma !== 'number' || !(p.chroma >= MIN_CHROMA))) err(`${at} chroma ${JSON.stringify(p.chroma)} phải là số >= ${MIN_CHROMA} (sàn ADR-0016 mục 5)`);
  for (const theme of ['light', 'dark']) {
    const c = p.colors?.[theme] || {};
    const keys = Object.keys(c);
    if (keys.join('|') !== ROLES.join('|')) err(`${at} colors.${theme} phải đủ và đúng thứ tự: ${ROLES.join(', ')}`);
    if (keys.length !== ROLES.length) continue;
    const m = { ...base[theme], ...c };
    const need = (fg, bgs, min, what) => {
      const worst = Math.min(...bgs.map((b) => contrast(m[fg], m[b])));
      if (worst < min) err(`${at} ${theme} ${fg} ${worst.toFixed(2)} < ${min} (${what})`);
    };
    need('text-link', TEXT_BGS, 4.5, 'liên kết');
    need('accent', TEXT_BGS, 4.5, 'nhấn phụ dùng cả cho chữ');
    need('focus-ring', STABLE_BGS, 3.0, 'WCAG 1.4.11');
    need('icon-info', STABLE_BGS, 3.0, 'biểu tượng, WCAG 1.4.11');
    need('icon-nav', STABLE_BGS, 3.0, 'biểu tượng, WCAG 1.4.11');
    for (const bg of ['primary', 'primary-hover', 'primary-active']) {
      const r = contrast(m['on-primary'], m[bg]);
      if (r < 4.5) err(`${at} ${theme} on-primary/${bg} ${r.toFixed(2)} < 4.5`);
    }
    const grad = gradientContrast(m['on-primary'], m['primary-from'], m['primary-to']);
    if (grad < 4.5) err(`${at} ${theme} on-primary trên nút gradient ${grad.toFixed(2)} < 4.5`);
    for (const k of ['primary', 'primary-from', 'primary-to']) {
      const g = hueGap(hexToOklch(m[k]).H, hexToOklch(m.danger).H);
      if (g < DANGER_GAP) err(`${at} ${theme} ${k} cách danger ${g.toFixed(0)}° < ${DANGER_GAP}° - nút chính sẽ trông như nút Xoá`);
    }
  }
  if (!p.locked && p.colors?.light) {
    const want = palette(p.hue, p.chroma);
    if (JSON.stringify(want) !== JSON.stringify(p.colors)) err(`${at} colors lệch bản sinh - chạy: node scripts/gen-product-palette.mjs ${p.id}`);
  }
}

// Bảng màu dùng chung (mục 1.2.0): mục nào cũng phải dùng được ngay cho mọi sản phẩm.
const presets = JSON.parse(readFileSync(join(ROOT, 'tokens', 'color-presets.json'), 'utf8')).presets;
for (const [id, q] of Object.entries(presets)) {
  if (!/^[a-z][a-z0-9-]*$/.test(id) || typeof q.ten !== 'string' || typeof q.hue !== 'number' || typeof q.chroma !== 'number') {
    err(`color-presets.json ${id}: cần id chữ thường, ten, hue, chroma`);
    continue;
  }
  if (q.chroma < MIN_CHROMA) err(`color-presets.json ${id}: chroma ${q.chroma} < ${MIN_CHROMA}`);
  let pal;
  try { pal = palette(q.hue, q.chroma); } catch (e) { err(`color-presets.json ${id}: ${e.message}`); continue; }
  for (const theme of ['light', 'dark']) {
    for (const k of ['primary', 'primary-from', 'primary-to']) {
      const g = hueGap(hexToOklch(pal[theme][k]).H, hexToOklch(base[theme].danger).H);
      if (g < DANGER_GAP) err(`color-presets.json ${id} ${theme} ${k} cách danger ${g.toFixed(0)}° < ${DANGER_GAP}°`);
    }
    const grad = gradientContrast(pal[theme]['on-primary'], pal[theme]['primary-from'], pal[theme]['primary-to']);
    if (grad < 4.5) err(`color-presets.json ${id} ${theme} on-primary trên gradient ${grad.toFixed(2)} < 4.5`);
  }
}
for (const p of products) {
  const id = p.seed?.preset;
  if (!id) continue;
  const q = presets[id];
  if (!q) err(`${p.file}: seed.preset "${id}" không có trong tokens/color-presets.json`);
  else if (p.hue !== q.hue || p.chroma !== q.chroma) err(`${p.file}: seed.preset "${id}" cần hue ${q.hue}, chroma ${q.chroma} (đang ${p.hue}/${p.chroma})`);
}

for (const p of products) {
  if (p.supersededBy && !products.some((q) => q.id === p.supersededBy)) err(`${p.file}: supersededBy "${p.supersededBy}" không có tệp kế nhiệm`);
}

// Danh bạ ở DESIGN_SYSTEM.md mục 1.2 là bản người đọc - lệch JSON là tài liệu nói sai.
const doc = readFileSync(join(ROOT, 'docs', 'DESIGN_SYSTEM.md'), 'utf8');
for (const p of products) {
  const row = doc.split('\n').find((l) => l.startsWith(`| \`${p.id}\` |`));
  const want = `\`${p.colors?.dark?.primary}\` / \`${p.colors?.light?.primary}\` | ${p.layout} | ${p.shape} | ${p.motif} | ${p.fontDisplay} | ${p.fontMono} |`;
  if (!row || !row.includes(` | ${p.hue} | `) || !row.endsWith(want)) err(`DESIGN_SYSTEM.md mục 1.2 thiếu hoặc lệch dòng của ${p.id} (cần: ...| ${p.hue} | ${want})`);
}

if (errors.length) {
  for (const e of errors) console.error(`LỖI: ${e}`);
  console.error(`\n${errors.length} lỗi ở lớp bản sắc sản phẩm (DESIGN_SYSTEM.md mục 1.2).`);
  process.exit(1);
}
console.log(`OK: ${products.length} sản phẩm - đạt WCAG (kể cả nút gradient), khai đúng danh mục.`);
