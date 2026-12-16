#!/usr/bin/env node
/**
 * hang-doi-phe-duyet.mjs - HÀNG ĐỢI PHÊ DUYỆT của chủ dự án (DUY1, ADR-0001). CHỈ ĐỌC.
 *
 * Liệt kê PR đang mở cần chủ dự án duyệt: check "Bảo vệ bản quyền" đỏ, hoặc đang chờ review của team
 * `@tsumind-org/maintainers` (hoặc tên chuyển tiếp `chu-so-huu`) / người trong `nguoi_duyet`, hoặc ruleset báo còn thiếu review (REVIEW_REQUIRED). Với mỗi PR, chạy lại logic cổng chuẩn
 * (templates/ban-quyen/bao-ve-ban-quyen.mjs) trên cấu hình nhánh gốc để in đúng tệp/dòng cần duyệt.
 * Agent chỉ BÁO danh sách này cho chủ dự án (một lần, cuối phiên); KHÔNG BAO GIỜ Approve.
 *
 *   GH_TOKEN=$(gh auth token --user <nhãn>) node scripts/hang-doi-phe-duyet.mjs [--owner <org|user>]... [--json]
 *   Mặc định --owner tsumind-org --owner TsuGameLabs --owner tsumind-tsudev
 *
 * Gọi GitHub qua `gh api` (token do gh tự lo, script không đọc/in token).
 */
import { execFileSync } from 'node:child_process';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const { phanTich, chuanHoaCauHinh } = await import(
  path.join(HERE, '..', 'templates', 'ban-quyen', 'bao-ve-ban-quyen.mjs')
);

const CHECK_NAME = 'Bảo vệ bản quyền';
// GHLINK-MAY: tên team GitHub dùng để lọc người duyệt, không hiện cho người dùng (ADR-0036).
const TEAM_DUYET = new Set(['tsumind-org/maintainers', 'tsumind-org/chu-so-huu']); // chu-so-huu: tên chuyển tiếp (TEN1)
const NGUOI_DUYET_MAC_DINH = new Set(['nguyentrangtinhsu']);

const args = process.argv.slice(2);
const owners = [];
let asJson = false;
for (let i = 0; i < args.length; i++) {
  if (args[i] === '--owner') owners.push(args[++i]);
  else if (args[i] === '--json') asJson = true;
  else if (args[i] === '-h' || args[i] === '--help') {
    console.log('Cách dùng: node scripts/hang-doi-phe-duyet.mjs [--owner <org|user>]... [--json]');
    process.exit(0);
  } else {
    console.error(`Tham số không hiểu: ${args[i]}`);
    process.exit(2);
  }
}
if (!owners.length) owners.push('tsumind-org', 'TsuGameLabs', 'tsumind-tsudev');
for (const o of owners)
  if (!/^[A-Za-z0-9-]+$/.test(o)) {
    console.error(`Tên không hợp lệ: ${o}`);
    process.exit(2);
  }

function gh(argv) {
  return JSON.parse(execFileSync('gh', argv, { encoding: 'utf8', maxBuffer: 64 << 20, stdio: ['ignore', 'pipe', 'pipe'] }));
}

const Q = `query($q: String!, $after: String) {
  search(query: $q, type: ISSUE, first: 50, after: $after) {
    pageInfo { hasNextPage endCursor }
    nodes { ... on PullRequest {
      number title url isDraft reviewDecision
      author { login }
      repository { nameWithOwner defaultBranchRef { name } }
      reviewRequests(first: 20) { nodes { requestedReviewer {
        ... on Team { combinedSlug } ... on User { login } } } }
      commits(last: 1) { nodes { commit { statusCheckRollup { contexts(first: 100) { nodes {
        ... on CheckRun { name status conclusion } } } } } } }
    } }
  }
}`;

function prsOf(owner) {
  const out = [];
  let after = null;
  for (let page = 0; page < 20; page++) {
    const argv = ['api', 'graphql', '-f', `query=${Q}`, '-f', `q=is:pr is:open archived:false user:${owner}`];
    if (after) argv.push('-f', `after=${after}`);
    const s = gh(argv).data.search;
    out.push(...s.nodes.filter((n) => n && n.number));
    if (!s.pageInfo.hasNextPage) break;
    after = s.pageInfo.endCursor;
  }
  return out;
}

const cfgCache = new Map();
function cauHinh(repo, branch) {
  if (!cfgCache.has(repo)) {
    let cfg = null;
    try {
      const c = gh(['api', `repos/${repo}/contents/config/ban-quyen.json?ref=${encodeURIComponent(branch)}`]);
      cfg = chuanHoaCauHinh(JSON.parse(Buffer.from(c.content, 'base64').toString('utf8')));
    } catch {
      cfg = null; // repo không có cổng
    }
    cfgCache.set(repo, cfg);
  }
  return cfgCache.get(repo);
}

const hang = [];
for (const owner of owners) {
  let prs;
  try {
    prs = prsOf(owner);
  } catch (e) {
    console.error(`Bỏ qua ${owner}: không đọc được (${String(e.message).split('\n')[0]})`);
    continue;
  }
  for (const pr of prs) {
    const repo = pr.repository.nameWithOwner;
    const checks = pr.commits.nodes[0]?.commit.statusCheckRollup?.contexts.nodes ?? [];
    const gate = checks.filter((c) => c && c.name === CHECK_NAME);
    const gateDo = gate.some((c) => c.conclusion === 'FAILURE');
    const cfg = cauHinh(repo, pr.repository.defaultBranchRef?.name ?? 'main');
    const nguoi = new Set([...(cfg?.nguoi_duyet ?? []), ...NGUOI_DUYET_MAC_DINH]);
    const choDuyet = pr.reviewRequests.nodes
      .map((n) => n.requestedReviewer?.combinedSlug ?? n.requestedReviewer?.login)
      .filter((x) => x && (TEAM_DUYET.has(x) || nguoi.has(x)));
    const canReview = pr.reviewDecision === 'REVIEW_REQUIRED';
    if (!gateDo && !choDuyet.length && !canReview) continue;
    let lyDo = [];
    if (cfg) {
      const files = gh(['api', '--paginate', '--slurp', `repos/${repo}/pulls/${pr.number}/files?per_page=100`]).flat();
      lyDo = phanTich(files, cfg).reasons;
    }
    hang.push({
      repo,
      so: pr.number,
      tieuDe: pr.title,
      nhap: pr.isDraft,
      tacGia: pr.author?.login ?? '?',
      congDo: gateDo,
      choDuyet,
      canReview,
      lyDo,
      link: `${pr.url}/files`,
    });
  }
}

if (asJson) {
  console.log(JSON.stringify(hang, null, 2));
} else if (!hang.length) {
  console.log(`Hàng đợi phê duyệt trống (${owners.join(', ')}).`);
} else {
  console.log(`# Hàng đợi phê duyệt - ${hang.length} PR (${owners.join(', ')})\n`);
  console.log('| Repo | PR | Tiêu đề | Vì sao | Duyệt tại |');
  console.log('|---|---:|---|---|---|');
  for (const h of hang) {
    const vi = [h.congDo ? 'cổng bản quyền đỏ' : '', h.choDuyet.length ? `chờ ${h.choDuyet.join(', ')}` : '', h.canReview ? 'ruleset cần review' : '']
      .filter(Boolean)
      .join('; ');
    const t = h.tieuDe.replace(/[\\|]/g, '\\$&').replace(/[\r\n]+/g, ' ');
    console.log(`| ${h.repo} | #${h.so}${h.nhap ? ' (nháp)' : ''} | ${t} | ${vi} | ${h.link} |`);
  }
  for (const h of hang.filter((x) => x.lyDo.length)) {
    console.log(`\n${h.repo}#${h.so} - tệp/dòng cần duyệt:`);
    for (const r of h.lyDo.slice(0, 20)) console.log(`  - ${r}`);
    if (h.lyDo.length > 20) console.log(`  - ... và ${h.lyDo.length - 20} mục khác`);
  }
  console.log('\nAgent: chỉ báo danh sách này cho chủ dự án. KHÔNG Approve thay bằng tài khoản duyệt (SECURITY_BASELINE.md 12.5); PR máy này đủ điều kiện thì tự merge (ADR-0002).');
}
