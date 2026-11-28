"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 01_Co_Ban_Core_Syntax
Bài học: 06_chuoi_string_va_phuong_thuc.py
Tags: #string #split #join #strip #f_string #slicing #unicode #raw_string
Cấp độ: Cơ bản
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Dùng thành thạo các phương thức chuỗi: strip, split, join, replace, find, startswith.
2. Định dạng chuỗi bằng f-string nâng cao.
3. Cắt chuỗi (slicing) và hiểu chuỗi là bất biến.
4. Làm việc với Unicode tiếng Việt, raw string, chuỗi nhiều dòng.

Chạy: python 06_chuoi_string_va_phuong_thuc.py  (không cần nhập gì từ bàn phím)
"""

import unicodedata


def phan_1_phuong_thuc_co_ban():
    print("[PHẦN 1: PHƯƠNG THỨC CƠ BẢN]")
    # Dữ liệu "bẩn" giống như người dùng gõ thừa khoảng trắng
    ten_tho = "   nguyễn văn an   "
    print(f"Gốc          : {ten_tho!r}")
    print(f"strip()      : {ten_tho.strip()!r}")          # bỏ khoảng trắng 2 đầu
    print(f"title()      : {ten_tho.strip().title()!r}")  # viết hoa chữ đầu mỗi từ
    print(f"upper()      : {ten_tho.strip().upper()!r}")

    cau = "táo,cam,xoài,ổi"
    ds = cau.split(",")                 # cắt chuỗi thành danh sách
    print(f"split(',')   : {ds}")
    print(f"join(' - ')  : {' - '.join(ds)}")             # ghép danh sách thành chuỗi
    print(f"replace()    : {cau.replace(',', ' | ')}")

    email = "an@gmail.com"
    print(f"find('@')    : {email.find('@')}")            # vị trí tìm thấy
    print(f"find('xyz')  : {email.find('xyz')}")          # không thấy -> -1
    print(f"startswith   : {email.startswith('an')}")
    print(f"endswith     : {email.endswith('.com')}")
    print(f"count('a')   : {email.count('a')}")


def phan_2_f_string():
    print("\n[PHẦN 2: F-STRING NÂNG CAO]")
    ten, gia, ti_le = "Cà phê", 45000, 0.1234
    print(f"|{ten:<10}|{gia:>10,}|")          # căn trái / căn phải + dấu phẩy ngăn nghìn
    print(f"|{ten:^10}|{gia:^10}|")           # căn giữa
    print(f"|{ten:*^12}|")                    # căn giữa, lấp ký tự *
    print(f"Tỉ lệ: {ti_le:.1%}  | Số: {3.14159:.2f} | Nhị phân: {10:b} | Số 0 đệm: {7:03d}")
    print(f"Biểu thức: {gia * 2:,} đồng | Gỡ lỗi: {gia=}")


def phan_3_slicing_bat_bien():
    print("\n[PHẦN 3: SLICING VÀ CHUỖI BẤT BIẾN]")
    s = "PYTHON"
    print(f"s[0]={s[0]}  s[-1]={s[-1]}  s[0:3]={s[0:3]}  s[2:]={s[2:]}  s[:2]={s[:2]}")
    print(f"s[::2]={s[::2]}  s[::-1]={s[::-1]}  (đảo ngược)")
    try:
        s[0] = "J"                    # chuỗi không cho sửa tại chỗ
    except TypeError as loi:
        print(f"Lỗi: {loi}")
    moi = "J" + s[1:]                 # tạo chuỗi mới
    print(f"Chuỗi mới: {moi} | Chuỗi cũ vẫn là: {s}")


def phan_4_unicode_tieng_viet():
    print("\n[PHẦN 4: UNICODE TIẾNG VIỆT]")
    tu = "Việt"
    print(f"len('{tu}') = {len(tu)} ký tự")
    print(f"encode utf-8 = {len(tu.encode('utf-8'))} byte -> {tu.encode('utf-8')}")
    print(f"ord('ệ') = {ord('ệ')}, chr(7879) = {chr(7879)}")
    # Cùng một chữ "é" có thể là 1 ký tự dựng sẵn (NFC) hoặc 2 ký tự (NFD)
    dung_san = "\u00e9"
    to_hop = "e\u0301"
    print(f"{dung_san} == {to_hop} ? {dung_san == to_hop}")
    print(f"Sau chuẩn hóa NFC: {unicodedata.normalize('NFC', to_hop) == dung_san}")
    # Bỏ dấu tiếng Việt
    nfd = unicodedata.normalize("NFD", "Nguyễn Đức Thắng")
    khong_dau = "".join(c for c in nfd if not unicodedata.combining(c)).replace("Đ", "D").replace("đ", "d")
    print(f"Bỏ dấu: {khong_dau}")


def phan_5_raw_va_nhieu_dong():
    print("\n[PHẦN 5: RAW STRING VÀ CHUỖI NHIỀU DÒNG]")
    thuong = "C:\\Users\\new"
    raw = r"C:\Users\new"
    print(f"Thường: {thuong} | Raw: {raw} | Giống nhau: {thuong == raw}")
    sai = "C:\new"                    # \n bị hiểu là xuống dòng
    print(f"Bẫy \\n  : {sai!r}")
    thu = """Kính gửi anh An,
    Hẹn gặp anh lúc 9h.
Trân trọng."""
    print(thu)
    print(f"Số dòng: {len(thu.splitlines())}")


def main():
    print("=" * 70)
    print("BÀI 06: CHUỖI (STRING) VÀ CÁC PHƯƠNG THỨC")
    print("=" * 70)
    phan_1_phuong_thuc_co_ban()
    phan_2_f_string()
    phan_3_slicing_bat_bien()
    phan_4_unicode_tieng_viet()
    phan_5_raw_va_nhieu_dong()
    print("\n" + "=" * 70)
    print("HOÀN TẤT BÀI 06!")
    print("=" * 70)


if __name__ == "__main__":
    main()
