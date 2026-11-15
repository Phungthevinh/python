"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 01_Co_Ban_Core_Syntax
Bài học: 02_toan_tu_va_bieu_thuc.py
Tags: #operators #arithmetic #logical #walrus_operator #bitwise #precedence
Cấp độ: Cơ bản
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Thành thạo các toán tử số học: chia nguyên (//), chia thực (/), lũy thừa (**), chia dư (%).
2. Nắm vững toán tử so sánh, logic (short-circuit evaluation) và định danh (is vs ==).
3. Sử dụng thành thạo toán tử Walrus (:=) - Assignment Expression.
4. Hiểu bảng ưu tiên toán tử trong Python.
"""


def demo_toan_tu_so_hoc() -> None:
    """
    Minh họa các phép toán số học từ cơ bản đến lũy thừa và chia nguyên.
    """
    print("\n--- 1. CÁC PHÉP TOÁN SỐ HỌC (ARITHMETIC OPERATORS) ---")
    x, y = 17, 5

    print("--- INPUT ---")
    print(f"x = {x}, y = {y}")

    print("--- OUTPUT ---")
    print(f"Cộng       (x + y)  : {x + y}")
    print(f"Trừ        (x - y)  : {x - y}")
    print(f"Nhân       (x * y)  : {x * y}")
    print(f"Chia thực  (x / y)  : {x / y} (Luôn trả về float)")
    print(f"Chia nguyên(x // y) : {x // y} (Lấy phần nguyên sàn - floor div)")
    print(f"Chia dư    (x % y)  : {x % y} (Phần dư phép chia)")
    print(f"Lũy thừa   (x ** y) : {x ** y}")


def demo_logic_va_so_sanh() -> None:
    """
    Minh họa so sánh chuỗi liên hoàn, toán tử logic (and, or, not),
    cơ chế ngắn mạch (Short-circuit) và hàm all() / any().
    """
    print("\n--- 2. SO SÁNH LIÊN HOÀN VÀ TOÁN TỬ LOGIC (AND / OR / NOT) ---")
    diem_so = 85
    tuoi = 20
    co_the_sinh_vien = True
    bi_khoa_tai_khoan = False
    ten = ""
    danh_sach: list[int] = []

    print("--- INPUT ---")
    print(f"diem_so = {diem_so}, tuoi = {tuoi}, co_the_sinh_vien = {co_the_sinh_vien}")
    print(f"bi_khoa_tai_khoan = {bi_khoa_tai_khoan}, ten = '{ten}', danh_sach = {danh_sach}")

    print("--- OUTPUT ---")
    # Toán tử so sánh cơ bản (==, !=, >, <, >=, <=)
    print(f"So sánh bằng (diem_so == 85) : {diem_so == 85}")
    print(f"So sánh khác (diem_so != 100): {diem_so != 100}")

    # Python hỗ trợ so sánh liên hoàn (Chained comparisons)
    hop_le = 0 <= diem_so <= 100
    print(f"Kiểm tra 0 <= diem_so <= 100: {hop_le}")

    # Kết hợp and, or, not trong biểu thức điều kiện
    duoc_giam_gia = (tuoi < 22 and co_the_sinh_vien) or diem_so >= 90
    duoc_truy_cap = not bi_khoa_tai_khoan and co_the_sinh_vien
    print(f"Được giảm giá (and/or): {duoc_giam_gia}")
    print(f"Được truy cập (not/and): {duoc_truy_cap}")

    # Đánh giá ngắn mạch (Short-circuiting evaluation):
    # - 'or' trả về toán hạng Truthy đầu tiên (hoặc toán hạng cuối nếu đều Falsy)
    ten_hien_thi = ten or "Khách vô danh"
    print(f"Giá trị mặc định với 'or': '{ten_hien_thi}'")

    # - 'and' dừng ngay khi gặp Falsy, tránh lỗi IndexError khi danh_sach rỗng
    phan_tu_dau_la_10 = len(danh_sach) > 0 and danh_sach[0] == 10
    print(f"Kiểm tra an toàn danh_sach[0] == 10 với 'and': {phan_tu_dau_la_10}")
    print(f"'Admin' and 'OK' trả về giá trị toán hạng: {'Admin' and 'OK'}")

    # Gộp nhiều điều kiện sạch sẽ với all() và any()
    cac_dieu_kien = [tuoi >= 18, not bi_khoa_tai_khoan, 0 <= diem_so <= 100]
    print(f"Tất cả điều kiện đều đạt all(): {all(cac_dieu_kien)}")
    print(f"Có ít nhất 1 điều kiện đạt any([False, diem_so >= 80]): {any([False, diem_so >= 80])}")


def demo_toan_tu_walrus() -> None:
    """
    Minh họa toán tử Walrus (:=) - PEP 572.
    Cho phép vừa gán giá trị cho biến vừa trả về giá trị đó trong một biểu thức.
    """
    print("\n--- 3. TOÁN TỬ WALRUS (ASSIGNMENT EXPRESSION `:=`) ---")
    danh_sach_so = [4, 8, 15, 16, 23, 42]

    print("--- INPUT ---")
    print(f"danh_sach_so = {danh_sach_so}")

    print("--- OUTPUT ---")
    # Không dùng Walrus: phải tính len() ở dòng riêng hoặc tính lặp lại
    # Dùng Walrus: gán n = len(...) ngay trong câu lệnh if
    if (n := len(danh_sach_so)) > 5:
        print(f"Danh sách dài ({n} phần tử), hợp lệ để phân tích!")
    else:
        print(f"Danh sách quá ngắn ({n} phần tử).")


def demo_toan_tu_tap_hop_va_dinh_danh() -> None:
    """
    Minh họa toán tử thành viên (in / not in) và định danh (is / is not).
    """
    print("\n--- 4. THÀNH VIÊN (IN) VÀ ĐỊNH DANH ĐỐI TƯỢNG (IS) ---")
    tap_mau = ["cam", "táo", "xoài"]
    danh_sach_a = [1, 2, 3]
    danh_sach_b = [1, 2, 3]

    print("--- INPUT ---")
    print(f"tap_mau = {tap_mau}")
    print(f"danh_sach_a = {danh_sach_a}, danh_sach_b = {danh_sach_b}")

    print("--- OUTPUT ---")
    print(f"'táo' in tap_mau     : {'táo' in tap_mau}")
    print(f"'ổi' not in tap_mau  : {'ổi' not in tap_mau}")
    print(f"danh_sach_a == danh_sach_b (So sánh GIÁ TRỊ)    : {danh_sach_a == danh_sach_b}")
    print(f"danh_sach_a is danh_sach_b (So sánh ĐỊA CHỈ NHỚ): {danh_sach_a is danh_sach_b}")


if __name__ == "__main__":
    print("=" * 70)
    print("📘 BÀI 01_02: TOÁN TỬ VÀ BIỂU THỨC TRONG PYTHON")
    print("=" * 70)
    demo_toan_tu_so_hoc()
    demo_logic_va_so_sanh()
    demo_toan_tu_walrus()
    demo_toan_tu_tap_hop_va_dinh_danh()
    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)

