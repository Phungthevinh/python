"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 01_Co_Ban_Core_Syntax
Bài học: 01_bien_va_kieu_du_lieu_nguyen_thuy.py
Tags: #variables #primitives #int #float #bool #str #type_casting #truthy_falsy #swap
Cấp độ: Cơ bản
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu bản chất biến trong Python: Biến chỉ là con trỏ (tham chiếu) tới vùng nhớ đối tượng.
2. Nắm vững các kiểu dữ liệu nguyên thủy (Primitive Types): int, float, bool, str, NoneType.
3. Kỹ thuật gán nhiều biến, hoán đổi giá trị (swap) và định dạng số lớn với dấu gạch dưới _.
4. Thành thạo ép kiểu dữ liệu (Type Casting) và phân biệt Truthy / Falsy.
5. Kiểm tra kiểu dữ liệu với type() và isinstance().
"""

import sys


def demo_kieu_so() -> None:
    """
    Minh họa kiểu số nguyên (int), số thực (float), số phức (complex) và số lớn vô hạn.
    """
    print("\n--- 1. CÁC KIỂU DỮ LIỆU SỐ HỌC (NUMERIC TYPES) ---")
    
    # Input
    so_nguyen: int = 42
    so_thuc: float = 3.1415926535
    so_lon: int = 10**30  # Python hỗ trợ số nguyên lớn tùy ý (Arbitrary-precision integer)
    tien_trieu: int = 1_500_000  # Dấu _ giúp dễ đọc số tiền lớn
    so_phuc: complex = 3 + 4j
    
    print("--- INPUT ---")
    print(f"so_nguyen   = {so_nguyen}")
    print(f"so_thuc     = {so_thuc}")
    print(f"tien_trieu  = {tien_trieu} (viết là 1_500_000)")
    print(f"so_lon      = 10**30")
    print(f"so_phuc     = {so_phuc}")

    print("--- OUTPUT ---")
    print(f"Giá trị so_nguyen: {so_nguyen} | Kiểu: {type(so_nguyen).__name__}")
    print(f"Giá trị so_thuc  : {so_thuc:.2f} | Kiểu: {type(so_thuc).__name__}")
    print(f"Định dạng tiền   : {tien_trieu:,} VND")
    print(f"Giá trị so_lon   : {so_lon} | Số chữ số: {len(str(so_lon))}")
    print(f"Giá trị so_phuc  : Phần thực={so_phuc.real}, Phần ảo={so_phuc.imag}")


def demo_gan_nhieu_bien_va_hoan_doi() -> None:
    """
    Minh họa gán nhiều biến đồng thời và hoán đổi giá trị không cần biến tạm.
    """
    print("\n--- 2. GÁN NHIỀU BIẾN VÀ HOÁN ĐỔI GIÁ TRỊ (SWAPPING) ---")
    
    # Multiple assignment
    x, y, z = 10, 20, 30
    print("--- INPUT ---")
    print(f"Khởi tạo: x={x}, y={y}, z={z}")

    # Hoán đổi giá trị x và y trong 1 dòng:
    x, y = y, x

    print("--- OUTPUT ---")
    print(f"Sau lệnh 'x, y = y, x' -> x={x}, y={y}")


def demo_kieu_chuoi_va_boolean() -> None:
    """
    Minh họa chuỗi ký tự (str), logic (bool), giá trị rỗng (NoneType).
    """
    print("\n--- 3. CHUỖI KÝ TỰ, BOOLEAN VÀ NONETYPE ---")
    
    # Input
    chuoi_don: str = "Lập trình viên Python"
    f_string_demo: str = f"Phiên bản runtime: {sys.version.split()[0]}"
    co_hieu_luc: bool = True
    doi_tuong_null: None = None

    print("--- INPUT ---")
    print(f"chuoi_don = '{chuoi_don}'")
    print(f"co_hieu_luc = {co_hieu_luc}")
    print(f"doi_tuong_null = {doi_tuong_null}")

    print("--- OUTPUT ---")
    print(f"Độ dài chuỗi: {len(chuoi_don)} ký tự")
    print(f"Chuỗi in hoa: {chuoi_don.upper()}")
    print(f"Kết quả F-String hiện đại: {f_string_demo}")
    print(f"Kiểm tra isinstance(co_hieu_luc, bool): {isinstance(co_hieu_luc, bool)}")
    print(f"Kiểm tra doi_tuong_null is None: {doi_tuong_null is None}")


def demo_truthy_falsy() -> None:
    """
    Minh họa các giá trị mang chân trị Đúng (Truthy) và Sai (Falsy).
    """
    print("\n--- 4. KHÁI NIỆM TRUTHY VÀ FALSY TRONG PYTHON ---")
    
    danh_sach_falsy = [0, 0.0, "", None, [], (), {}]
    print("--- INPUT / TEST FALSY ---")
    for val in danh_sach_falsy:
        print(f"bool({val!r:<10}) -> {bool(val)}")

    danh_sach_truthy = [1, -5, "Python", [1, 2], {"a": 1}]
    print("\n--- INPUT / TEST TRUTHY ---")
    for val in danh_sach_truthy:
        print(f"bool({val!r:<10}) -> {bool(val)}")


def demo_ep_kieu_va_tham_chieu() -> None:
    """
    Minh họa ép kiểu (Casting) và kiểm tra định danh bộ nhớ (Identity & Memory ID).
    """
    print("\n--- 5. ÉP KIỂU VÀ ĐỊNH DANH BỘ NHỚ (ID) ---")
    
    # Input
    chuoi_so = "12345"
    so_thuc_goc = 98.76

    # Casting
    so_nguyen_chuyen_doi = int(chuoi_so)
    so_nguyen_tu_thuc = int(so_thuc_goc)
    chuoi_nguoc_lai = str(so_thuc_goc)

    print("--- INPUT ---")
    print(f"chuoi_so = '{chuoi_so}', so_thuc_goc = {so_thuc_goc}")

    print("--- OUTPUT ---")
    print(f"int('{chuoi_so}') -> {so_nguyen_chuyen_doi} (kiểu: {type(so_nguyen_chuyen_doi).__name__})")
    print(f"int({so_thuc_goc})  -> {so_nguyen_tu_thuc} (bị cắt phần thập phân)")
    print(f"str({so_thuc_goc})  -> '{chuoi_nguoc_lai}' (kiểu: {type(chuoi_nguoc_lai).__name__})")

    # Cơ chế biến tham chiếu và id()
    # Hai đối tượng list độc lập có cùng nội dung nhưng nằm ở 2 vùng nhớ khác nhau
    a = [1, 2, 3]
    b = [1, 2, 3]
    print(f"\nKiểm tra vùng nhớ (a = {a}, b = {b}): id(a)={id(a)}, id(b)={id(b)}")
    print(f"Giá trị bằng nhau (a == b): {a == b}")
    print(f"Cùng đối tượng bộ nhớ (a is b): {a is b}")


if __name__ == "__main__":
    print("=" * 70)
    print("📘 BÀI 01_01: BIẾN VÀ CÁC KIỂU DỮ LIỆU NGUYÊN THỦY")
    print("=" * 70)
    demo_kieu_so()
    demo_gan_nhieu_bien_va_hoan_doi()
    demo_kieu_chuoi_va_boolean()
    demo_truthy_falsy()
    demo_ep_kieu_va_tham_chieu()
    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)
