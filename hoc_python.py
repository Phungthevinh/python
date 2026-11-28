"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Tệp: hoc_python.py (TRÌNH ĐIỀU HƯỚNG VÀ HỌC TẬP TƯƠNG TÁC DÒNG LỆNH)
==============================================================================
Sử dụng công cụ này để:
1. Xem danh sách toàn bộ các bài học theo đúng lộ trình khoa học (00–13).
2. Tìm kiếm bài học theo từ khóa (Keyword search) không trùng lặp.
3. Chạy thử ngay mã nguồn của bài học và xem kết quả Input/Output.
==============================================================================
"""

import subprocess
import sys
from pathlib import Path

THU_MUC_GOC = Path(__file__).resolve().parent

DANH_SACH_MODULE = [
    ("00_Tong_Quan_Va_Moi_Truong", "00. Tổng quan & Thiết lập môi trường Python 3.15"),
    ("01_Co_Ban_Core_Syntax", "01. Cú pháp cơ bản, Biến, Toán tử & Match-Case"),
    ("02_Cau_Truc_Du_Lieu_Collections", "02. Cấu trúc dữ liệu: List, Dict, Set & Collections"),
    ("03_Lap_Trinh_Huong_Doi_Tuong_OOP", "03. Hướng đối tượng OOP, Dataclass & Protocol"),
    ("04_Ngoai_Le_Va_Tep_Tin", "04. Ngoại lệ, Pathlib & Context Managers"),
    ("05_Chuyen_Sau_Advanced_Python", "05. Kỹ thuật nâng cao, Generator, Typing 3.15"),
    ("06_Bat_Dong_Bo_Va_Da_Nhiem", "06. Bất đồng bộ Asyncio & Free-threaded No-GIL"),
    ("07_Kiem_Thu_Va_Ky_Thuat_Phan_Mem", "07. Kiểm thử Pytest, Logging & Cấu trúc dự án"),
    ("08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap", "08. Tính năng mới Python 3.12-3.15 & Mẫu mở rộng"),
    ("09_Thuc_Hanh_Va_Du_An_Mau", "09. Thực hành thuật toán & Mini Project CLI"),
    ("10_Co_So_Du_Lieu_Va_Luu_Tru", "10. Cơ sở dữ liệu SQLite3 & Repository Pattern"),
    ("11_Toi_Uu_Hieu_Nang_Va_Bo_Nho", "11. Tối ưu bộ nhớ RAM với __slots__ & Tracemalloc"),
    ("12_Bao_Mat_Va_Cryptography", "12. Bảo mật ứng dụng, Secrets & Mã hóa Hashlib"),
    ("13_Thu_Vien_Chuan_Thuong_Dung", "13. Thư viện chuẩn: datetime, regex, argparse, HTTP, pandas"),
]

SO_DONG_MOI_TRANG = 45


def cau_hinh_utf8_console() -> None:
    """Đảm bảo in tiếng Việt & emoji an toàn trên cả Windows Python 3.12–3.14."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def nhap_an_toan(loi_nhac: str) -> str | None:
    """Đọc input an toàn; trả về None nếu người dùng bấm Ctrl+C hoặc EOF."""
    try:
        return input(loi_nhac).strip()
    except (KeyboardInterrupt, EOFError):
        print()
        return None


def nhan_bai_hoc(duong_dan: Path) -> str:
    """Trả về nhãn loại tệp của bài học: [MD+PY], [MD], hoặc [PY]."""
    co_py = duong_dan.with_suffix(".py").exists()
    co_md = duong_dan.with_suffix(".md").exists()
    if co_md and co_py:
        return "[MD+PY]"
    if co_py:
        return "[PY]   "
    return "[MD]   "


def in_tieu_de() -> None:
    print("=" * 75)
    print(" 🐍 HỌC PHẦN NGÔN NGỮ PYTHON TOÀN DIỆN (CHUẨN PYTHON 3.15+)")
    print(f"    Phiên bản Runtime đang chạy: Python {sys.version.split()[0]}")
    print("=" * 75)


def lay_danh_sach_bai_hoc(ten_module: str) -> list[Path]:
    thu_muc = THU_MUC_GOC / ten_module
    if not thu_muc.exists():
        return []
    # Gộp .py và .md theo tên bài (mỗi bài chỉ xuất hiện 1 lần, kể cả bài chỉ có .md)
    cac_bai: dict[str, Path] = {}
    for f in thu_muc.iterdir():
        if f.suffix in (".py", ".md") and f.name != "README_MODULE.md":
            if f.stem not in cac_bai or f.suffix == ".py":
                cac_bai[f.stem] = f
    return sorted(cac_bai.values(), key=lambda f: f.stem)


def hien_thi_menu_chinh() -> None:
    in_tieu_de()
    print("\n📚 DANH SÁCH CÁC MÔ-ĐUN HỌC TẬP:")
    for idx, (_folder, mo_ta) in enumerate(DANH_SACH_MODULE):
        print(f"  [{idx:02d}] {mo_ta}")
    print("\n  [S]  🔍 Tìm kiếm bài học theo từ khóa")
    print("  [Q]  🚪 Thoát chương trình")
    print("-" * 75)


def chay_file_python(duong_dan: Path) -> None:
    file_py = duong_dan.with_suffix(".py")
    if not file_py.exists():
        print(f"\n⚠️ Bài này chỉ có tài liệu lý thuyết, chưa có file code ({duong_dan.stem})")
        nhap_an_toan("👉 Nhấn Enter để tiếp tục...")
        return
    print("\n" + "=" * 75)
    print(f"🚀 ĐANG CHẠY BÀI HỌC: {file_py.name}")
    print("=" * 75 + "\n")
    try:
        ket_qua = subprocess.run(
            [sys.executable, "-X", "utf8", str(file_py)],
            cwd=THU_MUC_GOC,
        )
        if ket_qua.returncode != 0:
            print(f"\n⚠️ Chương trình kết thúc với mã lỗi: {ket_qua.returncode}")
    except KeyboardInterrupt:
        print("\n⏹️ Đã dừng chạy bài học theo yêu cầu người dùng.")
    print("\n" + "=" * 75)
    nhap_an_toan("👉 Nhấn Enter để quay lại danh sách...")


def xem_ly_thuyet_md(duong_dan: Path) -> None:
    file_md = duong_dan.with_suffix(".md")
    if not file_md.exists():
        print(f"\n⚠️ Chưa có file tài liệu .md tương ứng cho bài này ({file_md.name})")
        nhap_an_toan("👉 Nhấn Enter để tiếp tục...")
        return

    print("\n" + "=" * 75)
    print(f"📖 TÀI LIỆU LÝ THUYẾT: {file_md.name}")
    print("=" * 75 + "\n")
    noi_dung = file_md.read_text(encoding="utf-8")
    cac_dong = noi_dung.splitlines()

    if len(cac_dong) <= SO_DONG_MOI_TRANG or not sys.stdin.isatty():
        print(noi_dung)
    else:
        vi_tri = 0
        tong_dong = len(cac_dong)
        while vi_tri < tong_dong:
            cuoi = min(vi_tri + SO_DONG_MOI_TRANG, tong_dong)
            print("\n".join(cac_dong[vi_tri:cuoi]))
            vi_tri = cuoi
            if vi_tri < tong_dong:
                lenh = nhap_an_toan(
                    f"\n--- Dòng {vi_tri}/{tong_dong} | Enter: trang tiếp | a: xem hết | q: dừng --- "
                )
                if lenh is None or lenh.lower() == "q":
                    break
                if lenh.lower() == "a":
                    print("\n".join(cac_dong[vi_tri:]))
                    break

    print("\n" + "=" * 75)
    nhap_an_toan("👉 Nhấn Enter để tiếp tục...")


def mo_menu_bai_hoc(file_duoc_chon: Path) -> None:
    co_py = file_duoc_chon.with_suffix(".py").exists()
    co_md = file_duoc_chon.with_suffix(".md").exists()
    while True:
        print(f"\nBạn đã chọn: {file_duoc_chon.stem} {nhan_bai_hoc(file_duoc_chon).strip()}")
        if co_py:
            print("  [1] 🚀 Chạy thử code (Xem Input & Output)")
        if co_md:
            print("  [2] 📖 Đọc giải thích lý thuyết chi tiết (.md)")
        print("  [0] Quay lại danh sách bài")
        hanh_dong = nhap_an_toan("👉 Chọn hành động: ")
        if hanh_dong is None or hanh_dong == "0":
            break
        if hanh_dong == "1":
            chay_file_python(file_duoc_chon)
        elif hanh_dong == "2":
            xem_ly_thuyet_md(file_duoc_chon)
        else:
            print("⚠️ Lựa chọn không hợp lệ, vui lòng thử lại!")


def vao_module(folder_name: str, mo_ta: str) -> None:
    while True:
        print("\n" + "=" * 75)
        print(f"📁 MÔ-ĐUN: {mo_ta}")
        print("=" * 75)
        danh_sach = lay_danh_sach_bai_hoc(folder_name)
        if not danh_sach:
            print("  (Chưa có bài học trong thư mục này)")
            nhap_an_toan("👉 Nhấn Enter để quay lại...")
            return

        for idx, f in enumerate(danh_sach, start=1):
            print(f"  [{idx}] {nhan_bai_hoc(f)} {f.stem}")
        print("  [0] Quay lại Menu chính")
        print("-" * 75)

        lua_chon = nhap_an_toan("👉 Nhập số bài học muốn chọn: ")
        if lua_chon is None or lua_chon == "0":
            return
        if lua_chon.isdigit() and 1 <= int(lua_chon) <= len(danh_sach):
            mo_menu_bai_hoc(danh_sach[int(lua_chon) - 1])
        else:
            print("⚠️ Lựa chọn không hợp lệ, vui lòng thử lại!")


def tim_kiem_bai_hoc(tu_khoa: str) -> list[Path]:
    """Tìm kiếm không trùng lặp theo bài học trên cả nội dung .md và .py."""
    tu_khoa_thuong = tu_khoa.strip().lower()
    if not tu_khoa_thuong:
        return []

    ket_qua: list[Path] = []
    for folder, _ in DANH_SACH_MODULE:
        for bai in lay_danh_sach_bai_hoc(folder):
            khop = tu_khoa_thuong in bai.stem.lower()
            if not khop:
                for suffix in (".md", ".py"):
                    tep = bai.with_suffix(suffix)
                    if tep.exists():
                        try:
                            if tu_khoa_thuong in tep.read_text(encoding="utf-8").lower():
                                khop = True
                                break
                        except OSError:
                            pass
            if khop:
                ket_qua.append(bai)
    return ket_qua


def tim_kiem_tu_khoa() -> None:
    tu_khoa = nhap_an_toan("\n🔍 Nhập từ khóa muốn tìm (ví dụ: match, walrus, async, oop): ")
    if not tu_khoa:
        return
    print(f"\nKết quả tìm kiếm cho từ khóa: '{tu_khoa}'")
    ket_qua = tim_kiem_bai_hoc(tu_khoa)

    if not ket_qua:
        print("  ❌ Không tìm thấy bài học nào phù hợp!")
        nhap_an_toan("\n👉 Nhấn Enter để quay lại Menu chính...")
        return

    print(f"  Tìm thấy {len(ket_qua)} bài học liên quan:")
    for idx, item in enumerate(ket_qua, start=1):
        print(f"  [{idx}] {nhan_bai_hoc(item)} {item.parent.name} / {item.stem}")
    chon = nhap_an_toan("\n👉 Nhập số để mở bài học (Enter để quay lại): ")
    if chon and chon.isdigit() and 1 <= int(chon) <= len(ket_qua):
        mo_menu_bai_hoc(ket_qua[int(chon) - 1])


def main() -> None:
    cau_hinh_utf8_console()
    while True:
        hien_thi_menu_chinh()
        chon = nhap_an_toan("👉 Nhập mã mô-đun (00–13), S để tìm, Q để thoát: ")
        if chon is None or chon.upper() in ("Q", "EXIT"):
            print("\n👋 Chúc bạn học lập trình Python thật vui và hiệu quả! Hẹn gặp lại!\n")
            break
        elif chon.upper() == "S":
            tim_kiem_tu_khoa()
        elif chon.isdigit() and 0 <= int(chon) < len(DANH_SACH_MODULE):
            folder, mo_ta = DANH_SACH_MODULE[int(chon)]
            vao_module(folder, mo_ta)
        else:
            print("⚠️ Lựa chọn không hợp lệ! Nhập số từ 00 đến 13, S hoặc Q.")


if __name__ == "__main__":
    main()
