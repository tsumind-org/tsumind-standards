; Khuôn bộ cài Windows theo người dùng (Inno Setup 6), PACKAGING.md mục 3.3, INSTALL_LOCATIONS.md mục 3.
; Chép vào packaging\windows\<ten>.iss, lưu UTF-8 CÓ BOM, rồi thay mọi chỗ @...@.
; Ba lần bấm: "Cài đặt", (chờ tiến độ), "Hoàn tất". Không thêm màn nào khác.
; Dựng: ISCC /DAppVersion=27.1.0201 /DSourceDir=<thư mục bản dựng> /DOutDir=<thư mục ra> packaging\windows\<ten>.iss
#ifndef AppVersion
  #error Thiếu /DAppVersion
#endif
#ifndef SourceDir
  #error Thiếu /DSourceDir
#endif
#ifndef OutDir
  #error Thiếu /DOutDir
#endif
#define AppTen "@TenSanPham@"
#define AppExe "@ten_tep@.exe"
#define AppWeb "https://@ten@.tsumind.com"
#define Anh "..\..\assets\brand\app\"

[Setup]
; AppId cấp MỘT lần cho mỗi sản phẩm, KHÔNG đổi: đổi là bản mới không nhận ra bản đã cài.
AppId={{@GUID@}
AppName={#AppTen}
AppVersion={#AppVersion}
AppVerName={#AppTen} {#AppVersion}
AppPublisher=TsuMIND
AppPublisherURL=https://tsumind.com
AppSupportURL={#AppWeb}
VersionInfoVersion={#AppVersion}
VersionInfoDescription=Bộ cài {#AppTen}
PrivilegesRequired=lowest
DefaultDirName={userpf}\TsuMIND\@TenSanPham@
DefaultGroupName=TsuMIND
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
; Chỉ còn màn lối tắt (có nút "Cài đặt"), tiến độ và màn cuối. Muốn cài chỗ khác thì chạy bộ cài kèm /DIR="...".
DisableWelcomePage=yes
DisableDirPage=yes
DisableProgramGroupPage=yes
DisableReadyPage=yes
; Thiếu ảnh thì ISCC dừng, không lặng lẽ dùng ảnh mặc định.
WizardStyle=modern
SetupIconFile={#Anh}app.ico
WizardImageFile={#Anh}wizard-large-164x314.bmp,{#Anh}wizard-large-202x386.bmp,{#Anh}wizard-large-269x515.bmp,{#Anh}wizard-large-336x643.bmp
WizardSmallImageFile={#Anh}wizard-small-58x58.bmp,{#Anh}wizard-small-77x77.bmp,{#Anh}wizard-small-97x97.bmp,{#Anh}wizard-small-124x124.bmp
UninstallDisplayName={#AppTen}
UninstallDisplayIcon={app}\{#AppExe}
OutputDir={#OutDir}
OutputBaseFilename=@ten@_{#AppVersion}_windows-x64-setup
; Không nén solid: làm tăng báo nhầm của phần mềm diệt virus.
Compression=lzma2/max
SolidCompression=no
CloseApplications=yes
RestartApplications=no
ShowLanguageDialog=no
UsePreviousLanguage=no

[Languages]
; Default.isl trước để chuỗi mới của Inno chưa có trong bản dịch vẫn đủ. Vietnamese.isl để cạnh tệp này, UTF-8 có BOM.
Name: "vi"; MessagesFile: "compiler:Default.isl,Vietnamese.isl"

[Messages]
WizardSelectTasks=Cài {#AppTen} lên máy này
SelectTasksDesc=Cài cho riêng bạn, không cần quyền quản trị
SelectTasksLabel2=Bấm "Cài đặt" là bạn đồng ý với điều khoản tại {#AppWeb}/terms/

[Tasks]
Name: "desktopicon"; Description: "Tạo lối tắt ngoài màn hình nền"

[Files]
Source: "{#SourceDir}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
; Trỏ thẳng tệp .exe
Name: "{autoprograms}\TsuMIND\{#AppTen}"; Filename: "{app}\{#AppExe}"; WorkingDir: "{app}"
Name: "{autodesktop}\{#AppTen}"; Filename: "{app}\{#AppExe}"; WorkingDir: "{app}"; Tasks: desktopicon

[Run]
; Mặc định chọn sẵn. Phần mềm chạy ở khay thì thêm Parameters để mở cửa sổ.
Filename: "{app}\{#AppExe}"; Description: "Mở {#AppTen}"; WorkingDir: "{app}"; Flags: nowait postinstall skipifsilent

[Code]
// Đã tắt màn xác nhận thì Inno vẫn ghi "Tiếp theo" trên màn cuối trước khi cài: đổi thành "Cài đặt" cho đúng việc nút làm.
procedure CurPageChanged(CurPageID: Integer);
begin
  if CurPageID = wpSelectTasks then
    WizardForm.NextButton.Caption := SetupMessage(msgButtonInstall);
end;
