"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 01_Co_Ban_Core_Syntax
Bài học: 07_nhap_du_lieu_input_va_kiem_tra.py
Tags: #input #try_except #ValueError #validate #while_true
Cấp độ: Cơ bản
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu input() luôn trả về chuỗi và cách ép kiểu.
2. Bắt lỗi ValueError bằng try/except.
3. Viết vòng lặp nhập lại cho tới khi hợp lệ (while True).
4. Kiểm tra email, số điện thoại, số trong khoảng.

LƯU Ý: File này KHÔNG chờ gõ phím. Ta mô phỏng người dùng bằng một danh sách
câu trả lời cố định; lớp NguoiDungGia với phương thức .input() đóng vai hàm input().
"""

import re


class NguoiDungGia:
    """Giả lập bàn phím: mỗi lần gọi sẽ 'gõ' câu trả lời kế tiếp."""

    def __init__(self, cac_cau_tra_loi):
        self.hang_doi = list(cac_cau_tra_loi)

    def input(self, loi_nhac=""):
        cau = self.hang_doi.pop(0)
        print(f"{loi_nhac}{cau}   <- (giả lập người dùng gõ)")
        return cau


def doc_so_nguyen(nguoi_dung, loi_nhac):
    """Lặp cho tới khi người dùng nhập được số nguyên."""
    while True:
        s = nguoi_dung.input(loi_nhac)
        try:
            return int(s)
        except ValueError:
            print(f"  ! '{s}' không phải số nguyên, mời nhập lại.")


def doc_so_trong_khoang(nguoi_dung, loi_nhac, thap, cao):
    """Nhập số nguyên và kiểm tra nằm trong [thap, cao]."""
    while True:
        try:
            so = int(nguoi_dung.input(loi_nhac).strip())
        except ValueError:
            print("  ! Đó không phải là số.")
            continue
        if thap <= so <= cao:
            return so
        print(f"  ! Số phải nằm trong khoảng {thap}..{cao}.")


MAU_EMAIL = re.compile(r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$")


def la_email_hop_le(chuoi):
    return bool(MAU_EMAIL.match(chuoi))


def la_sdt_vn(chuoi):
    return chuoi.isdigit() and len(chuoi) == 10 and chuoi.startswith("0")


def phan_1_input_la_chuoi():
    print("[PHẦN 1: INPUT LUÔN LÀ CHUỖI]")
    nd = NguoiDungGia(["2000"])
    nam = nd.input("Nhập năm sinh: ")
    print(f"type(nam) = {type(nam).__name__}")
    try:
        print(2026 - nam)
    except TypeError as loi:
        print(f"Lỗi: {loi}")
    print(f"Sau khi int(): {2026 - int(nam)} tuổi")


def phan_2_try_except():
    print("\n[PHẦN 2: BẮT LỖI ValueError]")
    for s in ["25", "abc", "3.7", " 42 ", ""]:
        try:
            print(f"int({s!r}) = {int(s)}")
        except ValueError as loi:
            print(f"int({s!r}) -> ValueError: {loi}")
    print(f"float('3.7') = {float('3.7')}")


def phan_3_vong_lap_nhap_lai():
    print("\n[PHẦN 3: NHẬP LẠI TỚI KHI HỢP LỆ]")
    nd = NguoiDungGia(["abc", "", "17"])
    tuoi = doc_so_nguyen(nd, "Tuổi của bạn: ")
    print(f"=> Nhận được tuổi = {tuoi}")
    nd = NguoiDungGia(["mười", "15", "0", "7"])
    diem = doc_so_trong_khoang(nd, "Chấm điểm 1-10: ", 1, 10)
    print(f"=> Điểm hợp lệ = {diem}")


def phan_4_validate():
    print("\n[PHẦN 4: KIỂM TRA EMAIL VÀ SỐ ĐIỆN THOẠI]")
    for e in ["an@gmail.com", "an@gmail", "@gmail.com", "a.b+c@mail.vn"]:
        print(f"Email {e:<15} -> {'Hợp lệ' if la_email_hop_le(e) else 'Không hợp lệ'}")
    for p in ["0912345678", "912345678", "09123abc78"]:
        print(f"SĐT   {p:<12} -> {'Hợp lệ' if la_sdt_vn(p) else 'Không hợp lệ'}")


def phan_5_menu_while_true():
    print("\n[PHẦN 5: MENU VỚI while True VÀ break]")
    nd = NguoiDungGia(["1", "x", "2", "0"])
    while True:
        lc = nd.input("Chọn (1=Chào, 2=Giờ học, 0=Thoát): ").strip()
        if lc == "1":
            print("  Xin chào!")
        elif lc == "2":
            print("  Học Python lúc 20h.")
        elif lc == "0":
            print("  Tạm biệt!")
            break
        else:
            print("  Lựa chọn không có trong menu.")


def main():
    print("=" * 70)
    print("BÀI 07: NHẬP DỮ LIỆU VÀ KIỂM TRA HỢP LỆ")
    print("=" * 70)
    phan_1_input_la_chuoi()
    phan_2_try_except()
    phan_3_vong_lap_nhap_lai()
    phan_4_validate()
    phan_5_menu_while_true()
    print("\n" + "=" * 70)
    print("HOÀN TẤT BÀI 07!")
    print("=" * 70)


if __name__ == "__main__":
    main()
