"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 13_Thu_Vien_Chuan_Thuong_Dung
Bài học: 02_regex_bieu_thuc_chinh_quy.py
Tags: #regex #re #pattern #search #match #findall #sub #named_groups
Cấp độ: Nâng cao
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu Regex: Kính lúp tìm kiếm văn bản theo mẫu hình học (Pattern matching).
2. Dùng re.search, re.match, re.fullmatch, re.findall, re.sub.
3. Bắt nhóm (Groups) và nhóm có tên (Named Groups (?P<name>...)).
4. Phân biệt cạm bẫy tham lam (Greedy) vs lười biếng (Lazy / Non-greedy).
5. Ứng dụng xác thực Email, Số điện thoại Việt Nam, trích xuất ngày tháng.
"""

import re


def phan_1_cac_ham_co_ban():
    print("[PHẦN 1: CÁC HÀM TÌM KIẾM CƠ BẢN]")
    van_ban = "Mã đơn hàng: DH-12345 đặt ngày 2026-11-10 bởi khách An."

    # 1. re.search: Tìm khớp đầu tiên ở bất kỳ vị trí nào
    khop = re.search(r"DH-\d+", van_ban)
    if khop:
        print(f"  re.search tìm thấy: '{khop.group()}' tại vị trí {khop.span()}")

    # 2. re.match: Chỉ tìm khớp ngay từ ĐẦU chuỗi
    print("  re.match từ đầu chuỗi 'Mã' :", bool(re.match(r"Mã", van_ban)))
    print("  re.match tìm 'DH' từ đầu :", bool(re.match(r"DH", van_ban)))

    # 3. re.findall: Tìm TẤT CẢ các khớp và trả về list
    cac_so = re.findall(r"\d+", van_ban)
    print(f"  re.findall các cụm số    : {cac_so}")

    # 4. re.sub: Tìm và thay thế bằng mẫu mới
    van_ban_an = re.sub(r"\d+", "XXX", van_ban)
    print(f"  re.sub ẩn toàn bộ số     : {van_ban_an}")


def phan_2_nhom_va_named_groups():
    print("\n[PHẦN 2: NHÓM (GROUPS) VÀ NHÓM CÓ TÊN (?P<name>)]")
    ngay_str = "Hạn chót: 2026-11-20"

    # Dùng nhóm thông thường ( )
    mau = r"(\d{4})-(\d{2})-(\d{2})"
    m = re.search(mau, ngay_str)
    if m:
        nam, thang, ngay = m.groups()
        print(f"  Tách thông thường: Ngày {ngay}, Tháng {thang}, Năm {nam}")

    # Dùng nhóm có tên (?P<name>...) -> Code đọc cực kỳ trong sáng
    mau_ten = r"(?P<nam>\d{4})-(?P<thang>\d{2})-(?P<ngay>\d{2})"
    m_ten = re.search(mau_ten, ngay_str)
    if m_ten:
        d = m_ten.groupdict()
        print(f"  Tách theo groupdict(): {d}")
        print(f"  Năm={d['nam']}, Tháng={d['thang']}, Ngày={d['ngay']}")


def phan_3_tham_lam_vs_luoi_bieng():
    print("\n[PHẦN 3: THAM LAM (GREEDY) VS LƯỜI BIẾNG (LAZY)]")
    html = "<b>Đoạn 1</b> và <b>Đoạn 2</b>"

    # Tham lam (mặc định .*): Nuốt từ thẻ <b> đầu tiên đến tận thẻ </b> CUỐI CÙNG!
    khop_tham_lam = re.findall(r"<b>.*</b>", html)
    print(f"  Tham lam (.*) : {khop_tham_lam}")

    # Lười biếng (thêm ? -> .*?): Dừng lại ngay khi gặp thẻ </b> đầu tiên!
    khop_luoi = re.findall(r"<b>.*?</b>", html)
    print(f"  Lười biếng (.*?) : {khop_luoi}")


def phan_4_xac_thuc_thuc_te():
    print("\n[PHẦN 4: ỨNG DỤNG THỰC TẾ XÁC THỰC EMAIL & SĐT VN]")
    # Regex số điện thoại di động VN: 10 chữ số, bắt đầu bằng 03, 05, 07, 08, 09
    mau_sdt = r"^0[35789]\d{8}$"
    cac_sdt = ["0912345678", "0888999111", "0123456789", "091234567"]
    for sdt in cac_sdt:
        hop_le = bool(re.fullmatch(mau_sdt, sdt))
        print(f"  SĐT '{sdt:<12}': {'✅ Hợp lệ' if hop_le else '❌ Không hợp lệ'}")

    # Regex Email cơ bản
    mau_email = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    cac_email = ["contact@python.org", "nguyen_an.99@gmail.com", "sai@email", "@domain.com"]
    for em in cac_email:
        hop_le = bool(re.fullmatch(mau_email, em))
        print(f"  Email '{em:<25}': {'✅ Hợp lệ' if hop_le else '❌ Không hợp lệ'}")


def main():
    print("=" * 70)
    print("BÀI 02: REGEX - BIỂU THỨC CHÍNH QUY TRONG PYTHON")
    print("=" * 70)

    phan_1_cac_ham_co_ban()
    phan_2_nhom_va_named_groups()
    phan_3_tham_lam_vs_luoi_bieng()
    phan_4_xac_thuc_thuc_te()

    print("\n" + "=" * 70)
    print("HOÀN TẤT BÀI 02 REGEX!")
    print("=" * 70)


if __name__ == "__main__":
    main()

