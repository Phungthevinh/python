"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 05_Chuyen_Sau_Advanced_Python
Bài học: 04_functional_programming_itertools_functools.py
Tags: #functional #itertools #functools #lru_cache #partial #memoization
Cấp độ: Nâng cao
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Tăng tốc quy hoạch động bằng kỹ thuật Memoization với `@functools.cache` / `@lru_cache`.
2. Tạo hàm mới từ hàm có sẵn bằng cách cố định tham số với `functools.partial`.
3. Sử dụng các công cụ kết hợp dữ liệu mạnh mẽ của `itertools`: `chain`, `groupby`, `product`.
4. Viết mã nguồn theo phong cách Lập trình hàm (Functional Programming) tinh gọn.
"""

import functools
import itertools


# 1. MEMOIZATION VỚI @CACHE
@functools.cache
def fibonacci_de_quy(n: int) -> int:
    """Tính Fibonacci bằng đệ quy. Nhờ @cache, độ phức tạp giảm từ O(2^n) xuống O(n)."""
    if n < 2:
        return n
    return fibonacci_de_quy(n - 1) + fibonacci_de_quy(n - 2)


# 2. CURRYING VỚI FUNCTOOLS.PARTIAL
def tinh_thue_vat(gia_tien: float, muc_thue: float) -> float:
    return gia_tien * (1 + muc_thue)


# Tạo hàm chuyên dụng tính thuế VAT 10% và VAT 8%
tinh_vat_10 = functools.partial(tinh_thue_vat, muc_thue=0.10)
tinh_vat_8 = functools.partial(tinh_thue_vat, muc_thue=0.08)


# 3. ITERTOOLS COMBINATIONS
def demo_itertools() -> None:
    print("\n--- 2. CÔNG CỤ TỔ HỢP ITERTOOLS ---")
    
    # Ghép chuỗi (chain)
    ds1 = [1, 2, 3]
    ds2 = [4, 5, 6]
    ghep = list(itertools.chain(ds1, ds2))
    print(f"itertools.chain({ds1}, {ds2}) -> {ghep}")

    # Tích Descartes (Cartesian product)
    kich_co = ["S", "M", "L"]
    mau_sac = ["Đỏ", "Xanh"]
    san_pham = list(itertools.product(kich_co, mau_sac))
    print(f"\nPhối hợp size và màu (product):\n  {san_pham}")

    # Nhóm dữ liệu (groupby)
    du_lieu = [
        {"vung": "Bắc", "doanh_thu": 100},
        {"vung": "Bắc", "doanh_thu": 200},
        {"vung": "Nam", "doanh_thu": 150},
        {"vung": "Nam", "doanh_thu": 300},
    ]
    print("\nNhóm doanh thu theo vùng (groupby):")
    # Cần sắp xếp trước khi groupby
    du_lieu_sorted = sorted(du_lieu, key=lambda x: x["vung"])
    for vung, items in itertools.groupby(du_lieu_sorted, key=lambda x: x["vung"]):
        tong_vung = sum(i["doanh_thu"] for i in items)
        print(f"  * Miền {vung}: Tổng doanh thu = {tong_vung} triệu VND")


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 05_04: LẬP TRÌNH HÀM VỚI ITERTOOLS VÀ FUNCTOOLS")
    print("=" * 70)

    # 1. Cache
    print("\n--- 1. MEMOIZATION VỚI @FUNCTOOLS.CACHE ---")
    print("--- INPUT ---: Tính Fibonacci(50) đệ quy (vốn mất hàng thế kỷ nếu không cache)")
    print("--- OUTPUT ---:")
    ket_qua_fib = fibonacci_de_quy(50)
    print(f"  * Fibonacci(50) = {ket_qua_fib:,}")
    print(f"  * Thông tin cache hit/miss: {fibonacci_de_quy.cache_info()}")

    # 2. Partial
    print("\n--- 2. CỐ ĐỊNH THAM SỐ VỚI FUNCTOOLS.PARTIAL ---")
    print("--- INPUT ---: Sản phẩm giá 500,000 VND")
    print("--- OUTPUT ---:")
    print(f"  * Giá sau thuế 10%: {tinh_vat_10(500_000):,.0f} VND")
    print(f"  * Giá sau thuế 8% : {tinh_vat_8(500_000):,.0f} VND")

    # 3. Itertools
    demo_itertools()

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()

