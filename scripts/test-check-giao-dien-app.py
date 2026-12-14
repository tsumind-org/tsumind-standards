#!/usr/bin/env python3
"""Kiểm thử check-giao-dien-app.py (DESIGN_SYSTEM.md mục 1.1 v5.2.0, XD-0061). Chỉ thư viện chuẩn."""
from __future__ import annotations

import importlib.util
import io
import sys
import tempfile
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

GOC = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("cgda", GOC / "check-giao-dien-app.py")
cgda = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cgda)

DAT = TRUOT = 0


def chay(*args: str) -> tuple[int, str]:
    buf = io.StringIO()
    with redirect_stdout(buf), redirect_stderr(buf):
        ma = cgda.main(list(args))
    return ma, buf.getvalue()


def ca(ten: str, dieu_kien: bool, ghi_chu: str = "") -> None:
    global DAT, TRUOT
    if dieu_kien:
        DAT += 1
    else:
        TRUOT += 1
        print(f"TRƯỢT: {ten}\n{ghi_chu}")


with tempfile.TemporaryDirectory() as tam:
    d = Path(tam)
    dem = [0]

    def ghi(ten: str, noi_dung: str) -> str:
        dem[0] += 1
        p = d / str(dem[0]) / ten
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(noi_dung, encoding="utf-8")
        return str(p)

    def thu(ten: str, tep: str, noi_dung: str, ky_vong: int, chua: str = "", *them: str) -> None:
        ma, o = chay(ghi(tep, noi_dung), *them)
        ca(ten, ma == ky_vong and chua in o, o)

    # --- A: tương phản điều hướng
    thu("A1 TsuScan: indicatorColor thiếu iconTheme", "theme.dart",
        "final t = NavigationBarThemeData(\n  indicatorColor: cs.secondaryContainer,\n  labelTextStyle: x,\n);\n", 1, "A1")
    thu("A1 đủ indicatorColor + iconTheme đạt", "theme.dart",
        "final t = NavigationBarThemeData(\n  indicatorColor: cs.primary,\n  iconTheme: WidgetStateProperty.resolveWith((s) => "
        "IconThemeData(color: s.contains(WidgetState.selected) ? cs.onPrimary : cs.onSurfaceVariant)),\n);\n", 0)
    thu("A1 lồng ngoặc, iconTheme sau đối số con vẫn nhận", "theme.dart",
        "NavigationBarThemeData(backgroundColor: f(a, g(b)), indicatorColor: c, iconTheme: i)\n", 0)
    thu("A1 iconTheme chỉ nằm trong chú thích vẫn trượt", "theme.dart",
        "NavigationBarThemeData(\n  indicatorColor: c,\n  // iconTheme: sẽ thêm sau\n)\n", 1, "A1")
    thu("Không đặt indicatorColor (để mặc định) đạt", "theme.dart", "NavigationBarThemeData(height: 64)\n", 0)
    thu("A2 NavigationRail thiếu selectedIconTheme", "rail.dart", "NavigationRail(indicatorColor: c, destinations: d)\n", 1, "A2")
    thu("A2 NavigationRailThemeData đủ đạt", "rail.dart",
        "NavigationRailThemeData(indicatorColor: c, selectedIconTheme: IconThemeData(color: on))\n", 0)
    thu("A3 NavigationBar tự đặt indicatorColor", "home.dart",
        "NavigationBar(indicatorColor: Colors.blue.shade50, destinations: d)\n", 1, "A3")
    thu("A3 không nhầm với NavigationBarThemeData", "home.dart", "NavigationBar(destinations: d, selectedIndex: i)\n", 0)
    thu("A4 TabBar viên chỉ báo thiếu labelColor", "tab.dart",
        "TabBar(indicator: BoxDecoration(color: c, borderRadius: r), tabs: t)\n", 1, "A4")
    thu("A4 indicatorColor gạch dưới (không phải viên) đạt", "tab.dart", "TabBar(indicatorColor: c, tabs: t)\n", 0)
    thu("A4 TabBarThemeData đủ labelColor đạt", "tab.dart", "TabBarThemeData(indicator: deco, labelColor: on)\n", 0)
    thu("A5 Android thiếu itemIconTint", "activity_main.xml",
        '<com.google.android.material.bottomnavigation.BottomNavigationView\n  app:itemActiveIndicatorStyle="@style/X"\n'
        '  app:menu="@menu/m" />\n', 1, "A5")
    thu("A5 Android đủ itemIconTint đạt", "activity_main.xml",
        '<com.google.android.material.bottomnavigation.BottomNavigationView app:itemActiveIndicatorStyle="@style/X"'
        ' app:itemIconTint="@color/nav_icon" />\n', 0)

    # --- B: Sáng / Tối / Hệ thống
    thu("B1 khung.html cũ 'Theo hệ thống / Sáng / Tối' trượt", "khung.html",
        '<button data-gia-tri="he-thong">Theo hệ thống</button><button data-gia-tri="sang">Sáng</button>'
        '<button data-gia-tri="toi">Tối</button>\n', 1, "B1")
    thu("B1 đúng 'Sáng / Tối / Hệ thống' đạt", "khung.html",
        "<button>Sáng</button><button>Tối</button><button>Hệ thống</button>\n", 0)
    thu("B1 đúng thứ tự nhưng nhãn 'Theo hệ thống' trượt", "settings.tsx",
        "const che = [{ nhan: 'Sáng' }, { nhan: 'Tối' }, { nhan: 'Theo hệ thống' }];\n", 1, "Hệ thống")
    thu("B1 Dart Text(...) sai thứ tự trượt", "cai_dat.dart",
        "children: [Text('Hệ thống'), Text('Sáng'), Text('Tối')]\n", 1, "B1")
    thu("B1 'Sáng' đứng riêng (vd. 'Buổi sáng' khác) không báo", "a.ts",
        "const a = 'Tối đa'; const b = 'Sáng tạo'; const c = 'Hệ thống tệp';\n", 0)
    thu("B1 ba nhãn cách xa nhau > 600 ký tự không ghép", "b.ts",
        "const a = 'Tối';\n" + "// x\n" * 200 + "const b = 'Sáng';\n" + "// y\n" * 200 + "const c = 'Hệ thống';\n", 0)
    thu("B2 danh sách ThemeMode sai thứ tự", "chon.dart",
        "const ds = [ThemeMode.system, ThemeMode.light, ThemeMode.dark];\n", 1, "B2")
    thu("B2 SegmentedButton đúng thứ tự đạt", "chon.dart",
        "segments: [\n ButtonSegment(value: ThemeMode.light, label: Text(l.themeLight)),\n"
        " ButtonSegment(value: ThemeMode.dark, label: Text(l.themeDark)),\n"
        " ButtonSegment(value: ThemeMode.system, label: Text(l.themeSystem)),\n]\n", 0)
    thu("B2 switch theo ThemeMode (không phải danh sách) không báo", "map.dart",
        "switch (m) { case ThemeMode.system: a(); case ThemeMode.light: b(); case ThemeMode.dark: c(); }\n", 0)
    thu("B3 ThemeMode.values.map trượt", "chon.dart", "items: ThemeMode.values.map((m) => DropdownMenuItem(value: m)).toList()\n",
        1, "B3")
    thu("B3 ThemeMode.values.byName (đọc cấu hình) không báo", "luu.dart", "final m = ThemeMode.values.byName(s);\n", 0)
    thu("B4 Tmy Link: themeSystem = 'Theo hệ thống' trượt", "app_vi.arb",
        '{\n  "@@locale": "vi",\n  "themeLight": "Sáng",\n  "themeSystem": "Theo hệ thống"\n}\n', 1, "B4")
    thu("B4 themeSystem = 'Hệ thống' đạt", "app_vi.arb", '{"themeLight": "Sáng", "themeDark": "Tối", "themeSystem": "Hệ thống"}\n', 0)
    thu("B4 khoá ngôn ngữ hệ thống không phải chế độ không báo", "vi.json",
        '{"loi": {"heThongTep": "Hệ thống tệp đầy"}}\n', 0)

    thu("B1 tệp chuỗi: thứ tự khoá Hệ thống/Tối/Sáng không báo", "vi.json",
        '{"brightnessOptions": {"system": "Hệ thống", "dark": "Tối", "light": "Sáng"}}\n', 0)
    thu("B1 tệp chuỗi .resx vẫn bắt nhãn 'Theo hệ thống'", "Strings.resx",
        '<data name="ThemeSystem"><value>Theo hệ thống</value></data>\n<data name="ThemeLight"><value>Sáng</value></data>\n'
        '<data name="ThemeDark"><value>Tối</value></data>\n', 1, "B1 nhãn")
    thu("B1 'Theo hệ thống' của ngôn ngữ cạnh 'Hệ thống' của chế độ không báo", "i18n/vi.py",
        "V = {'theme.light': 'Sáng', 'theme.dark': 'Tối', 'language.system': 'Theo hệ thống', 'theme.system': 'Hệ thống'}\n", 0)
    thu("B1 TSX <option> Hệ thống/Sáng/Tối (Tsu Guard) trượt", "App.tsx",
        '<select>\n<option value="system">Hệ thống</option>\n<option value="light">Sáng</option>\n'
        '<option value="dark">Tối</option>\n</select>\n', 1, "B1 bộ chọn")

    thu("B1 mã: nhãn ngôn ngữ 'Theo hệ thống' trước bộ chọn chế độ đúng không báo", "cai_dat.dart",
        "[Text('Theo hệ thống'), Text('Tiếng Việt')]\n[Text('Sáng'), Text('Tối'), Text('Hệ thống')]\n", 0)
    thu("B1 mã: nhãn ngôn ngữ trước bộ chọn chế độ SAI thứ tự vẫn trượt", "CaiDat.tsx",
        "<b>Theo hệ thống</b><b>Hệ thống</b><b>Sáng</b><b>Tối</b>\n", 1, "B1")
    thu("A1 ngoặc trong chuỗi không cắt đối số", "theme.dart",
        "NavigationBarThemeData(labelTextStyle: f(')'), indicatorColor: c, iconTheme: i)\n", 0)
    thu("A1 ngoặc mở trong chuỗi không lan sang widget sau", "theme.dart",
        "NavigationBarThemeData(indicatorColor: c, x: '(')\nNavigationBarThemeData(iconTheme: i)\n", 1, "A1")
    thu("JSON lồng quá sâu không làm cổng đổ", "sau.json", "[" * 5000 + "]" * 5000 + "\n", 0)
    ma, o = chay(ghi("cham.dart", "TabBar(" * 20000 + "\n"))
    ca("Nhiều TabBar( không đóng chạy được (giới hạn quét)", ma == 0, o)

    # --- C1 SnackBar persist (cảnh báo, KN-0060)
    ma, o = chay(ghi("snack.dart", "showSnackBar(SnackBar(content: Text('Đã xoá'), action: SnackBarAction(label: 'Hoàn tác', onPressed: f)))\n"))
    ca("C1 SnackBar có action thiếu persist ⇒ CẢNH BÁO, mã 0", ma == 0 and "CẢNH BÁO" in o and "C1" in o and "1 cảnh báo" in o, o)
    ma, o = chay(ghi("snack2.dart", "SnackBar(content: t, action: a, persist: false, duration: d)\n"))
    ca("C1 có persist ⇒ không cảnh báo", ma == 0 and "C1" not in o, o)
    ma, o = chay(ghi("snack3.dart", "SnackBar(content: Text('Đã lưu'))\n// SnackBar(action: a)\n"))
    ca("C1 không action / trong chú thích ⇒ không cảnh báo", ma == 0 and "C1" not in o, o)
    ma, o = chay(ghi("snack4.dart", "SnackBar(content: Text('x'), action: a)\nNavigationBar(indicatorColor: c)\n"))
    ca("C1 cảnh báo không che lỗi luật A (mã 1)", ma == 1 and "C1" in o and "A3" in o, o)

    # --- bỏ qua, lỗi dùng
    ma, o = chay(str(d / "khong-co"))
    ca("Đường dẫn không có ⇒ mã 2", ma == 2, o)
    p = ghi("lib/x_test.dart", "NavigationBar(indicatorColor: c)\n")
    ma, o = chay(str(Path(p).parent))
    ca("Tệp *_test.dart bỏ qua + LƯU Ý", ma == 0 and "LƯU Ý" in o, o)
    p = ghi("vendor/nav.dart", "NavigationBar(indicatorColor: c)\n")
    ma, o = chay(p, "--bo-qua", "*/vendor/*")
    ca("--bo-qua glob", ma == 0 and "LƯU Ý" in o, o)

print(f"{DAT} ca đạt, {TRUOT} ca trượt")
sys.exit(1 if TRUOT else 0)
