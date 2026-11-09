"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 02_Cau_Truc_Du_Lieu_Collections
Bài học: 02_dictionary_va_set.py
Tags: #dict #set #frozenset #hash_table #dict_merge #set_operations
Cấp độ: Cơ bản đến Trung cấp
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu nguyên lý Bảng băm (Hash Table) đằng sau Dictionary và Set (Độ phức tạp tra cứu O(1)).
2. Sử dụng các phương thức an toàn: `.get()`, `.setdefault()`.
3. Làm chủ toán tử hợp nhất từ điển `|` và cập nhật `|=` (PEP 584).
4. Thành thạo các phép toán tập hợp đại số: Hội (|), Giao (&), Hiệu (-), Hiệu đối xứng (^).
"""


def demo_dictionary_hien_dai() -> None:
    """
    Minh họa các kỹ thuật với Dictionary và toán tử gộp từ điển.
    """
    print("\n--- 1. TỪ ĐIỂN (DICTIONARY): TRA CỨU VÀ HỢP NHẤT ---")
    
    # Input
    cau_hinh_goc = {"theme": "light", "font_size": 14, "auto_save": True}
    cau_hinh_nguoi_dung = {"theme": "dark", "zoom": 120}

    print("--- INPUT ---")
    print(f"cau_hinh_goc        = {cau_hinh_goc}")
    print(f"cau_hinh_nguoi_dung = {cau_hinh_nguoi_dung}")

    print("--- OUTPUT ---")
    # Toán tử hợp nhất | (PEP 584) - bên phải sẽ ghi đè giá trị trùng lặp của bên trái
    cau_hinh_cuoi_cung = cau_hinh_goc | cau_hinh_nguoi_dung
    print(f"Hợp nhất cấu hình (goc | user): {cau_hinh_cuoi_cung}")

    # Truy xuất an toàn với .get() tránh lỗi KeyError
    ngon_ngu = cau_hinh_cuoi_cung.get("language", "vi-VN (mặc định)")
    print(f"Truy cập khóa 'language' không tồn tại: {ngon_ngu}")


def demo_tap_hop_set() -> None:
    """
    Minh họa các phép toán tập hợp (Set Operations) và loại bỏ phần tử trùng lặp.
    """
    print("\n--- 2. TẬP HỢP (SET): PHÉP TOÁN TOÁN HỌC ---")
    
    # Input
    danh_sach_co_trung = [1, 2, 2, 3, 4, 4, 4, 5]
    tap_ky_nang_backend = {"Python", "PostgreSQL", "Docker", "Redis"}
    tap_ky_nang_frontend = {"HTML", "CSS", "JavaScript", "Docker"}

    print("--- INPUT ---")
    print(f"danh_sach_co_trung   = {danh_sach_co_trung}")
    print(f"tap_ky_nang_backend  = {tap_ky_nang_backend}")
    print(f"tap_ky_nang_frontend = {tap_ky_nang_frontend}")

    print("--- OUTPUT ---")
    # 1. Khử trùng lặp
    tap_duy_nhat = set(danh_sach_co_trung)
    print(f"Khử trùng lặp qua set(): {tap_duy_nhat}")

    # 2. Phép giao (Intersection: &) - Kỹ năng chung của cả 2 phía
    ky_nang_chung = tap_ky_nang_backend & tap_ky_nang_frontend
    print(f"Giao (&) - Kỹ năng chung          : {ky_nang_chung}")

    # 3. Phép hội (Union: |) - Toàn bộ kỹ năng
    toan_bo_ky_nang = tap_ky_nang_backend | tap_ky_nang_frontend
    print(f"Hội (|) - Tất cả kỹ năng          : {toan_bo_ky_nang}")

    # 4. Phép hiệu (Difference: -) - Chỉ có ở Backend mà Frontend không có
    chi_backend = tap_ky_nang_backend - tap_ky_nang_frontend
    print(f"Hiệu (-) - Kỹ năng chỉ có ở Backend: {chi_backend}")

    # 5. Phép hiệu đối xứng (Symmetric Difference: ^) - Kỹ năng chỉ thuộc 1 bên
    khong_trung_nhau = tap_ky_nang_backend ^ tap_ky_nang_frontend
    print(f"Hiệu đối xứng (^)                 : {khong_trung_nhau}")


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 02_02: TỪ ĐIỂN (DICT) VÀ TẬP HỢP (SET)")
    print("=" * 70)
    demo_dictionary_hien_dai()
    demo_tap_hop_set()
    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()

