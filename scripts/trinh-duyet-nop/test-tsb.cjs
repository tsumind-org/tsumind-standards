#!/usr/bin/env node
// Kiểm phần không cần trình duyệt của tsb.cjs (chạy ở CI). Phần cần Edge thật: tsb.sh run agent thu-rao-chan.cjs --as thu.
'use strict';
const { execFileSync } = require('child_process');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { biChan, buocCam, boThamSo, hostOk, CFG } = require('./tsb.cjs');

let truot = 0;
const ca = (ten, that, mong) => {
  const ok = JSON.stringify(that) === JSON.stringify(mong);
  if (!ok) truot++;
  console.log(`${ok ? 'ĐẠT  ' : 'TRƯỢT'} ${ten}${ok ? '' : `: ${JSON.stringify(that)}, mong ${JSON.stringify(mong)}`}`);
};

for (const n of ['Gửi để xem xét', 'Submit', 'Nộp', 'Xoá ứng dụng', 'Xóa', 'Phát hành', 'Publish now', 'Mời người dùng mới', 'Thêm người dùng', 'Hồ sơ thanh toán', 'Create key', 'Xuất bản'])
  ca(`chặn nút "${n}"`, biChan(n), true);
for (const n of ['Gửi', 'Lưu', 'Kiểm thử và phát hành', 'Tiếp theo', 'Sơ đồ trang web', 'Submitted sitemaps', 'OK']) ca(`cho nút "${n}"`, biChan(n), false);

const g = CFG.nen_tang.search.allow;
ca('tên miền trong danh sách', hostOk(g, 'https://search.google.com/search-console?x=1'), true);
ca('tên miền giả đuôi', hostOk(g, 'https://search.google.com.example.net/'), false);
ca('tên miền giả đầu', hostOk(g, 'https://xsearch.google.com/'), false);
ca('http thường bị chặn', hostOk(g, 'http://search.google.com/'), false);
ca('nền tảng khác bị chặn', hostOk(g, 'https://play.google.com/'), false);
ca('địa chỉ có tên đăng nhập giả', hostOk(g, 'https://search.google.com@example.net/'), false);
ca('nhật ký bỏ tham số', boThamSo('https://accounts.google.com/a?code=x#y'), 'https://accounts.google.com/a');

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
  fs.writeFileSync(path.join(gia, 'index.js'), 'exports.chromium = { connectOverCDP: async () => { throw new Error("khong co"); } };');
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
  fs.mkdirSync(path.join(T, 'edge-agent'));
  ca('hồ sơ agent giữ được', [chay('close', 'agent', '--as', 'phien-a', '--giu'), fs.existsSync(path.join(T, 'edge-agent'))], [0, true]);
  ca('tài khoản lạ bị từ chối', chay('close', '../x', '--as', 'phien-a'), 2);
  ca('chưa open thì không chạy', chay('fields', 'agent', '--as', 'phien-a'), 2);
} finally {
  fs.rmSync(T, { recursive: true, force: true });
}
console.log(truot ? `TRƯỢT ${truot} ca` : 'ĐẠT hết');
process.exit(truot ? 1 : 0);
