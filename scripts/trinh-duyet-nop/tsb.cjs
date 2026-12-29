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
  '^(gửi|send)\\s.*(xem xét|duyệt|review|chứng nhận|certification)',
  '^(submit|nộp)(\\s|$)',
  '^(xuất bản|publish|huỷ xuất bản|hủy xuất bản|unpublish)(\\s|$)',
  '^((bắt đầu )?(phát hành|triển khai)|(start )?roll ?out|release to|promote)(\\s|$)',
  '^(full|halt|pause|resume|staged)\\s(roll ?out|release)(\\s|$)',
  '^(withdraw|rút lại|mời$)(\\s|$)',
  '^(save|lưu)\\s(and|và|&)\\s(publish|submit|send|xuất bản|phát hành|gửi|nộp)',
  '^(yes|có|vâng|ok|đồng ý),?\\s.*(delete|remove|publish|submit|xoá|xóa|gỡ|xuất bản|phát hành|gửi)',
  '^(xoá|xóa|delete|remove|gỡ bỏ|gỡ)(\\s|$)',
  '^(mời người dùng|gửi lời mời|invite|thêm người dùng|add (new )?(users?|people|members?))(\\s|$)',
  '(thanh toán|payment|thuế|\\btax\\b|merchant)',
  '^(pay|buy|mua|trả tiền)(\\s|$)',
  '^(tạo|thêm|create|generate|add|new)\\s(.{0,30}\\s)?((?<!từ )kho[áa]|(?<!từ )khóa|keys?|secrets?)(\\s|$)',
  '^(yêu cầu|request|đặt lại|reset)\\s(.*\\s)?(khoá|khóa|key)(\\s|$)',
  '^(vô hiệu hoá|vô hiệu hóa|disable|deactivate)(\\s|$)',
  '^(chuyển quyền sở hữu|transfer)(\\s|$)',
  '^(đóng tài khoản|close account)(\\s|$)',
  '^(thu hồi|revoke)(\\s|$)',
];
// Lưới an toàn cho sai sót, không phải ranh giới chống người cố tình phá (README mục 3).
const CAM = /__tsu|\.route\(|unroute|\.screenshot\(|import\(|require\(\s*["'`](\.|[\\/]|[A-Za-z]:)|cookies\(|storageState|localStorage|sessionStorage|indexedDB|type=["'\\]*password|newCDPSession|newBrowserCDPSession|addInitScript|connectOverCDP|child_process/;

// Chữ của phông biểu tượng (person_add, add...) đứng trước nhãn, có khi dính liền: so cả khi bỏ chữ đó. Hàm này chạy cả trong trang.
const khop = (ds, n) => ds.some(r => r.test(n) || r.test(n.replace(/^[a-z]+(_[a-z0-9]+)* /, '')) || r.test(n.replace(/^[a-z]+(_[a-z0-9]+)*(?=\p{Lu})/u, '')));
const biChan = nhan => khop(BLOCK.map(r => new RegExp(r, 'i')), nhan.normalize('NFC'));
const buocCam = ma => (ma.match(CAM) || [null])[0];
const boThamSo = url => url.split(/[?#]/)[0]; // tham số có thể chứa mã đăng nhập: không ghi nhật ký
const sachLoi = e => String(e.message).split('\n')[0].replace(/https?:\/\/[^\s"'<>]+/g, boThamSo); // lỗi Playwright chép cả địa chỉ
// Trang đăng nhập có mật khẩu, mã xác minh ở ô thường: không đọc, không chụp, không chạy bước nào ở đó.
const DANG_NHAP = ['accounts.google.com', 'accounts.google.com.vn', 'myaccount.google.com', 'gds.google.com', 'login.live.com', 'login.microsoftonline.com', 'account.live.com'];
// GitHub đăng nhập và xác minh ngay trên github.com nên nhận theo đường dẫn; trang hỏi lại mật khẩu ở địa chỉ khác do nhayCam chặn chụp.
const GH_DANG_NHAP = /^\/(login|session|sessions|password_reset|account_verifications)(\/|$)/;
const laDangNhap = url => { try { const u = new URL(url); return DANG_NHAP.includes(u.hostname) || (u.hostname === 'github.com' && GH_DANG_NHAP.test(u.pathname)); } catch { return false; } };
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
module.exports = { nhayCam, biChan, buocCam, boThamSo, sachLoi, laDangNhap, hostOk, CFG };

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

const conHan = l => Date.now() - Date.parse(l.at) < LOCK_TTL_MS;
// Khoá lượt: mỗi tài khoản một phiên một lúc, kèm nền tảng đang làm.
function giuKhoa(tk, as, nt) {
  if (!as) die('thiếu --as <tên phiên>');
  const l = docJson(khoa(tk));
  if (l && l.as !== as && conHan(l)) die(`tài khoản "${tk}" đang do phiên ${l.as} giữ. Nhắn phiên đó, không xoá khoá hộ.`);
  const nen = nt || (l && l.as === as && l.nt);
  if (!nen) die(`chưa mở nền tảng nào: chạy open ${tk} <nền tảng> --as ${as}`);
  nenTang(nen);
  const cuaMinh = l && l.as === as;
  // Dọn tệp .cu mà một tiến trình chết giữa chừng để lại (ctime là lúc bị dời, không phải lúc tạo khoá).
  const goc = path.basename(khoa(tk));
  for (const f of fs.readdirSync(path.dirname(khoa(tk))).filter(x => x.startsWith(goc + '.') && x.endsWith('.cu'))) {
    const p = path.join(path.dirname(khoa(tk)), f);
    try { if (Date.now() - fs.statSync(p).ctimeMs > 60000) fs.rmSync(p, { force: true }); } catch { /* phiên khác vừa dọn */ }
  }
  if (l && !cuaMinh) {
    // Dời khoá hết hạn sang tên riêng rồi đối chiếu: phiên khác vừa thay khoá thì trả lại và dừng.
    const cu = `${khoa(tk)}.${process.pid}.cu`;
    try { fs.renameSync(khoa(tk), cu); } catch { die(`phiên khác vừa giữ tài khoản "${tk}"`); }
    const d = docJson(cu);
    const dung = d && d.as === l.as && d.at === l.at;
    if (!dung) try { fs.linkSync(cu, khoa(tk)); } catch { /* đã có khoá mới hơn */ }
    fs.rmSync(cu, { force: true });
    if (!dung) die(`phiên khác vừa giữ tài khoản "${tk}"`);
  }
  try { fs.writeFileSync(khoa(tk), JSON.stringify({ as, nt: nen, at: new Date().toISOString() }), { flag: cuaMinh ? 'w' : 'wx' }); } catch (e) {
    if (e.code === 'EEXIST') die(`phiên khác vừa giữ tài khoản "${tk}"`);
    throw e;
  }
  return nen;
}

function maRaoChan(allow) {
  return `(() => {
    window.__tsuGuardOn = true; window.__tsuAllow = ${JSON.stringify(allow)};
    if (window.__tsuGuard) return;
    window.__tsuGuard = true; window.__tsuBlocked = [];
    const khop = ${khop}, BLOCK = ${JSON.stringify(BLOCK)}.map(r => new RegExp(r, 'i'));
    const norm = s => (s || '').replace(/\\s+/g, ' ').trim().normalize('NFC');
    const NUT = 'button,a,[role=button],[role=link],[role=menuitem],input[type=submit],input[type=button]';
    const stop = ev => {
      if (!window.__tsuGuardOn) return;
      const phim = ev.type.startsWith('key');
      if (phim && ev.key !== 'Enter' && ev.key !== ' ') return;
      const nut = ev.composedPath().filter(x => x.nodeType === 1 && (x.matches(NUT) || x.localName.endsWith('-button')));
      const nhan = nut.flatMap(el => [el.getAttribute('aria-label'), el.innerText, el.value]).filter(x => typeof x === 'string').map(norm).filter(Boolean);
      const xau = nhan.find(n => khop(BLOCK, n) && !window.__tsuAllow.includes(n));
      if (!xau) return;
      ev.stopImmediatePropagation(); ev.preventDefault();
      if (ev.type === 'click' || ev.type === 'keydown') window.__tsuBlocked.push(xau);
    };
    for (const k of ['pointerdown', 'mousedown', 'pointerup', 'mouseup', 'click', 'keydown', 'keypress']) window.addEventListener(k, stop, true);
  })();`;
}

async function noi(tk) {
  const { chromium } = require('playwright-core');
  try { return await chromium.connectOverCDP(`http://127.0.0.1:${CFG.tai_khoan[tk].port}`, { timeout: 8000 }); } catch { return null; }
}

// Chạy trong mọi khung của trang; khung treo hoặc vừa mất thì bỏ qua sau 3 giây.
async function moiKhung(pg, ma) {
  const kq = await Promise.all(pg.frames().map(f => {
    let hen;
    const het = new Promise(r => { hen = setTimeout(r, 3000); });
    return Promise.race([f.evaluate(ma).catch(() => undefined), het]).finally(() => clearTimeout(hen));
  }));
  return kq.flat().filter(x => x !== undefined && x !== null);
}
const daChan = pg => moiKhung(pg, 'window.__tsuBlocked || []');

// Lý do không được đọc, chụp trang này; null là được.
async function nhayCam(pg) {
  if (laDangNhap(pg.url())) return 'trang đăng nhập';
  for (const f of pg.frames()) {
    if (f !== pg.mainFrame() && laDangNhap(f.url())) {
      const o = await f.frameElement().then(e => e.boundingBox()).catch(() => null);
      if (o && o.width > 50 && o.height > 50) return 'trang có khung đăng nhập';
    }
    let hen;
    const het = new Promise(r => { hen = setTimeout(r, 3000, -1); });
    const n = await Promise.race([f.locator('input[type=password],input[autocomplete*=password],input[autocomplete=one-time-code]').count().catch(() => -1), het]);
    clearTimeout(hen);
    if (n > 0) return 'trang có ô mật khẩu hoặc mã xác minh';
    // Không kiểm được thì coi là nhạy cảm; khung con đã bị gỡ thì bỏ qua.
    if (n < 0 && !(f !== pg.mainFrame() && f.isDetached())) return 'không kiểm được ô mật khẩu trong trang';
  }
  return null;
}

async function docTruong(page) {
  const vi = await nhayCam(page);
  if (vi) throw new Error(`không đọc ô nhập: ${vi}`);
  return moiKhung(page, () => {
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
  const l = docJson(khoa(tk));
  if (tk !== 'agent' && fs.existsSync(dir) && !(l && l.as === as) && !(l && conHan(l))) die(`hồ sơ "${tk}" của phiên trước còn trên đĩa: chạy close ${tk} --as ${as || '<tên phiên>'} rồi mở lại`);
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

function xoaCu(d, ngay) {
  if (!fs.existsSync(d)) return;
  for (const e of fs.readdirSync(d, { withFileTypes: true })) {
    const f = path.join(d, e.name);
    if (e.isFile() && Date.now() - fs.statSync(f).mtimeMs > ngay * 86400000) fs.rmSync(f, { force: true });
  }
}

// Đóng trình duyệt, xoá hồ sơ (SECURITY_BASELINE 12.14 điểm 3). --giu chỉ cho tài khoản agent khi đủ mọi điều kiện ở mục đó.
async function dong(tk, as, giu) {
  const dir = thuMuc(tk), l = docJson(khoa(tk));
  if (!as) die('thiếu --as <tên phiên>');
  if (giu && tk !== 'agent') die('hồ sơ chủ sở hữu luôn phải xoá, không dùng --giu');
  if (l && l.as !== as && conHan(l)) die(`khoá đang thuộc phiên ${l.as}, không phải ${as}`);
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
  xoaCu(path.join(BASE, 'logs', tk, 'shots'), 7);
  xoaCu(path.join(BASE, 'logs', tk), 90);
  xoaCu(path.join(BASE, 'steps'), 1);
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
  const dangMo = ctx.pages().filter(x => /^https:/.test(x.url()) && hostOk(p.allow, x.url())), web = dangMo.filter(x => !laDangNhap(x.url()));
  if (dangMo.length && !web.length) die('đang ở trang đăng nhập: chờ chủ dự án đăng nhập xong rồi chạy lại');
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
    const cai = pg => {
      pg.on('domcontentloaded', () => moiKhung(pg, ma));
      pg.on('framenavigated', f => { // chuyển hướng phía máy chủ không đi qua route ở trên
        if (f !== pg.mainFrame() || hostOk(p.allow, f.url())) return;
        const goc = boThamSo(f.url());
        console.error('CHẶN chuyển hướng ngoài danh sách: ' + goc);
        log(tk, { ev: 'block-redirect', url: goc });
        pg.goto('about:blank').catch(() => {});
      });
      return moiKhung(pg, ma);
    };
    ctx.on('page', async pg => {
      cai(pg);
      await pg.waitForLoadState('domcontentloaded').catch(() => {});
      if (!hostOk(p.allow, pg.url())) await pg.close().catch(() => {});
    });
    await Promise.all(ctx.pages().map(cai));
    await Promise.all(ctx.pages().map(pg => moiKhung(pg, 'void (window.__tsuBlocked = [])'))); // chỉ báo nút bị chặn ở lần chạy này
    let page = web[web.length - 1] || await ctx.newPage();
    const chup = async duoi => {
      const vi = await nhayCam(page);
      if (vi) { console.log(`Không chụp: ${vi}.`); return null; }
      const f = path.join(anh, stamp() + duoi + '.png');
      if (!(await page.screenshot({ path: f, timeout: 4000 }).then(() => true, () => false))) return null; // cửa sổ bị che thì chụp treo
      if (!(await nhayCam(page))) return f;
      fs.rmSync(f, { force: true }); // trang đổi sang đăng nhập trong lúc chụp
      return null;
    };
    if (buoc) {
      rec.truoc = await chup('-truoc');
      const tsb = { fields: () => docTruong(page), blocked: (pg = page) => daChan(pg), shot: () => chup('-buoc') };
      const kq = (await buoc({ page, ctx, tsb })) || {};
      if (kq.page) page = kq.page;
      if (kq.log !== undefined) console.log(typeof kq.log === 'string' ? kq.log : JSON.stringify(kq.log, null, 1));
    } else if (cmd === 'fields') console.log(JSON.stringify(await docTruong(page), null, 1));
    const chan = (await Promise.all(ctx.pages().map(daChan))).flat();
    if (chan.length) { rec.chan = chan; console.log('ĐÃ CHẶN nút: ' + chan.join(' | ')); process.exitCode = 3; }
    rec.sau = await chup('-sau');
    rec.url = boThamSo(page.url());
    console.log('URL ' + rec.url + '\nẢNH ' + (rec.sau || '(không chụp)'));
  } catch (e) {
    rec.loi = sachLoi(e);
    console.error('LỖI bước: ' + rec.loi);
    process.exitCode = 1;
  } finally {
    log(tk, rec);
    for (const pg of ctx.pages()) await moiKhung(pg, 'void (window.__tsuGuardOn = false)'); // trả nút cho người dùng bấm tay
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
if (require.main === module) main().catch(e => { console.error('LỖI ' + sachLoi(e)); process.exit(1); });
