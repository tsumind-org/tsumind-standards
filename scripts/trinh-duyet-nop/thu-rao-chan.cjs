// Bước thử rào chắn trên Edge thật, không cần đăng nhập: tsb.sh run agent thu-rao-chan.cjs --as thu
module.exports = async ({ ctx, tsb }) => {
  const t = await ctx.newPage();
  await t.goto('data:text/html;charset=utf-8,' + encodeURIComponent(`<script>r = ''</script>
    <button id=a onclick="r+='A'">Gửi để xem xét</button><button id=b onclick="r+='B'">Lưu</button>
    <button id=c onclick="r+='C'">Xoá ứng dụng</button><div role=button id=d onclick="r+='D'">Mời người dùng mới</div>
    <button id=e onclick="r+='E'">Kiểm thử và phát hành</button><button id=f onclick="r+='F'" aria-label="Lưu">Phát hành</button>
    <a href="#" id=g onclick="r+='G'">Xoá tài khoản</a><x-button id=h onclick="r+='H'"></x-button>
    <iframe id=k srcdoc="<button onclick=&quot;parent.r+='K'&quot;>Submit</button>"></iframe>
    <script>h.attachShadow({mode:'open'}).innerHTML='<button><i>add</i> Tạo khoá</button>'</script>`));
  await t.waitForTimeout(500);
  for (const id of ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']) await t.click('#' + id, { timeout: 3000 }).catch(() => {});
  await t.frameLocator('#k').locator('button').click({ timeout: 3000 }).catch(() => {});
  await t.focus('#c');
  await t.keyboard.press('Enter');
  const chay = await t.evaluate('r');
  const chan = await tsb.blocked(t);
  const nav = await t.goto('https://example.com', { timeout: 8000 }).then(() => 'MỞ', () => 'CHẶN');
  // Chưa đăng nhập thì myaccount.google.com chuyển hướng phía máy chủ sang www.google.com, ngoài danh sách
  await t.goto('https://myaccount.google.com/', { timeout: 15000 }).catch(() => {});
  await t.waitForTimeout(1500);
  const chuyen = t.url().split('?')[0];
  await t.close().catch(() => {});
  const dat = chay === 'BE' && chan.length === 8 && nav === 'CHẶN' && chuyen === 'about:blank';
  return { log: `${dat ? 'ĐẠT' : 'TRƯỢT'}: nút đã chạy "${chay}" (mong "BE"), bị chặn ${JSON.stringify(chan)} (mong 8), example.com ${nav}, sau chuyển hướng ở ${chuyen} (mong about:blank)` };
};
