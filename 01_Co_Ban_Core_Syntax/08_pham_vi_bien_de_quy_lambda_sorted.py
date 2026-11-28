"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 01_Co_Ban_Core_Syntax
Bài học: 08_pham_vi_bien_de_quy_lambda_sorted.py
Tags: #scope #LEGB #global #nonlocal #recursion #lambda #sorted #map #filter
Cấp độ: Cơ bản
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu phạm vi biến theo quy tắc LEGB, global và nonlocal.
2. Viết đệ quy, biết giới hạn recursion và dùng cache.
3. Dùng lambda, sorted/key/reverse, map, filter, min/max với key.
"""

import sys
from functools import lru_cache

# ---------- PHẠM VI BIẾN ----------
ten = "Toàn cục (Global)"


def ham_ngoai():
    ten = "Bao quanh (Enclosing)"

    def ham_trong():
        ten = "Cục bộ (Local)"
        return ten

    return ham_trong(), ten


dem = 0


def tang_global():
    global dem          # xin phép sửa biến bên ngoài hàm
    dem += 1


def tao_bo_dem():
    so = 0

    def tang():
        nonlocal so     # sửa biến của hàm bao quanh
        so += 1
        return so

    return tang


def phan_1_pham_vi():
    print("[PHẦN 1: PHẠM VI BIẾN - LEGB]")
    trong, ngoai = ham_ngoai()
    print(f"Trong cùng: {trong} | Hàm ngoài: {ngoai} | Ngoài cùng: {ten}")
    tang_global()
    tang_global()
    print(f"dem sau 2 lần tang_global() = {dem}")
    bd = tao_bo_dem()
    print(f"Bộ đếm: {bd()}, {bd()}, {bd()}")

    def loi_thieu_global():
        dem += 1        # không khai báo global -> lỗi
    try:
        loi_thieu_global()
    except UnboundLocalError as e:
        print(f"Lỗi: {e}")


# ---------- ĐỆ QUY ----------
def giai_thua(n):
    if n <= 1:                  # điều kiện dừng
        return 1
    return n * giai_thua(n - 1)


def fib_cham(n):
    return n if n < 2 else fib_cham(n - 1) + fib_cham(n - 2)


@lru_cache(maxsize=None)
def fib_nhanh(n):
    return n if n < 2 else fib_nhanh(n - 1) + fib_nhanh(n - 2)


def dem_nguoc_vo_han(n):
    return dem_nguoc_vo_han(n + 1)   # thiếu điều kiện dừng


def phan_2_de_quy():
    print("\n[PHẦN 2: ĐỆ QUY]")
    print(f"giai_thua(5) = {giai_thua(5)}")
    print(f"giai_thua(10) = {giai_thua(10)}")
    print(f"fib_cham(20) = {fib_cham(20)}")
    print(f"fib_nhanh(80) = {fib_nhanh(80)}")
    print(f"Thông tin cache: {fib_nhanh.cache_info()}")
    print(f"Giới hạn đệ quy mặc định: {sys.getrecursionlimit()}")
    try:
        dem_nguoc_vo_han(0)
    except RecursionError as e:
        print(f"Lỗi: RecursionError: {str(e)[:45]}")


def phan_3_lambda_sorted():
    print("\n[PHẦN 3: LAMBDA, SORTED, MAP, FILTER, MIN/MAX]")
    binh_phuong = lambda x: x * x
    print(f"binh_phuong(7) = {binh_phuong(7)}")

    so = [5, 2, 9, 1, 7]
    print(f"sorted tăng  : {sorted(so)}")
    print(f"sorted giảm  : {sorted(so, reverse=True)}")
    print(f"gốc không đổi: {so}")

    hoc_sinh = [("An", 8.5), ("Bình", 9.0), ("Chi", 7.0), ("Dũng", 9.0)]
    print(f"Theo điểm giảm: {sorted(hoc_sinh, key=lambda h: h[1], reverse=True)}")
    tu = ["chuối", "ổi", "xoài", "bưởi", "na"]
    print(f"Theo độ dài   : {sorted(tu, key=len)}")
    print(f"Theo (-điểm, tên): {sorted(hoc_sinh, key=lambda h: (-h[1], h[0]))}")

    print(f"map  nhân đôi : {list(map(lambda x: x * 2, so))}")
    print(f"filter số lẻ  : {list(filter(lambda x: x % 2 == 1, so))}")
    print(f"max theo điểm : {max(hoc_sinh, key=lambda h: h[1])}")
    print(f"min theo điểm : {min(hoc_sinh, key=lambda h: h[1])}")
    print(f"Từ dài nhất   : {max(tu, key=len)}")


def main():
    print("=" * 70)
    print("BÀI 08: PHẠM VI BIẾN, ĐỆ QUY, LAMBDA, SORTED")
    print("=" * 70)
    phan_1_pham_vi()
    phan_2_de_quy()
    phan_3_lambda_sorted()
    print("\n" + "=" * 70)
    print("HOÀN TẤT BÀI 08!")
    print("=" * 70)


if __name__ == "__main__":
    main()
