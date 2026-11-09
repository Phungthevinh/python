"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 05_Chuyen_Sau_Advanced_Python
Bài học: 02_decorator_va_closure.py
Tags: #closure #decorator #functools_wraps #retry_decorator #metaprogramming
Cấp độ: Nâng cao
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu nguyên lý Hàm hạng nhất (First-class Function) và Vùng bao đóng (Closure).
2. Xây dựng hàm Decorator chuẩn mực với `functools.wraps` bảo toàn metadata.
3. Tạo Decorator nhận tham số cấu hình (ví dụ: `@thu_lai_khi_loi(so_lan=3)`).
4. Áp dụng Decorator ghi nhật ký và kiểm soát quyền truy cập.
"""

import time
import functools
from typing import Callable, Any


# 1. CLOSURE (VÙNG BAO ĐÓNG)
def tao_ham_tinh_luy_thua(so_mu: int) -> Callable[[int], int]:
    """Hàm tạo đóng gói biến `so_mu` vào không gian tên của hàm con bên trong."""
    def tinh(co_so: int) -> int:
        return co_so ** so_mu
    return tinh


# 2. DECORATOR ĐO THỜI GIAN THỰC THI (BENCHMARK)
def do_thoi_gian(func: Callable[..., Any]) -> Callable[..., Any]:
    @functools.wraps(func)  # Giữ lại __name__, __doc__ của hàm gốc
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        bat_dau = time.perf_counter()
        ket_qua = func(*args, **kwargs)
        ket_thuc = time.perf_counter()
        print(f"  ⏱️ Hàm [{func.__name__}] chạy trong: {(ket_thuc - bat_dau)*1000:.4f} ms")
        return ket_qua
    return wrapper


# 3. DECORATOR CÓ THAM SỐ CẤU HÌNH (@thu_lai_khi_loi)
def thu_lai_khi_loi(so_lan: int = 3) -> Callable[..., Any]:
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            lan_thu = 0
            while lan_thu < so_lan:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    lan_thu += 1
                    print(f"  ⚠️ Lần thử {lan_thu}/{so_lan} thất bại ({e}). Thử lại...")
                    if lan_thu >= so_lan:
                        raise e
        return wrapper
    return decorator


# --- ÁP DỤNG TRÊN CÁC HÀM CỤ THỂ ---
@do_thoi_gian
def tinh_giai_thua(n: int) -> int:
    """Tính giai thừa n!"""
    ket_qua = 1
    for i in range(1, n + 1):
        ket_qua *= i
    return ket_qua


bien_dem_demo = 0

@thu_lai_khi_loi(so_lan=3)
def ket_noi_dich_vu_khong_on_dinh() -> str:
    """Mô phỏng mạng chập chờn thành công ở lần thử thứ 3."""
    global bien_dem_demo
    bien_dem_demo += 1
    if bien_dem_demo < 3:
        raise ConnectionError("Kết nối timeout!")
    return "Đã kết nối máy chủ thành công!"


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 05_02: CLOSURES VÀ DECORATORS NÂNG CAO")
    print("=" * 70)

    # 1. Demo Closure
    print("\n--- 1. CLOSURE (BAO ĐÓNG HÀM) ---")
    binh_phuong = tao_ham_tinh_luy_thua(2)
    lap_phuong = tao_ham_tinh_luy_thua(3)

    print("--- INPUT ---: Cơ số = 5")
    print("--- OUTPUT ---:")
    print(f"  * 5^2 (Bình phương): {binh_phuong(5)}")
    print(f"  * 5^3 (Lập phương) : {lap_phuong(5)}")

    # 2. Demo Decorator đo thời gian
    print("\n--- 2. DECORATOR ĐO THỜI GIAN CHẠY CODE ---")
    print("--- INPUT ---: Tính 500! với hàm tinh_giai_thua(500)")
    print("--- OUTPUT ---:")
    kq = tinh_giai_thua(500)
    print(f"  * Số chữ số của 500! là: {len(str(kq))} chữ số.")
    print(f"  * Tên hàm được bảo toàn nhờ wraps: {tinh_giai_thua.__name__}")

    # 3. Demo Decorator thử lại khi lỗi
    print("\n--- 3. DECORATOR NHẬN THAM SỐ (@THU_LAI_KHI_LOI) ---")
    print("--- INPUT ---: Gọi hàm mạng không ổn định (cần 3 lần thử)")
    print("--- OUTPUT ---:")
    thong_bao = ket_noi_dich_vu_khong_on_dinh()
    print(f"  * Kết quả cuối: {thong_bao}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()

