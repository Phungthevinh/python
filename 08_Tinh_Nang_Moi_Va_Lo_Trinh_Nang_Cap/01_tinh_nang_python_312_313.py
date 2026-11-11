"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap
Bài học: 01_tinh_nang_python_312_313.py
Tags: #python312 #python313 #pep701 #pep695 #pep702 #pep703 #fstrings #deprecated
Cấp độ: Nâng cao (Giải thích từng bước cho người mới chuyển tiếp)
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Trải nghiệm cải tiến F-Strings mang tính cách mạng (PEP 701).
2. Nắm vững cú pháp định nghĩa kiểu dữ liệu mới PEP 695 (`type` keyword & generics).
3. Sử dụng decorator `@warnings.deprecated` (PEP 702) đánh dấu hàm lỗi thời chuẩn mực.
4. Kiểm tra các năng lực runtime mới trong Python 3.13 (JIT & Free-threaded status).
"""

import sys
import warnings
from warnings import deprecated

# ==============================================================================
# 1. PEP 695 (PYTHON 3.12+): CÚ PHÁP ĐỊNH NGHĨA KIỂU TƯỜNG MINH
# ==============================================================================
type BanDoDiem[T] = dict[str, T]


def tim_max_generic[T](a: T, b: T) -> T:
    """Hàm generic ngắn gọn không cần khai báo TypeVar rườm rà."""
    return a if a > b else b


# ==============================================================================
# 2. PEP 702 (PYTHON 3.13+): ĐÁNH DẤU HÀM LỖI THỜI VỚI @DEPRECATED
# ==============================================================================
@deprecated("Hàm 'tinh_tong_cu' sẽ bị khai tử trong bản tiếp theo. Hãy dùng sum()!")
def tinh_tong_cu(a: int, b: int) -> int:
    return a + b


def demo_pep701_fstrings() -> None:
    """PEP 701: Cho phép dấu nháy trùng lặp lồng nhau, biểu thức phức tạp trong f-string."""
    print("\n--- 1. CẢI TIẾN F-STRINGS (PEP 701) ---")
    danh_sach = ["Python", "Rust", "Golang"]
    print("--- INPUT ---: danh_sach = ['Python', 'Rust', 'Golang']")

    # Trước Python 3.12, việc dùng cùng dấu nháy kép bên trong f-string kép sẽ gây SyntaxError
    ket_qua = f"Các ngôn ngữ được chọn: {", ".join([f"#{item.upper()}" for item in danh_sach])}"
    print(f"--- OUTPUT ---: Kết quả f-string lồng nhau: {ket_qua}")


def demo_pep695_generics() -> None:
    """Minh họa Type Parameter Syntax của Python 3.12+."""
    print("\n--- 2. CÚ PHÁP GENERICS MỚI (PEP 695) ---")
    diem_so: BanDoDiem[float] = {"Toán": 9.5, "Lý": 8.7}
    lon_nhat = tim_max_generic(105, 88)
    print(f"--- INPUT ---: So sánh max(105, 88) và Map điểm {diem_so}")
    print(f"--- OUTPUT ---: Max = {lon_nhat} | Kiểu Map: {type(diem_so).__name__}")


def demo_pep702_deprecated() -> None:
    """Minh họa cảnh báo DeprecationWarning có cấu trúc."""
    print("\n--- 3. CẢNH BÁO HÀM LỖI THỜI (@WARNINGS.DEPRECATED - PEP 702) ---")
    print("--- INPUT ---: Gọi hàm tinh_tong_cu(10, 20)")
    print("--- OUTPUT ---:")
    with warnings.catch_warnings(record=True) as canhan:
        warnings.simplefilter("always")
        tong = tinh_tong_cu(10, 20)
        print(f"  * Kết quả tính: {tong}")
        if canhan:
            print(f"  * Cảnh báo bắt được: {canhan[-1].message}")


def demo_python313_runtime() -> None:
    """Kiểm tra các thông số runtime của Python 3.13+."""
    print("\n--- 4. THÔNG SỐ RUNTIME PYTHON 3.13+ ---")
    ver = sys.version.split()[0]
    print(f"  * Phiên bản Python: {ver}")
    # Kiểm tra cờ GIL
    co_gil = sys._is_gil_enabled() if hasattr(sys, "_is_gil_enabled") else True
    print(f"  * Trạng thái Khóa GIL: {'BẬT (Standard GIL)' if co_gil else 'TẮT (Free-threaded 🚀)'}")


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 08_01: TÍNH NĂNG NỔI BẬT TRÊN PYTHON 3.12 VÀ 3.13")
    print("=" * 70)
    demo_pep701_fstrings()
    demo_pep695_generics()
    demo_pep702_deprecated()
    demo_python313_runtime()
    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()
