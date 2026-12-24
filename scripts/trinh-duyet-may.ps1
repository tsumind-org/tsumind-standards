<#
  Cau hinh trinh duyet theo tai khoan: moi tai khoan mot ho so, mot shortcut, mot nut taskbar.
  Kiem (mac dinh, chi doc):  powershell -ExecutionPolicy Bypass -File trinh-duyet-may.ps1 -DanhSach danh-sach.json
  Cai (chay lai duoc):       them -Cai      May khac ten trong danh sach: them -May <ten>
  Chi kiem khuon danh sach (chay duoc ca khi khong co Windows):  them -ChiKiemDanhSach
  Danh sach va anh chua tai khoan ca nhan: chi de o kho rieng tu agent-kb, MUST NOT chep vao repo nay (MACHINE_REBUILD.md muc 20).
  Khong doc cookie/mat khau, khong dong trinh duyet dang mo, khong xoa ho so. Ma thoat: 0 du, 1 con thieu, 2 loi dau vao.
#>
param([Parameter(Mandatory=$true)][string]$DanhSach,[switch]$Cai,[switch]$ChiKiemDanhSach,[string]$May=$env:COMPUTERNAME)
$ErrorActionPreference='Stop'; [Console]::OutputEncoding=[Text.Encoding]::UTF8
$script:thieu=0
function Bao($tt,$ma,$nd){ if($tt -ne 'OK'){$script:thieu++}; '{0,-6} {1,-14} {2}' -f $tt,$ma,$nd }
$ds=Get-Content -LiteralPath $DanhSach -Raw -Encoding UTF8|ConvertFrom-Json
$chon=if($May){$ds.may.$May}
if(!$chon){"LOI: may '$May' chua co trong muc 'may' cua danh sach. Hoi chu du an may nay can ho so nao.";exit 2}
$hs=@($ds.ho_so|?{$_.ma -in $chon})
$la=@($chon|?{$_ -notin @($ds.ho_so|%{$_.ma})}); if($la){"LOI: may '$May' can ho so chua khai: $($la -join ', ')";exit 2}
$khuon=[ordered]@{ma='^[a-z0-9-]+\z';ten='^[A-Za-z0-9][A-Za-z0-9 -]*\z';thu_muc='^[A-Za-z0-9][A-Za-z0-9 -]*\z';mau='^[0-9A-Fa-f]{6}\z';chu='^[A-Z0-9]{2}\z';trinh_duyet='^(edge|firefox)\z'}
foreach($h in $hs){
 $x=@($khuon.Keys|?{$h.$_ -isnot [string] -or $h.$_ -cnotmatch $khuon[$_]}); if($h.tai_khoan -isnot [string]){$x+='tai_khoan'}; if($h.bieu_tuong -and ($h.bieu_tuong -isnot [string] -or $h.bieu_tuong -cnotmatch '^[0-9A-Fa-f]{4}\z')){$x+='bieu_tuong'}
 if($x){"LOI: ho so '$($h.ma)' sai khuon o: $($x -join ', ') (ten khong dau)";exit 2} }
# Hai ho so trung ten, mau, chu hay thu muc thi khong phan biet duoc shortcut, hoac ghi de nhau
foreach($k in 'ma','ten','mau','chu'){ $t=@($hs|group {"$($_.$k)".ToLower()}|?{$_.Count -gt 1}); if($t){"LOI: trung $k giua cac ho so: $(@($t[0].Group|%{$_.ma}) -join ', ')";exit 2} }
$t=@($hs|group {"$($_.trinh_duyet)|$($_.thu_muc)".ToLower()}|?{$_.Count -gt 1}); if($t){"LOI: trung thu_muc giua cac ho so: $(@($t[0].Group|%{$_.ma}) -join ', ')";exit 2}
if($ChiKiemDanhSach){"DANH SACH DUNG KHUON: $($hs.Count) ho so";exit 0}

$exe=@{}
$exe.edge=@("${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe","$env:ProgramFiles\Microsoft\Edge\Application\msedge.exe")|?{Test-Path $_}|select -First 1
$exe.firefox="$env:ProgramFiles\Firefox Developer Edition\firefox.exe"; if(!(Test-Path $exe.firefox)){$exe.firefox=$null}
$ic="$env:LOCALAPPDATA\TrinhDuyetTheoTaiKhoan\icons"; $desk=[Environment]::GetFolderPath('Desktop'); $menu="$([Environment]::GetFolderPath('Programs'))\Trinh duyet theo tai khoan"
$ud="$env:LOCALAPPDATA\Microsoft\Edge\User Data"; $ffp="$env:APPDATA\Mozilla\Firefox"
$sh=New-Object -ComObject WScript.Shell; $app=New-Object -ComObject Shell.Application

Add-Type -AssemblyName System.Drawing,UIAutomationClient,UIAutomationTypes,System.Web.Extensions
Add-Type -ReferencedAssemblies System.Drawing @'
using System;using System.Drawing;using System.Runtime.InteropServices;using System.Runtime.InteropServices.ComTypes;
[ComImport,Guid("886D8EEB-8CF2-4446-8D02-CDBA1DBDCF99"),InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
interface IKho{int GetCount(out uint c);int GetAt(uint i,out Khoa k);int GetValue(ref Khoa k,out GiaTri v);int SetValue(ref Khoa k,ref GiaTri v);int Commit();}
[StructLayout(LayoutKind.Sequential,Pack=4)]public struct Khoa{public Guid g;public uint p;}
[StructLayout(LayoutKind.Explicit,Size=24)]public struct GiaTri{[FieldOffset(0)]public ushort vt;[FieldOffset(8)]public IntPtr s;}
public class TrinhDuyet{
 [DllImport("shell32.dll",CharSet=CharSet.Unicode)]static extern void SHChangeNotify(int e,uint f,string a,IntPtr b);
 public static void VeLai(string lnk){SHChangeNotify(0x2000,0x1005,lnk,IntPtr.Zero);}
 public static void GanMa(string lnk,string id){object o=Activator.CreateInstance(Type.GetTypeFromCLSID(new Guid("00021401-0000-0000-C000-000000000046")));
  ((IPersistFile)o).Load(lnk,2);var ps=(IKho)o;var k=new Khoa{g=new Guid("9F4C2855-9F79-4B39-A8D0-E1D42DE1D5F3"),p=5};var v=new GiaTri{vt=31,s=Marshal.StringToCoTaskMemUni(id)};
  Marshal.ThrowExceptionForHR(ps.SetValue(ref k,ref v));Marshal.ThrowExceptionForHR(ps.Commit());((IPersistFile)o).Save(lnk,true);Marshal.FreeCoTaskMem(v.s);Marshal.ReleaseComObject(o);}
}
'@
# Bieu tuong: anh rieng (anh\<ma>.png canh danh sach) hoac ky hieu Segoe MDL2 (bieu_tuong), khung mau + 2 chu; co nho bo chu.
# Ten tep kem ma bam noi dung: doi anh/mau thi doi ten tep, Windows khong hien lai anh cu trong bo dem.
$kho="$(Split-Path (Resolve-Path -LiteralPath $DanhSach).ProviderPath)\anh"; $pin="$env:APPDATA\Microsoft\Internet Explorer\Quick Launch\User Pinned\TaskBar"
function TepIcon($h){ $b=[Text.Encoding]::UTF8.GetBytes("v2|$($h.chu)|$($h.mau)|$($h.bieu_tuong)|"); $a="$kho\$($h.ma).png"; if(Test-Path -LiteralPath $a){$b+=[IO.File]::ReadAllBytes($a)}
 $m=[Security.Cryptography.SHA256]::Create(); "$ic\$($h.ma)-$(-join($m.ComputeHash([byte[]]$b)[0..3]|%{$_.ToString('x2')})).ico" }
function O($x,$y,$w,$r){ $p=New-Object Drawing.Drawing2D.GraphicsPath;$p.AddArc($x,$y,$r,$r,180,90);$p.AddArc($x+$w-$r,$y,$r,$r,270,90);$p.AddArc($x+$w-$r,$y+$w-$r,$r,$r,0,90);$p.AddArc($x,$y+$w-$r,$r,$r,90,90);$p.CloseFigure();,$p }
function VietChu($g,$t,$font,$kieu,$px,$x,$y,$w,$c){ $f=New-Object Drawing.Font $font,([single]$px),([Drawing.FontStyle]$kieu),([Drawing.GraphicsUnit]::Pixel)
 $sf=New-Object Drawing.StringFormat ([Drawing.StringFormat]::GenericTypographic);$sf.Alignment='Center';$sf.LineAlignment='Center';$sf.FormatFlags='NoWrap,NoClip';$g.DrawString($t,$f,[Drawing.Brushes]::White,(New-Object Drawing.RectangleF $x,$y,$w,$c),$sf) }
function VeIcon($h,$tep){
 $a="$kho\$($h.ma).png"; $im=if(Test-Path -LiteralPath $a){[Drawing.Image]::FromStream((New-Object IO.MemoryStream (,[IO.File]::ReadAllBytes($a))))}; $kh=if($h.bieu_tuong){[string][char][Convert]::ToInt32($h.bieu_tuong,16)}
 $co=256,64,48,40,32,24,20,16; $png=@()
 foreach($s in $co){ $b=New-Object Drawing.Bitmap $s,$s; $g=[Drawing.Graphics]::FromImage($b); $g.SmoothingMode='AntiAlias';$g.InterpolationMode='HighQualityBicubic';$g.PixelOffsetMode='HighQuality';$g.TextRenderingHint='AntiAliasGridFit'
  $br=New-Object Drawing.SolidBrush ([Drawing.ColorTranslator]::FromHtml("#$($h.mau)")); $lon=$s -gt 24; $ngoai=O 0 0 $s ($s*0.36); $g.FillPath($br,$ngoai)
  if($im){ $v=[Math]::Max(2,[Math]::Round($s*0.07)); $k=$g.Save();$g.SetClip((O $v $v ($s-2*$v) ($s*0.26)));$g.DrawImage($im,[single]$v,[single]$v,[single]($s-2*$v),[single]($s-2*$v));$g.Restore($k)
   if($lon){ $w=$s*0.58;$c=$s*0.38;$g.SetClip($ngoai);$g.FillRectangle($br,[single]($s-$w),[single]($s-$c),[single]$w,[single]$c);VietChu $g $h.chu 'Arial' 'Bold' ($s*0.33) ($s-$w) ($s-$c) ($w-$s*0.04) $c } }
  elseif($kh){ if($lon){ VietChu $g $kh 'Segoe MDL2 Assets' 'Regular' ($s*0.52) 0 ($s*0.05) $s ($s*0.56);VietChu $g $h.chu 'Arial' 'Bold' ($s*0.33) ($s*0.42) ($s*0.62) ($s*0.54) ($s*0.38) }else{ VietChu $g $kh 'Segoe MDL2 Assets' 'Regular' ($s*0.7) 0 0 $s $s } }
  else{ VietChu $g $h.chu 'Arial' 'Bold' ($s*0.52) 0 0 $s ($s*1.04) }
  $g.Dispose();$m=New-Object IO.MemoryStream;$b.Save($m,[Drawing.Imaging.ImageFormat]::Png);$png+=,$m.ToArray();$b.Dispose() }
 $o=New-Object IO.MemoryStream;$w=New-Object IO.BinaryWriter $o;$w.Write([uint16]0);$w.Write([uint16]1);$w.Write([uint16]$co.Count);$vt=6+16*$co.Count
 for($i=0;$i -lt $co.Count;$i++){$c=[byte]($co[$i]%256);$w.Write($c);$w.Write($c);$w.Write([uint16]0);$w.Write([uint16]1);$w.Write([uint16]32);$w.Write([uint32]$png[$i].Length);$w.Write([uint32]$vt);$vt+=$png[$i].Length}
 foreach($x in $png){$w.Write($x)}; New-Item -ItemType Directory -Force (Split-Path $tep)|Out-Null;[IO.File]::WriteAllBytes($tep,$o.ToArray())
}
function NutTaskbar{ $A=[Windows.Automation.AutomationElement]; $tb=$A::RootElement.FindFirst('Children',(New-Object Windows.Automation.PropertyCondition($A::ClassNameProperty,'Shell_TrayWnd')))
 @($tb.FindAll('Descendants',[Windows.Automation.Condition]::TrueCondition)|%{$_.Current.AutomationId}|?{$_ -match '^Appid: (\d+|[0-9A-F]{16})$'}|%{$_.Substring(7)}) }
function MaShortcut($l){ if(!(Test-Path $l)){return $null}; $it=$app.NameSpace((Split-Path $l)).ParseName((Split-Path $l -Leaf)); $it.ExtendedProperty('System.AppUserModel.ID') }
function ThamSo($h){ if($h.trinh_duyet -eq 'edge'){"--profile-directory=`"$($h.thu_muc)`""}else{"-P `"$($h.thu_muc)`""} }
function TaoShortcut($h,$ma){ New-Item -ItemType Directory -Force $menu|Out-Null
 foreach($d in $menu,$desk){$l="$d\$($h.ten).lnk";$s=$sh.CreateShortcut($l);$s.TargetPath=$exe[$h.trinh_duyet];$s.Arguments=ThamSo $h;$s.WorkingDirectory=Split-Path $exe[$h.trinh_duyet];$s.IconLocation="$(TepIcon $h),0";$s.Description=$h.tai_khoan;$s.Save();if($ma){[TrinhDuyet]::GanMa($l,$ma)}} }
# Shortcut dang co (Desktop, Start Menu, taskbar) cua ho so nay ma bieu tuong chua dung
function LechIcon($h){ $t=TepIcon $h; $x=@("$desk\$($h.ten).lnk","$menu\$($h.ten).lnk")+@(Get-ChildItem $pin -Filter *.lnk -EA 0|%{$_.FullName})
 @($x|?{Test-Path -LiteralPath $_}|?{$s=$sh.CreateShortcut($_); $s.TargetPath -eq $exe[$h.trinh_duyet] -and (MoDung $s $h) -and $s.IconLocation -ne "$t,0"}) }
function DoiIcon($h){ $n=0; foreach($l in (LechIcon $h)){ $ma=MaShortcut $l;$s=$sh.CreateShortcut($l);$s.IconLocation="$(TepIcon $h),0";$s.Save();if($ma -and (MaShortcut $l) -ne $ma){[TrinhDuyet]::GanMa($l,$ma)};[TrinhDuyet]::VeLai($l);$n++ }
 if($n){"doi bieu tuong $n shortcut $($h.ten)"}; $t=TepIcon $h; Get-ChildItem $ic -Filter "$($h.ma)*.ico"|?{$_.FullName -ne $t -and $_.Name -match "^$($h.ma)(-[0-9a-f]{8})?\.ico$"}|Remove-Item }
# Edge tu viet lai shortcut (them --source-shortcut-location, bo ngoac kep) nen chi so ten ho so
function MoDung($s,$h){ if($h.trinh_duyet -eq 'edge'){$m=[regex]::Match($s.Arguments,'--profile-directory=(?:"([^"]+)"|(\S+))');($m.Groups[1].Value+$m.Groups[2].Value) -eq $h.thu_muc -and $s.Arguments -notmatch '--user-data-dir'}else{$s.Arguments -eq (ThamSo $h)} }
function MaEdge($h){ if($h.thu_muc -eq 'Default'){'MSEdge'}else{'MSEdge.UserData.'+($h.thu_muc -replace '[^A-Za-z0-9]','')} }

$userjs=[ordered]@{'taskbar.grouping.useprofile'='true';'browser.startup.page'='3';'browser.shell.checkDefaultBrowser'='false';'browser.contentblocking.category'='"strict"';'privacy.globalprivacycontrol.enabled'='true';'datareporting.healthreport.uploadEnabled'='false';'app.shield.optoutstudies.enabled'='false';'browser.newtabpage.activity-stream.showSponsored'='false';'browser.newtabpage.activity-stream.showSponsoredTopSites'='false';'network.http.windows-sso.enabled'='false'}
$cs=@{TrackingPrevention=3;ImplicitSignInEnabled=0;StartupBoostEnabled=0;BackgroundModeEnabled=0;PersonalizationReportingEnabled=0;DiagnosticData=1}
$ln=$hs|?{$_.link_ngoai -and $_.trinh_duyet -eq 'edge'}|select -First 1; if($ln){$cs.EdgeDefaultProfileEnabled=$ln.thu_muc}

function TenEdge{ try{(Get-Content "$ud\Local State" -Raw -Encoding UTF8|ConvertFrom-Json).profile.info_cache}catch{$null} }
function ThieuUserJs($d){ $n=if(Test-Path "$d\user.js"){Get-Content "$d\user.js" -Raw -Encoding UTF8}else{''}; @($userjs.Keys|?{!$n.Contains("user_pref(`"$_`", $($userjs[$_]));")}) }
function ThieuCS{ $k=Get-Item 'HKLM:\SOFTWARE\Policies\Microsoft\Edge' -EA 0; @($cs.Keys|?{!$k -or $k.GetValue($_) -ne $cs[$_]}) }

if($Cai){ '== CAI DAT'
 foreach($t in 'edge','firefox'){ if(($hs|?{$_.trinh_duyet -eq $t}) -and !$exe[$t]){"LOI: chua cai $t. Firefox Dev: winget install Mozilla.Firefox.DeveloperEdition.vi (xem dung ma goi bang winget search)";exit 2} }
 $hsE=@($hs|?{$_.trinh_duyet -eq 'edge'})
 if($hsE -and (ThieuCS)){ $l="`$k='HKLM:\SOFTWARE\Policies\Microsoft\Edge';if(!(Test-Path `$k)){New-Item `$k -Force|Out-Null};"
  foreach($n in $cs.Keys){$l+=if($cs[$n] -is [string]){"New-ItemProperty `$k -Name $n -Value '$($cs[$n])' -PropertyType String -Force|Out-Null;"}else{"New-ItemProperty `$k -Name $n -Value $($cs[$n]) -PropertyType DWord -Force|Out-Null;"}}
  'Windows se hoi quyen quan tri: chu du an bam Yes'
  try{$p=Start-Process powershell.exe -Verb RunAs -WindowStyle Hidden -PassThru -ArgumentList "-NoProfile -EncodedCommand $([Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($l)))";[void]$p.WaitForExit(40000)}catch{'Chua duoc cap quyen - bo qua chinh sach Edge'} }
 foreach($h in $hs){ $l="$desk\$($h.ten).lnk"
  $tep=TepIcon $h; if(!(Test-Path $tep)){VeIcon $h $tep}; DoiIcon $h
  if($h.trinh_duyet -eq 'edge'){ $ma=MaEdge $h; $s=if(Test-Path $l){$sh.CreateShortcut($l)}
   if(!$s -or !(MoDung $s $h) -or (MaShortcut $l) -ne $ma -or !(Test-Path "$menu\$($h.ten).lnk")){TaoShortcut $h $ma;"tao shortcut $($h.ten)"}
   if(!(Test-Path "$ud\$($h.thu_muc)")){Start-Process $l;Start-Sleep 5;"da mo lan dau $($h.ten)"} }
  else { $d="$ffp\Profiles\$($h.thu_muc)"; $ini=if(Test-Path "$ffp\profiles.ini"){Get-Content "$ffp\profiles.ini" -Raw}else{''}
   if($ini -notmatch "(?m)^Name=$([regex]::Escape($h.thu_muc))\s*$"){$p=Start-Process $exe.firefox -ArgumentList "-headless -CreateProfile `"$($h.thu_muc) $d`"" -PassThru;[void]$p.WaitForExit(30000);"tao ho so $($h.thu_muc)"}
   if(!(Test-Path $d)){New-Item -ItemType Directory $d|Out-Null}
   $m=ThieuUserJs $d; if($m){$x="`r`n// trinh-duyet-may`r`n";foreach($n in $m){$x+="user_pref(`"$n`", $($userjs[$n]));`r`n"};[IO.File]::AppendAllText("$d\user.js",$x);"bo sung $($m.Count) thiet lap cho $($h.thu_muc) (hieu luc khi mo lai)"}
   $ma=MaShortcut $l; $s=if(Test-Path $l){$sh.CreateShortcut($l)}
   if($ma -notmatch '^\d+$' -or !(MoDung $s $h) -or !(Test-Path "$menu\$($h.ten).lnk")){
    if($ma -notmatch '^\d+$'){ $dang=@(Get-CimInstance Win32_Process -Filter "Name='firefox.exe'"|?{$_.CommandLine -match "-P `"?$([regex]::Escape($h.thu_muc))\b"}); if($dang){"$($h.ten) dang mo: dong roi chay lai";continue}
     $tr=NutTaskbar; $p=Start-Process $exe.firefox -ArgumentList (ThamSo $h) -PassThru; $ma=$null
     for($i=0;$i -lt 25 -and !$ma;$i++){Start-Sleep 1;$ma=NutTaskbar|?{$_ -notin $tr -and $_ -match '^\d+$'}|select -First 1}
     $q=Get-CimInstance Win32_Process -Filter "Name='firefox.exe'"|?{$_.CommandLine -match "-P `"?$([regex]::Escape($h.thu_muc))\b"}; foreach($x in $q){$y=Get-Process -Id $x.ProcessId -EA 0;if($y.MainWindowHandle -ne 0){[void]$y.CloseMainWindow()}}
     Start-Sleep 2 }
    if($ma){TaoShortcut $h $ma;"tao shortcut $($h.ten)"}else{"khong doc duoc ma taskbar cua $($h.ten)"} } } }
 # Ten ho so Edge: chi doi khi Edge da dong
 $c=TenEdge; $sai=@($hsE|?{$c -and $c.($_.thu_muc) -and $c.($_.thu_muc).name -ne ($_.ten -replace ' - Edge$','')})
 if($sai){ if(Get-Process msedge -EA 0){'Edge dang mo: dong het roi chay lai de dat ten ho so'}else{
  $f="$ud\Local State";Copy-Item $f "$f.truoc-doi-ten" -Force;$js=New-Object Web.Script.Serialization.JavaScriptSerializer;$js.MaxJsonLength=[int]::MaxValue;$js.RecursionLimit=500
  $j=$js.DeserializeObject([IO.File]::ReadAllText($f)); foreach($h in $sai){$z=$j['profile']['info_cache'][$h.thu_muc];$z['name']=($h.ten -replace ' - Edge$','');$z['is_using_default_name']=$false}
  [IO.File]::WriteAllText($f,$js.Serialize($j));Remove-Item "$f.truoc-doi-ten";"dat ten $($sai.Count) ho so Edge"} } }

"== KIEM TRA ($May, $($hs.Count) ho so)"; $script:thieu=0; $c=TenEdge; $thay=@{}
foreach($h in $hs){ $l="$desk\$($h.ten).lnk"; $loi=@()
 if(!$exe[$h.trinh_duyet]){$loi+="chua cai $($h.trinh_duyet)"}
 if(!(Test-Path $l)){$loi+='thieu shortcut Desktop'}else{ $s=$sh.CreateShortcut($l); if(!(MoDung $s $h)){$loi+='shortcut mo sai ho so'}; if($s.TargetPath -ne $exe[$h.trinh_duyet]){$loi+='shortcut tro sai chuong trinh'}; if(!(Test-Path $s.IconLocation.Split(',')[0])){$loi+='thieu bieu tuong'}; $n=@(LechIcon $h).Count; if($n){$loi+="$n shortcut dung bieu tuong cu"}
  $ma=MaShortcut $l; if(!$ma){$loi+='thieu ma taskbar'}elseif($thay[$ma]){$loi+="trung ma taskbar voi $($thay[$ma])"}else{$thay[$ma]=$h.ma}; if($h.trinh_duyet -eq 'edge' -and $ma -and $ma -ne (MaEdge $h)){$loi+='sai ma taskbar'} }
 if(!(Test-Path "$menu\$($h.ten).lnk")){$loi+='thieu shortcut Start Menu'}
 if($h.trinh_duyet -eq 'edge'){ if(!(Test-Path "$ud\$($h.thu_muc)")){$loi+='chua co ho so'}elseif($c.($h.thu_muc).name -ne ($h.ten -replace ' - Edge$','')){$loi+='ten ho so chua khop'}
  if($h.tai_khoan -match '@' -and (Test-Path "$ud\$($h.thu_muc)") -and $c.($h.thu_muc).user_name -ne $h.tai_khoan){$loi+='CHU DU AN: chua dang nhap dung tai khoan'} }
 else{ $d="$ffp\Profiles\$($h.thu_muc)"; if(!(Test-Path $d)){$loi+='chua co ho so'}else{$m=ThieuUserJs $d;if($m){$loi+="thieu $($m.Count) thiet lap"}
  if($h.tai_khoan -match '@'){$t=if(Test-Path "$d\prefs.js"){(Select-String -Path "$d\prefs.js" -Pattern '"services\.sync\.username", "([^"]+)"')};if(!$t -or $t.Matches[0].Groups[1].Value -ne $h.tai_khoan){$loi+='CHU DU AN: chua dang nhap dung tai khoan'}} } }
 if($loi){Bao 'THIEU' $h.ma ($loi -join '; ')}else{Bao 'OK' $h.ma $h.ten} }
if($hs|?{$_.trinh_duyet -eq 'edge'}){$m=ThieuCS;if($m){Bao 'THIEU' 'edge' "chinh sach: $($m -join ', ')"}else{Bao 'OK' 'edge' 'chinh sach rieng tu'}
 $df=(Get-ItemProperty 'HKCU:\Software\Microsoft\Windows\Shell\Associations\UrlAssociations\https\UserChoice' -EA 0).ProgId;if($df -eq 'MSEdgeHTM'){Bao 'OK' 'mac-dinh' 'Edge'}else{Bao 'THIEU' 'mac-dinh' 'CHU DU AN: chon Edge trong Cai dat > Ung dung mac dinh'}}
'Viec tay (khong tu kiem duoc): moi Edge mo edge://settings/startHomeNTP chon mo the phien truoc; ghim shortcut vao taskbar; dang nhap cac nen tang.'
if($script:thieu){"KET QUA: con $($script:thieu) muc";exit 1}else{'KET QUA: du';exit 0}
