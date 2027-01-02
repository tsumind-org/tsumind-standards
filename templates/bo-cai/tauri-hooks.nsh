; Khuôn hook NSIS cho Tauri 2 (PACKAGING.md mục 3.3), gốc từ Tsu Guard, đối chiếu mẫu của Tauri CLI 2.13.1.
; Khai ở bundle.windows.nsis.installerHooks. Nâng CLI thì đối chiếu lại tên macro/hàm trong installer.nsi:
; NSIS_HOOK_PREFINISHPAGE, NSIS_HOOK_POSTINSTALL, MUI_FINISHPAGE_RUN_FUNCTION.

; Phông Segoe UI thay Tahoma/MS Shell Dlg của NSIS (chữ đậm dính nhau, dấu lệch).
SetFont "Segoe UI" 9

; Bỏ màn chọn thư mục: còn màn chào, nhóm Start (nút "Cài đặt"), màn cuối = 3 lần bấm. Cài chỗ khác thì chạy bộ cài kèm /D=...
; Mẫu đã nạp MUI2 trước tệp này nên ghi đè được. Macro mới phải bỏ CUSTOMFUNCTION_PRE, nếu không màn kế khai trùng và makensis dừng.
; Không bỏ màn nhóm Start: lối tắt lấy tên thư mục từ màn đó.
!macroundef MUI_PAGE_DIRECTORY
!macro MUI_PAGE_DIRECTORY
  !undef MUI_PAGE_CUSTOMFUNCTION_PRE
!macroend

; Chỉ cần macro này khi phần mềm chạy ở khay: màn cuối mở cửa sổ chính thay vì chỉ nạp xuống khay.
; Hàm PHẢI nằm trong macro: Tauri nạp tệp này TRƯỚC khi định nghĩa MAINBINARYNAME. Để ngoài thì biên dịch vẫn xanh
; nhưng nút mở chạy một tệp không tồn tại.
!macro NSIS_HOOK_PREFINISHPAGE
  !ifndef MAINBINARYNAME
    !error "MAINBINARYNAME chưa được định nghĩa: mẫu NSIS của Tauri đã đổi, xem lại hooks.nsh"
  !endif
  Function RunMainBinaryOpenWindow
    nsis_tauri_utils::RunAsUser "$INSTDIR\${MAINBINARYNAME}.exe" "--open"
  FunctionEnd
  !undef MUI_FINISHPAGE_RUN_FUNCTION
  !define MUI_FINISHPAGE_RUN_FUNCTION RunMainBinaryOpenWindow
!macroend

; Chép xong tự sang màn cuối, bớt một lần bấm. Lỗi thì Abort vẫn giữ trang lại.
!macro NSIS_HOOK_POSTINSTALL
  SetAutoClose true
!macroend
