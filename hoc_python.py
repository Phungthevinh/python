"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Tệp: hoc_python.py (TRÌNH ĐIỀU HƯỚNG VÀ HỌC TẬP TƯƠNG TÁC DÒNG LỆNH)
==============================================================================
Sử dụng công cụ này để:
1. Xem danh sách toàn bộ các bài học theo đúng lộ trình khoa học.
2. Tìm kiếm bài học theo từ khóa (Keyword search).
3. Chạy thử ngay mã nguồn của bài học và xem kết quả Input/Output.
==============================================================================
"""

import sys
import os
import subprocess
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


def in_tieu_de():
    print("=" * 75)
    print(" 🐍 HỌC PHẦN NGÔN NGỮ PYTHON TOÀN DIỆN (CHUẨN PYTHON 3.15+)")
    print(f"    Phiên bản Runtime đang chạy: Python {sys.version.split()[0]}")
    print("=" * 75)


def lay_danh_sach_bai_hoc(ten_module: str) -> list[Path]:
    thu_muc = THU_MUC_GOC / ten_module
    if not thu_muc.exists():
        return []
    # Gộp .py và .md theo tên bài (mỗi bài chỉ xuất hiện 1 lần, kể cả bài chỉ có .md)
    cac_bai = {}
    for f in thu_muc.iterdir():
        if f.suffix in (".py", ".md") and f.name != "README_MODULE.md":
            if f.stem not in cac_bai or f.suffix == ".py":
                cac_bai[f.stem] = f
    return sorted(cac_bai.values(), key=lambda f: f.name)


def hien_thi_menu_chinh():
    in_tieu_de()
    print("\n📚 DANH SÁCH CÁC MÔ-ĐUN HỌC TẬP:")
    for idx, (folder, mo_ta) in enumerate(DANH_SACH_MODULE, start=1):
        print(f"  [{idx:02d}] {mo_ta}")
    print("\n  [S]  🔍 Tìm kiếm bài học theo từ khóa")
    print("  [0]  🚪 Thoát chương trình")
    print("-" * 75)


def chay_file_python(duong_dan: Path):
    if duong_dan.suffix != ".py":
        print(f"\n⚠️ Bài này chỉ có tài liệu lý thuyết, chưa có file code ({duong_dan.name})")
        input("👉 Nhấn Enter để tiếp tục...")
        return
    print("\n" + "=" * 75)
    print(f"🚀 ĐANG CHẠY BÀI HỌC: {duong_dan.name}")
    print("=" * 75 + "\n")
    subprocess.run([sys.executable, str(duong_dan)])
    print("\n" + "=" * 75)
    input("👉 Nhấn Enter để quay lại danh sách...")


def xem_ly_thuyet_md(duong_dan_py: Path):
    file_md = duong_dan_py.with_suffix(".md")  # nhận cả đường dẫn .md
    if file_md.exists():
        print("\n" + "=" * 75)
        print(f"📖 TÀI LIỆU LÝ THUYẾT: {file_md.name}")
        print("=" * 75 + "\n")
        print(file_md.read_text(encoding="utf-8"))
        print("\n" + "=" * 75)
        input("👉 Nhấn Enter để tiếp tục...")
    else:
        print(f"\n⚠️ Chưa có file tài liệu .md tương ứng cho bài này ({file_md.name})")
        input("👉 Nhấn Enter để tiếp tục...")


def vao_module(folder_name: str, mo_ta: str):
    while True:
        print("\n" + "=" * 75)
        print(f"📁 MÔ-ĐUN: {mo_ta}")
        print("=" * 75)
        danh_sach = lay_danh_sach_bai_hoc(folder_name)
        if not danh_sach:
            print("  (Chưa có bài học trong thư mục này)")
            input("👉 Nhấn Enter để quay lại...")
            return

        for idx, f in enumerate(danh_sach, start=1):
            print(f"  [{idx}] {f.name}")
        print("  [0] Quay lại Menu chính")
        print("-" * 75)

        lua_chon = input("👉 Nhập số bài học muốn chọn: ").strip()
        if lua_chon == "0":
            return
        if lua_chon.isdigit() and 1 <= int(lua_chon) <= len(danh_sach):
            file_duoc_chon = danh_sach[int(lua_chon) - 1]
            while True:
                print(f"\nBạn đã chọn: {file_duoc_chon.name}")
                print("  [1] 🚀 Chạy thử code (Xem Input & Output)")
                print("  [2] 📖 Đọc giải thích lý thuyết chi tiết (.md)")
                print("  [0] Quay lại danh sách bài")
                hanh_dong = input("👉 Chọn hành động: ").strip()
                if hanh_dong == "1":
                    chay_file_python(file_duoc_chon)
                elif hanh_dong == "2":
                    xem_ly_thuyet_md(file_duoc_chon)
                elif hanh_dong == "0":
                    break
        else:
            print("⚠️ Lựa chọn không hợp lệ, vui lòng thử lại!")


def tim_kiem_tu_khoa():
    tu_khoa = input("\n🔍 Nhập từ khóa muốn tìm (ví dụ: match, walrus, async, oop): ").strip().lower()
    if not tu_khoa:
        return
    print(f"\nKết quả tìm kiếm cho từ khóa: '{tu_khoa}'")
    ket_qua = []
    for folder, _ in DANH_SACH_MODULE:
        thu_muc = THU_MUC_GOC / folder
        if thu_muc.exists():
            for f in thu_muc.glob("*.*"):
                if f.suffix in [".py", ".md"]:
                    try:
                        noi_dung = f.read_text(encoding="utf-8").lower()
                        if tu_khoa in noi_dung or tu_khoa in f.name.lower():
                            ket_qua.append(f)
                    except Exception:
                        pass

    if not ket_qua:
        print("  ❌ Không tìm thấy bài học nào phù hợp!")
    else:
        print(f"  Tìm thấy {len(ket_qua)} tài liệu liên quan:")
        for idx, item in enumerate(ket_qua, start=1):
            print(f"  [{idx}] {item.parent.name} / {item.name}")
        chon = input("\n👉 Nhập số để mở tài liệu (Enter để quay lại): ").strip()
        if chon.isdigit() and 1 <= int(chon) <= len(ket_qua):
            xem_ly_thuyet_md(ket_qua[int(chon) - 1])
        return
    input("\n👉 Nhấn Enter để quay lại Menu chính...")


def main():
    while True:
        hien_thi_menu_chinh()
        chon = input("👉 Nhập lựa chọn của bạn: ").strip()
        if chon == "0":
            print("\n👋 Chúc bạn học lập trình Python thật vui và hiệu quả! Hẹn gặp lại!\n")
            break
        elif chon.upper() == "S":
            tim_kiem_tu_khoa()
        elif chon.isdigit() and 1 <= int(chon) <= len(DANH_SACH_MODULE):
            folder, mo_ta = DANH_SACH_MODULE[int(chon) - 1]
            vao_module(folder, mo_ta)
        else:
            print("⚠️ Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()

