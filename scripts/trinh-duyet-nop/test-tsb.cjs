#!/usr/bin/env node
// Kiểm phần không cần trình duyệt của tsb.cjs (chạy ở CI). Phần cần Edge thật: tsb.sh run agent thu-rao-chan.cjs --as thu.
'use strict';
const { execFileSync } = require('child_process');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { nhayCam, biChan, buocCam, boThamSo, sachLoi, laDangNhap, hostOk, CFG } = require('./tsb.cjs');

let truot = 0;
const ca = (ten, that, mong) => {
  const ok = JSON.stringify(that) === JSON.stringify(mong);
  if (!ok) truot++;
  console.log(`${ok ? 'ĐẠT  ' : 'TRƯỢT'} ${ten}${ok ? '' : `: ${JSON.stringify(that)}, mong ${JSON.stringify(mong)}`}`);
};

for (const n of ['Gửi để xem xét', 'Submit', 'Nộp', 'Xoá ứng dụng', 'Xóa', 'Phát hành', 'Publish now', 'Mời người dùng mới', 'Thêm người dùng', 'Hồ sơ thanh toán', 'Create key', 'Xuất bản',
  'Start rollout to Production', 'Bắt đầu triển khai cho kênh Chính thức', 'Triển khai', 'Save and publish', 'Lưu và xuất bản', 'Gửi để chứng nhận', 'Submit for certification',
  'Create API key', 'Generate key', 'Add client secret', 'Tạo khoá', 'Tạo khóa API', 'Yêu cầu đặt lại khoá tải lên', 'Request upload key reset', 'Add users', 'Yes, delete', 'Pay', 'Buy',
  'person_add Mời người dùng mới', 'add Tạo khoá', 'delete Xoá', 'addTạo khoá', 'person_addMời người dùng', 'Full rollout', 'Halt rollout', 'Withdraw', 'Mời', 'Xoá'.normalize('NFD')])
  ca(`chặn nút "${n}"`, biChan(n), true);
for (const n of ['Gửi', 'Lưu', 'Kiểm thử và phát hành', 'Tiếp theo', 'Sơ đồ trang web', 'Submitted sitemaps', 'OK', 'Thêm từ khoá', 'Add keywords', 'Save', 'add Thêm ảnh', 'Lưu và tiếp tục', 'Payload', 'addThêm ảnh', 'iPhone', 'Next']) ca(`cho nút "${n}"`, biChan(n), false);

const g = CFG.nen_tang.search.allow;
ca('tên miền trong danh sách', hostOk(g, 'https://search.google.com/search-console?x=1'), true);
ca('tên miền giả đuôi', hostOk(g, 'https://search.google.com.example.net/'), false);
ca('tên miền giả đầu', hostOk(g, 'https://xsearch.google.com/'), false);
ca('http thường bị chặn', hostOk(g, 'http://search.google.com/'), false);
ca('nền tảng khác bị chặn', hostOk(g, 'https://play.google.com/'), false);
ca('địa chỉ có tên đăng nhập giả', hostOk(g, 'https://search.google.com@example.net/'), false);
const w = CFG.nen_tang.wdsi;
ca('wdsi: trang nộp và đăng nhập được mở, trang Microsoft khác bị chặn', [w.start, 'https://login.live.com/', 'https://partner.microsoft.com/'].map(u => hostOk(w.allow, u)), [true, true, false]);
ca('nhật ký bỏ tham số', boThamSo('https://accounts.google.com/a?code=x#y'), 'https://accounts.google.com/a');

ca('lỗi Playwright bỏ tham số', sachLoi(new Error('page.goto: net::ERR at https://a.test/b?code=BIMAT#x\nCall log')), 'page.goto: net::ERR at https://a.test/b');
ca('nhận trang đăng nhập', ['https://accounts.google.com/v3/signin?x', 'https://login.live.com/', 'https://search.google.com/', 'about:blank'].map(laDangNhap), [true, true, false, false]);
ca('nhận trang đăng nhập GitHub', ['https://github.com/login?return_to=x', 'https://github.com/sessions/two-factor/app', 'https://github.com/session', 'https://github.com/settings/sessions', 'https://github.com/loginx'].map(laDangNhap), [true, true, true, false, false]);
ca('chặn nút thu hồi', ['Revoke session', 'Revoke', 'Thu hồi'].map(biChan), [true, true, true]);
for (const m of ["ctx.route('**', f)", "ctx.unroute('**')", 'page.screenshot({})', "require('./khac.cjs')", "require('C:/a.cjs')", "require('/a.cjs')", "import('x')"]) ca(`bước dùng ${m} bị từ chối`, !!buocCam(m), true);

ca('bước đọc cookie bị từ chối', buocCam('await ctx.cookies()'), 'cookies(');
ca('bước tắt rào chắn bị từ chối', buocCam('page.evaluate("window.__tsuGuardOn=false")'), '__tsu');
ca('bước chạm ô mật khẩu bị từ chối', !!buocCam("page.fill('input[type=\"password\"]', x)"), true);
ca('bước thường được chạy', buocCam("await page.getByRole('button', { name: 'Gửi' }).click()"), null);

const cong = Object.values(CFG.tai_khoan).map(t => t.port);
ca('mỗi tài khoản một cổng', new Set(cong).size, cong.length);

// Khoá lượt và lệnh xoá: chạy bản chép trong thư mục tạm, không có trình duyệt
const T = fs.mkdtempSync(path.join(os.tmpdir(), 'test-tsb-'));
try {
  for (const f of ['tsb.cjs', 'profiles.json']) fs.copyFileSync(path.join(__dirname, f), path.join(T, f));
  const gia = path.join(T, 'node_modules/playwright-core');
  fs.mkdirSync(gia, { recursive: true });
  fs.writeFileSync(path.join(gia, 'index.js'), `
    const fs = require('fs'), T = ${JSON.stringify(T)};
    exports.chromium = { connectOverCDP: async () => {
      const url = fs.readFileSync(T + '/url.txt', 'utf8'); // không có tệp: như Edge chưa mở
      const pg = { url: () => url, on() {}, evaluate: async () => [], locator: () => ({ count: async () => 0 }), screenshot: async o => fs.writeFileSync(o.path, 'x') };
      pg.frames = () => [pg]; pg.mainFrame = () => pg;
      const ctx = { pages: () => [pg], addInitScript: async () => {}, route: async () => {}, on() {}, unrouteAll: async () => {} };
      return { contexts: () => [ctx], close: async () => {}, newBrowserCDPSession: async () => ({ send: async () => {} }) };
    } };`);
  const chay = (...a) => { try { execFileSync(process.execPath, [path.join(T, 'tsb.cjs'), ...a], { stdio: 'pipe' }); return 0; } catch (e) { return e.status; } };
  const khoa = path.join(T, 'locks/chu-so-huu.json'), hs = path.join(T, 'edge-chu-so-huu');
  const dat = (as, phut) => {
    fs.mkdirSync(path.join(T, 'locks'), { recursive: true });
    fs.mkdirSync(path.join(hs, 'Default'), { recursive: true });
    fs.writeFileSync(khoa, JSON.stringify({ as, nt: 'search', at: new Date(Date.now() - phut * 60000).toISOString() }));
  };
  dat('phien-a', 1);
  ca('phiên khác không chen được', chay('fields', 'chu-so-huu', '--as', 'phien-b'), 2);
  ca('phiên khác không đóng được', [chay('close', 'chu-so-huu', '--as', 'phien-b'), fs.existsSync(hs)], [2, true]);
  ca('không giữ được hồ sơ chủ sở hữu', [chay('close', 'chu-so-huu', '--as', 'phien-a', '--giu'), fs.existsSync(hs)], [2, true]);
  ca('đóng thì xoá hồ sơ và khoá', [chay('close', 'chu-so-huu', '--as', 'phien-a'), fs.existsSync(hs), fs.existsSync(khoa)], [0, false, false]);
  dat('phien-a', 1);
  fs.rmSync(khoa);
  ca('hồ sơ chủ sở hữu sót lại thì không mở', chay('open', 'chu-so-huu', 'search', '--as', 'phien-b'), 2);
  dat('phien-a', 60);
  ca('khoá hết hạn vẫn không mở đè hồ sơ', chay('open', 'chu-so-huu', 'search', '--as', 'phien-b'), 2);
  ca('khoá hết hạn thì phiên khác dọn được', [chay('close', 'chu-so-huu', '--as', 'phien-b'), fs.existsSync(hs)], [0, false]);

  // Trình duyệt giả: trang đăng nhập, và lỗi có tham số trong địa chỉ
  const url = path.join(T, 'url.txt'), anh = path.join(T, 'logs/chu-so-huu/shots');
  const soAnh = () => (fs.existsSync(anh) ? fs.readdirSync(anh).length : 0);
  const chuB = path.join(T, 'b.cjs');
  dat('phien-a', 1);
  fs.writeFileSync(chuB, 'module.exports = async () => ({});');
  fs.writeFileSync(url, 'https://accounts.google.com/v3/signin/challenge?TL=BIMAT');
  for (const l of [['fields'], ['shot'], ['run', chuB]]) ca(`${l[0]} ở trang đăng nhập bị từ chối`, [chay(l[0], 'chu-so-huu', ...l.slice(1), '--as', 'phien-a'), soAnh()], [2, 0]);
  fs.writeFileSync(url, 'https://search.google.com/search-console?a=BIMAT');
  ca('chụp trang thường được', [chay('shot', 'chu-so-huu', '--as', 'phien-a'), soAnh()], [0, 1]);
  fs.writeFileSync(chuB, "module.exports = async () => { throw new Error('page.goto: loi at https://search.google.com/x?code=BIMAT'); };");
  let loi = '';
  try { execFileSync(process.execPath, [path.join(T, 'tsb.cjs'), 'run', 'chu-so-huu', chuB, '--as', 'phien-a'], { stdio: 'pipe' }); } catch (e) { loi = e.status + String(e.stdout) + e.stderr; }
  const nk = fs.readdirSync(path.join(T, 'logs/chu-so-huu')).filter(f => f.endsWith('.jsonl')).map(f => fs.readFileSync(path.join(T, 'logs/chu-so-huu', f), 'utf8')).join('');
  ca('lỗi và nhật ký không có tham số', [loi[0], loi.includes('BIMAT'), nk.includes('page.goto: loi'), nk.includes('BIMAT')], ['1', false, true, false]);
  fs.rmSync(url);

  fs.mkdirSync(path.join(T, 'edge-agent'));
  ca('hồ sơ agent giữ được', [chay('close', 'agent', '--as', 'phien-a', '--giu'), fs.existsSync(path.join(T, 'edge-agent'))], [0, true]);
  ca('tài khoản lạ bị từ chối', chay('close', '../x', '--as', 'phien-a'), 2);
  ca('chưa open thì không chạy', chay('fields', 'agent', '--as', 'phien-a'), 2);
} finally {
  fs.rmSync(T, { recursive: true, force: true });
}
// Không kiểm được ô mật khẩu thì coi là nhạy cảm
const khung = (count, roi = false) => ({ url: () => 'https://search.google.com/', isDetached: () => roi, locator: () => ({ count }) });
const trang = (...f) => ({ url: f[0].url, frames: () => f, mainFrame: () => f[0] });
const loi = async () => { throw new Error('x'); }, khong = async () => 0;
(async () => {
  ca('trang thường được đọc', await nhayCam(trang(khung(khong))), null);
  ca('có ô mật khẩu thì không đọc', !!(await nhayCam(trang(khung(khong), khung(async () => 1)))), true);
  ca('kiểm lỗi thì không đọc', !!(await nhayCam(trang(khung(loi)))), true);
  ca('kiểm treo thì không đọc', !!(await nhayCam(trang(khung(() => new Promise(() => {}))))), true);
  ca('khung con đã gỡ thì bỏ qua', await nhayCam(trang(khung(khong), khung(loi, true))), null);
  console.log(truot ? `TRƯỢT ${truot} ca` : 'ĐẠT hết');
  process.exit(truot ? 1 : 0);
})();
