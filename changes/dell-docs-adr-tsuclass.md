muc: minor

- ADR-0071 (chủ dự án duyệt 02/01/2027, phiếu XD-0122): website lớp học TsuClass được có tài khoản giáo viên và giữ dữ liệu lớp ở máy chủ. Đăng nhập bằng Google hoặc mã gửi qua email, chỉ email đã được cấp quyền mới vào được, không bắt buộc passkey hay MFA.
- `check-network-egress.sh`: thêm `"kind": "class-web"`, duyệt từng máy chủ theo bảng mục 4 ADR-0071; cấm trang gọi thẳng máy chủ bên thứ ba và nhúng script đăng nhập của Google.
- `PRODUCT_POLICY.md` v8.5.0, `AUTH_AND_ACCOUNT.md` v5.3.0, `CONTROL_PLANE.md`, `LEGAL_COMPLIANCE.md`, `AGENTS.md`, ADR-0008: thêm ngoại lệ này vào danh sách.
