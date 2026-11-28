"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 05_Chuyen_Sau_Advanced_Python
Bài học: 04_functional_programming_itertools_functools.py
Tags: #functional #itertools #functools #cache #partial #reduce #groupby #combinations
Cấp độ: Nâng cao (Giải thích từng bước cho người mới chuyển tiếp)
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu tư duy Lập trình hàm (Functional Programming): Pure functions & tính bất biến.
2. Tăng tốc quy hoạch động bằng kỹ thuật Memoization với `@functools.cache` / `@lru_cache`.
3. Tạo hàm mới từ hàm có sẵn bằng cách cố định tham số với `functools.partial`.
4. Rút gọn mảng dữ liệu về giá trị duy nhất với `functools.reduce`.
5. Sử dụng các công cụ kết hợp dữ liệu mạnh mẽ của `itertools`: `chain`, `groupby`, `product`, `combinations`, `islice`.
"""

import functools
import itertools


# ==============================================================================
# 1. MEMOIZATION VỚI @CACHE (GIẢM O(2^n) XUỐNG O(n))
# ==============================================================================
@functools.cache
def fibonacci_de_quy(n: int) -> int:
    """
    Tính Fibonacci bằng đệ quy có nhớ (Memoization).
    Không có @cache: tính fib(50) mất hàng trăm năm.
    Có @cache: chỉ tốn 0.001 mili-giây!
    """
    if n < 2:
        return n
    return fibonacci_de_quy(n - 1) + fibonacci_de_quy(n - 2)


# ==============================================================================
# 2. CỐ ĐỊNH THAM SỐ VỚI FUNCTOOLS.PARTIAL
# ==============================================================================
def tinh_gia_sau_thue(gia_tien: float, muc_thue: float) -> float:
    return gia_tien * (1 + muc_thue)


# Tạo hàm chuyên dụng tính thuế VAT 10% và VAT 8%
tinh_vat_10 = functools.partial(tinh_gia_sau_thue, muc_thue=0.10)
tinh_vat_8 = functools.partial(tinh_gia_sau_thue, muc_thue=0.08)


# ==============================================================================
# 3. TÍCH LŨY MẢNG VỚI FUNCTOOLS.REDUCE
# ==============================================================================
def tinh_tich_danh_sach(danh_sach: list[int]) -> int:
    """Tích lũy từng cặp: ((1 * 2) * 3) * 4 ..."""
    return functools.reduce(lambda acc, x: acc * x, danh_sach, 1)


# ==============================================================================
# 4. BỘ CÔNG CỤ TỔ HỢP ITERTOOLS
# ==============================================================================
def demo_itertools() -> None:
    print("\n--- 3. CÔNG CỤ TỔ HỢP VÀ GOM NHÓM ITERTOOLS ---")

    # 4.1 Ghép chuỗi (chain)
    ds1 = [1, 2, 3]
    ds2 = [4, 5, 6]
    ghep = list(itertools.chain(ds1, ds2))
    print(f"  * itertools.chain({ds1}, {ds2}) -> {ghep}")

    # 4.2 Tích Descartes (Cartesian product)
    kich_co = ["S", "M", "L"]
    mau_sac = ["Đỏ", "Xanh"]
    san_pham = list(itertools.product(kich_co, mau_sac))
    print(f"  * itertools.product (size x màu, {len(san_pham)} loại): {san_pham[:4]}...")

    # 4.3 Tổ hợp chọn k phần tử từ n (combinations)
    nhan_su = ["An", "Bình", "Cường", "Dũng"]
    to_hop_2 = list(itertools.combinations(nhan_su, 2))
    print(f"  * itertools.combinations (chọn 2 từ 4 người): {to_hop_2}")

    # 4.4 Cắt lát lười (islice) và chia lô (batched - Python 3.12+)
    dem_vo_han = itertools.count(start=10, step=5)  # 10, 15, 20, 25, 30...
    nam_so_dau = list(itertools.islice(dem_vo_han, 5))
    print(f"  * itertools.islice (lấy 5 số đầu của chuỗi vô hạn): {nam_so_dau}")
    cac_lo = list(itertools.batched(range(1, 8), 3))
    print(f"  * itertools.batched (chia lô 3 phần tử): {cac_lo}")

    # 4.5 Nhóm dữ liệu (groupby - Dữ liệu cố tình xen kẽ nên BẮT BUỘC phải sorted trước!)
    du_lieu = [
        {"vung": "Bắc", "doanh_thu": 100},
        {"vung": "Nam", "doanh_thu": 150},
        {"vung": "Bắc", "doanh_thu": 200},
        {"vung": "Nam", "doanh_thu": 300},
    ]
    du_lieu_sorted = sorted(du_lieu, key=lambda x: x["vung"])
    print("  * itertools.groupby (Nhóm doanh thu theo vùng miền):")
    for vung, items in itertools.groupby(du_lieu_sorted, key=lambda x: x["vung"]):
        tong_vung = sum(i["doanh_thu"] for i in items)
        print(f"    - Miền {vung}: Tổng doanh thu = {tong_vung} triệu VND")


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 05_04: LẬP TRÌNH HÀM VỚI ITERTOOLS VÀ FUNCTOOLS")
    print("=" * 70)

    # 1. Cache
    print("\n--- 1. MEMOIZATION VỚI @FUNCTOOLS.CACHE ---")
    print("--- INPUT ---: Tính Fibonacci(50) đệ quy")
    print("--- OUTPUT ---:")
    ket_qua_fib = fibonacci_de_quy(50)
    print(f"  * Fibonacci(50) = {ket_qua_fib:,}")
    print(f"  * Thông tin cache hit/miss: {fibonacci_de_quy.cache_info()}")

    # 2. Partial & Reduce
    print("\n--- 2. CỐ ĐỊNH THAM SỐ (PARTIAL) VÀ TÍCH LŨY (REDUCE) ---")
    print("--- INPUT ---: Sản phẩm giá 500,000 VND và danh sách [2, 3, 4, 5]")
    print("--- OUTPUT ---:")
    print(f"  * Giá sau thuế VAT 10%: {tinh_vat_10(500_000):,.0f} VND")
    print(f"  * Giá sau thuế VAT 8% : {tinh_vat_8(500_000):,.0f} VND")
    tich = tinh_tich_danh_sach([2, 3, 4, 5])
    print(f"  * Tích lũy phép nhân 2*3*4*5 (reduce): {tich}")

    # 3. Itertools
    demo_itertools()

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()
