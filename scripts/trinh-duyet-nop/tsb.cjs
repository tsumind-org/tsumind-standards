#!/usr/bin/env node
// tsb.cjs - agent điều khiển Edge ở hồ sơ RIÊNG để nộp duyệt, có rào chắn. Cách dùng và rào chắn: README.md cùng thư mục.
// Chạy bằng node.exe của Windows qua tsb.sh: WSL ở chế độ NAT không nối được cổng gỡ lỗi 127.0.0.1 của Windows.
'use strict';
const fs = require('fs');
const path = require('path');

const BASE = __dirname;
const CFG = JSON.parse(fs.readFileSync(path.join(BASE, 'profiles.json'), 'utf8'));
const LOCK_TTL_MS = 45 * 60 * 1000;

// Nhãn nút bị chặn. RegExp không cờ `u` coi chữ có dấu là ký tự không thuộc từ, nên dùng (\s|$) thay \b sau chữ có dấu.
const BLOCK = [
  '^(gửi|send)\\s.*(xem xét|duyệt|review)',
  '^(submit|nộp)(\\s|$)',
  '^(xuất bản|publish|huỷ xuất bản|hủy xuất bản|unpublish)(\\s|$)',
  '^(phát hành|bắt đầu phát hành|roll ?out|release to|promote)(\\s|$)',
  '^(xoá|xóa|delete|remove|gỡ bỏ|gỡ)(\\s|$)',
  '^(mời người dùng|gửi lời mời|invite|thêm người dùng|add user)(\\s|$)',
  '(thanh toán|payment|thuế|\\btax\\b|merchant)',
  '^(tạo khoá|tạo khóa|add key|create (new )?key)(\\s|$)',
  '^(vô hiệu hoá|vô hiệu hóa|disable|deactivate)(\\s|$)',
  '^(chuyển quyền sở hữu|transfer)(\\s|$)',
  '^(đóng tài khoản|close account)(\\s|$)',
];
// Lưới an toàn cho sai sót, không phải ranh giới chống người cố tình phá (README mục 3).
const CAM = /__tsu|cookies\(|storageState|localStorage|sessionStorage|indexedDB|type=["'\\]*password|unrouteAll|newCDPSession|newBrowserCDPSession|addInitScript|connectOverCDP|child_process/;

const biChan = nhan => BLOCK.some(r => new RegExp(r, 'i').test(nhan));
const buocCam = ma => (ma.match(CAM) || [null])[0];
const boThamSo = url => url.split(/[?#]/)[0]; // tham số có thể chứa mã đăng nhập: không ghi nhật ký
function hostOk(allow, url) {
  if (/^(about:blank|data:|blob:|chrome-error:|edge:)/.test(url)) return true;
  let u; try { u = new URL(url); } catch { return false; }
  return u.protocol === 'https:' && allow.some(a => u.hostname === a || u.hostname.endsWith('.' + a));
}
function thuMuc(tk) { // chỉ nhận tài khoản đã khai, để lệnh xoá không bao giờ ra ngoài BASE
  if (!Object.hasOwn(CFG.tai_khoan, tk || '')) die(`không có tài khoản "${tk}" (có: ${Object.keys(CFG.tai_khoan).join(', ')})`);
  return path.join(BASE, 'edge-' + tk);
}
function nenTang(nt) {
  if (!Object.hasOwn(CFG.nen_tang, nt || '')) die(`không có nền tảng "${nt}" (có: ${Object.keys(CFG.nen_tang).join(', ')})`);
  return CFG.nen_tang[nt];
}
module.exports = { biChan, buocCam, boThamSo, hostOk, CFG };

function die(m) { console.error('LỖI ' + m); process.exit(2); }
const arg = ten => { const i = process.argv.indexOf(ten); return i > 0 ? process.argv[i + 1] : undefined; };
const stamp = () => new Date().toISOString().replace(/[-:]/g, '').replace(/\..+/, '');
const mk = d => { fs.mkdirSync(d, { recursive: true }); return d; };
const docJson = f => (fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : null);
const khoa = tk => path.join(mk(path.join(BASE, 'locks')), tk + '.json');
function log(tk, rec) {
  const f = path.join(mk(path.join(BASE, 'logs', tk)), stamp().slice(0, 8) + '.jsonl');
  fs.appendFileSync(f, JSON.stringify({ t: new Date().toISOString(), ...rec }) + '\n');
}

// Khoá lượt: mỗi tài khoản một phiên một lúc, kèm nền tảng đang làm.
function giuKhoa(tk, as, nt) {
  if (!as) die('thiếu --as <tên phiên>');
  const l = docJson(khoa(tk));
  if (l && l.as !== as && Date.now() - Date.parse(l.at) < LOCK_TTL_MS) die(`tài khoản "${tk}" đang do phiên ${l.as} giữ. Nhắn phiên đó, không xoá khoá hộ.`);
  const nen = nt || (l && l.as === as && l.nt);
  if (!nen) die(`chưa mở nền tảng nào: chạy open ${tk} <nền tảng> --as ${as}`);
  nenTang(nen);
  fs.writeFileSync(khoa(tk), JSON.stringify({ as, nt: nen, at: new Date().toISOString() }));
  return nen;
}

function maRaoChan(allow) {
  return `(() => {
    window.__tsuGuardOn = true; window.__tsuAllow = ${JSON.stringify(allow)};
    if (window.__tsuGuard) return;
    window.__tsuGuard = true; window.__tsuBlocked = [];
    const BLOCK = ${JSON.stringify(BLOCK)}.map(r => new RegExp(r, 'i'));
    const norm = s => (s || '').replace(/\\s+/g, ' ').trim();
    const stop = ev => {
      if (!window.__tsuGuardOn) return;
      const t = ev.composedPath().find(x => x.nodeType === 1);
      const el = t && t.closest('button,[role=button],[role=menuitem],input[type=submit],input[type=button],material-button');
      if (!el) return;
      const nhan = [el.getAttribute('aria-label'), el.innerText, el.value].map(norm).filter(Boolean);
      const xau = nhan.find(n => BLOCK.some(r => r.test(n)) && !window.__tsuAllow.includes(n));
      if (!xau) return;
      ev.stopImmediatePropagation(); ev.preventDefault();
      if (ev.type === 'click') window.__tsuBlocked.push(xau);
    };
    for (const k of ['pointerdown', 'mousedown', 'pointerup', 'mouseup', 'click']) window.addEventListener(k, stop, true);
  })();`;
}

async function noi(tk) {
  const { chromium } = require('playwright-core');
  try { return await chromium.connectOverCDP(`http://127.0.0.1:${CFG.tai_khoan[tk].port}`, { timeout: 8000 }); } catch { return null; }
}

async function docTruong(page) {
  return page.evaluate(() => {
    const norm = s => (s || '').replace(/\s+/g, ' ').trim();
    const nhan = el => {
      if (el.getAttribute('aria-label')) return el.getAttribute('aria-label');
      const lb = el.getAttribute('aria-labelledby');
      if (lb) return lb.split(/\s+/).map(id => document.getElementById(id)?.innerText || '').join(' ');
      return (el.labels && el.labels[0] && el.labels[0].innerText) || el.placeholder || el.name || '';
    };
    const ra = [];
    document.querySelectorAll('input,textarea,select,[role=checkbox],[role=radio],[role=switch]').forEach(el => {
      const type = el.type || el.getAttribute('role');
      const r = el.getBoundingClientRect();
      if (type === 'hidden' || type === 'password' || /one-time-code|password/.test(el.autocomplete || '') || (!r.width && !r.height)) return;
      const chon = /checkbox|radio|switch/.test(type);
      ra.push({
        label: norm(nhan(el)).slice(0, 160), type, value: chon ? undefined : el.value ?? null,
        checked: chon ? el.checked ?? el.getAttribute('aria-checked') === 'true' : undefined,
        len: !chon && typeof el.value === 'string' ? Array.from(el.value).length : undefined,
      });
    });
    return ra;
  });
}

function mo(tk, nt, as) {
  const dir = thuMuc(tk), p = nenTang(nt);
  giuKhoa(tk, as, nt);
  const exe = ['C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe', 'C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe'].find(f => fs.existsSync(f));
  if (!exe) die('không thấy msedge.exe');
  mk(dir);
  // 127.0.0.1 là mặc định cho cổng gỡ lỗi: không thêm --remote-debugging-address.
  require('child_process').spawn(exe, [`--remote-debugging-port=${CFG.tai_khoan[tk].port}`, `--user-data-dir=${dir}`, '--no-first-run',
    '--no-default-browser-check', '--disable-extensions', '--disable-sync', '--lang=vi', p.start], { detached: true, stdio: 'ignore' }).unref();
  log(tk, { ev: 'open', as, nt });
  console.log(`Đã mở Edge "${tk}" ở ${nt}. Chủ dự án tự đăng nhập trong cửa sổ đó, không lưu mật khẩu.`);
}

// Đóng trình duyệt, xoá hồ sơ (SECURITY_BASELINE 12.14 điểm 3). --giu chỉ cho tài khoản agent khi đủ mọi điều kiện ở mục đó.
async function dong(tk, as, giu) {
  const dir = thuMuc(tk), l = docJson(khoa(tk));
  if (!as) die('thiếu --as <tên phiên>');
  if (giu && tk !== 'agent') die('hồ sơ chủ sở hữu luôn phải xoá, không dùng --giu');
  if (l && l.as !== as) die(`khoá đang thuộc phiên ${l.as}, không phải ${as}`);
  const b = await noi(tk);
  if (b) {
    const s = await b.newBrowserCDPSession();
    await s.send('Browser.close').catch(() => {});
  }
  if (!giu) {
    try { fs.rmSync(dir, { recursive: true, force: true, maxRetries: 20, retryDelay: 200 }); } catch { /* kiểm ngay dưới */ }
    if (fs.existsSync(dir)) die('chưa xoá được hồ sơ, Edge còn mở: đóng cửa sổ rồi chạy lại');
  }
  fs.rmSync(khoa(tk), { force: true });
  log(tk, { ev: 'close', as, giu });
  console.log(giu ? 'Đã đóng Edge, giữ hồ sơ agent.' : `Đã đóng Edge và xoá hồ sơ "${tk}".`);
}

async function lam(cmd, tk, file, as) {
  thuMuc(tk);
  const nt = giuKhoa(tk, as), p = nenTang(nt);
  const fAllow = arg('--allow-file'), allow = fAllow ? JSON.parse(fs.readFileSync(fAllow, 'utf8')) : [];
  let buoc = null;
  if (cmd === 'run') {
    if (!file || !file.endsWith('.cjs')) die('thiếu tệp bước .cjs');
    const bad = buocCam(fs.readFileSync(path.resolve(file), 'utf8'));
    if (bad) die(`tệp bước dùng "${bad}" - không được phép (README mục 3)`);
    buoc = require(path.resolve(file));
  }
  const b = await noi(tk);
  if (!b) die(`không nối được Edge "${tk}": chạy open trước`);
  const ctx = b.contexts()[0], ma = maRaoChan(allow);
  const rec = { ev: cmd, as, nt, step: buoc ? file : null, allow };
  const anh = mk(path.join(BASE, 'logs', tk, 'shots'));
  try {
    await ctx.addInitScript(ma);
    await ctx.route('**/*', r => {
      const q = r.request();
      if (q.isNavigationRequest() && q.frame().parentFrame() === null && !hostOk(p.allow, q.url())) {
        const goc = boThamSo(q.url());
        console.error('CHẶN điều hướng ngoài danh sách: ' + goc);
        log(tk, { ev: 'block-nav', url: goc });
        return r.abort('blockedbyclient');
      }
      return r.continue();
    });
    const cai = pg => { pg.on('domcontentloaded', () => pg.evaluate(ma).catch(() => {})); return pg.evaluate(ma).catch(() => {}); };
    ctx.on('page', async pg => {
      cai(pg);
      await pg.waitForLoadState('domcontentloaded').catch(() => {});
      if (!hostOk(p.allow, pg.url())) await pg.close().catch(() => {});
    });
    await Promise.all(ctx.pages().map(cai));
    const web = ctx.pages().filter(x => /^https:/.test(x.url()) && hostOk(p.allow, x.url()));
    let page = web[web.length - 1] || await ctx.newPage();
    const chup = async duoi => {
      if (await page.locator('input[type=password]').count().catch(() => 1)) { console.log('Trang có ô mật khẩu: không chụp.'); return null; }
      const f = path.join(anh, stamp() + duoi + '.png');
      return page.screenshot({ path: f, timeout: 4000 }).then(() => f, () => null); // cửa sổ bị che thì chụp treo
    };
    if (buoc) {
      rec.truoc = await chup('-truoc');
      const tsb = { fields: () => docTruong(page), blocked: (pg = page) => pg.evaluate('window.__tsuBlocked || []') };
      const kq = (await buoc({ page, ctx, tsb })) || {};
      if (kq.page) page = kq.page;
      if (kq.log !== undefined) console.log(typeof kq.log === 'string' ? kq.log : JSON.stringify(kq.log, null, 1));
    } else if (cmd === 'fields') console.log(JSON.stringify(await docTruong(page), null, 1));
    const chan = await page.evaluate('window.__tsuBlocked || []').catch(() => []);
    if (chan.length) { rec.chan = chan; console.log('ĐÃ CHẶN nút: ' + chan.join(' | ')); process.exitCode = 3; }
    rec.sau = await chup('-sau');
    rec.url = boThamSo(page.url());
    console.log('URL ' + rec.url + '\nẢNH ' + (rec.sau || '(không chụp)'));
  } catch (e) {
    rec.loi = String(e.message).split('\n')[0];
    console.error('LỖI bước: ' + rec.loi);
    process.exitCode = 1;
  } finally {
    log(tk, rec);
    for (const pg of ctx.pages()) await pg.evaluate('window.__tsuGuardOn = false').catch(() => {}); // trả nút cho người dùng bấm tay
    await ctx.unrouteAll({ behavior: 'ignoreErrors' }).catch(() => {});
    await b.close().catch(() => {}); // chỉ ngắt nối, không đóng Edge
  }
}

async function main() {
  const [cmd, tk, x] = process.argv.slice(2), as = arg('--as');
  if (cmd === 'status') {
    for (const t of Object.keys(CFG.tai_khoan)) {
      const l = docJson(khoa(t));
      const giu = l ? `phiên ${l.as}, ${l.nt}, ${Math.round((Date.now() - Date.parse(l.at)) / 60000)} phút trước` : 'trống';
      console.log(`${t}: ${giu}; hồ sơ ${fs.existsSync(thuMuc(t)) ? 'CÒN trên đĩa' : 'không có'}`);
    }
  } else if (cmd === 'open') mo(tk, x, as);
  else if (cmd === 'close') await dong(tk, as, process.argv.includes('--giu'));
  else if (['run', 'fields', 'shot'].includes(cmd)) await lam(cmd, tk, x, as);
  else die('lệnh: open | run | fields | shot | close | status');
}
if (require.main === module) main().catch(e => { console.error('LỖI ' + String(e.message).split('\n')[0]); process.exit(1); });
