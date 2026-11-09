"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap
Bài học: 01_tinh_nang_python_312_313.py
Tags: #python312 #python313 #pep701 #pep695 #pep702 #fstrings #deprecated
Cấp độ: Nâng cao
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Trải nghiệm cải tiến F-Strings mang tính cách mạng (PEP 701).
2. Sử dụng decorator `@warnings.deprecated` (PEP 702) đánh dấu hàm lỗi thời chuẩn mực.
3. Nắm bắt các cải tiến phân tích thông báo lỗi cú pháp chính xác.
"""

import warnings
from warnings import deprecated


# 1. PEP 702: ĐÁNH DẤU HÀM SẮP BỊ LOẠI BỎ (DEPRECATED)
@deprecated("Hàm 'tinh_tong_cu' sẽ bị khai tử trong bản tiếp theo. Hãy dùng sum()!")
def tinh_tong_cu(a: int, b: int) -> int:
    return a + b


def demo_pep701_fstrings() -> None:
    """
    PEP 701: Cho phép dấu nháy trùng lặp lồng nhau, biểu thức phức tạp trong f-string.
    """
    print("\n--- 1. CẢI TIẾN F-STRINGS (PEP 701) ---")
    danh_sach = ["Python", "Rust", "Golang"]

    print("--- INPUT ---: danh_sach = ['Python', 'Rust', 'Golang']")
    # Trước Python 3.12, việc dùng cùng dấu nháy kép bên trong f-string kép sẽ gây cú pháp lỗi
    ket_qua = f"Các ngôn ngữ được chọn: {", ".join([f"#{item.upper()}" for item in danh_sach])}"

    print("--- OUTPUT ---:")
    print(f"  * Kết quả f-string lồng nhau: {ket_qua}")


def demo_pep702_deprecated() -> None:
    """
    Minh họa cảnh báo DeprecationWarning có cấu trúc.
    """
    print("\n--- 2. CẢNH BÁO HÀM LỖI THỜI (@WARNINGS.DEPRECATED - PEP 702) ---")
    print("--- INPUT ---: Gọi hàm tinh_tong_cu(10, 20)")
    print("--- OUTPUT ---:")
    with warnings.catch_warnings(record=True) as canhan:
        warnings.simplefilter("always")
        tong = tinh_tong_cu(10, 20)
        print(f"  * Kết quả tính: {tong}")
        if canhan:
            print(f"  * Cảnh báo bắt được: {canhan[-1].message}")


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 08_01: TÍNH NĂNG NỔI BẬT TRÊN PYTHON 3.12 VÀ 3.13")
    print("=" * 70)
    demo_pep701_fstrings()
    demo_pep702_deprecated()
    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()
