"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 05_Chuyen_Sau_Advanced_Python
Bài học: 02_decorator_va_closure.py
Tags: #closure #decorator #nonlocal #functools_wraps #retry_decorator #stacking
Cấp độ: Nâng cao (Giải thích từng bước cho người mới chuyển tiếp)
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu nguyên lý Hàm hạng nhất (First-class Function) và Vùng bao đóng (Closure).
2. Nắm vững từ khóa `nonlocal` để lưu trữ và cập nhật trạng thái trong closure.
3. Xây dựng Decorator 2 lớp chuẩn mực với `functools.wraps` bảo toàn metadata.
4. Xây dựng Decorator 3 lớp nhận tham số cấu hình (ví dụ: `@thu_lai_khi_loi(so_lan=3)`).
5. Hiểu cơ chế Xếp chồng Decorator (Stacking Decorators) và thứ tự thực thi.
"""

import functools
import time
from collections.abc import Callable
from typing import Any


# ==============================================================================
# 1. CLOSURE (VÙNG BAO ĐÓNG) VÀ TỪ KHÓA NONLOCAL
# ==============================================================================
def tao_ham_tinh_luy_thua(so_mu: int) -> Callable[[int], int]:
    """Hàm tạo đóng gói biến `so_mu` vào không gian tên của hàm con bên trong."""
    def tinh(co_so: int) -> int:
        return co_so ** so_mu
    return tinh


def tao_bo_dem(bat_dau: int = 0) -> Callable[[], int]:
    """
    Minh họa từ khóa nonlocal trong Closure.
    Nếu không có nonlocal, phép gán `gia_tri += 1` sẽ bị lỗi UnboundLocalError
    vì Python tưởng đây là biến cục bộ mới chưa được gán giá trị!
    """
    gia_tri = bat_dau

    def tang_dem() -> int:
        nonlocal gia_tri
        gia_tri += 1
        return gia_tri

    return tang_dem


# ==============================================================================
# 2. DECORATOR ĐO THỜI GIAN THỰC THI (BENCHMARK)
# ==============================================================================
def do_thoi_gian(func: Callable[..., Any]) -> Callable[..., Any]:
    """Decorator 2 lớp chuẩn mực đo thời gian thực thi của bất kỳ hàm nào."""
    @functools.wraps(func)  # Cực kỳ quan trọng: bảo toàn __name__, __doc__ của hàm gốc
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        bat_dau = time.perf_counter()
        ket_qua = func(*args, **kwargs)
        ket_thuc = time.perf_counter()
        print(f"  ⏱️ Hàm [{func.__name__}] chạy trong: {(ket_thuc - bat_dau)*1000:.4f} ms")
        return ket_qua
    return wrapper


# ==============================================================================
# 3. DECORATOR CÓ THAM SỐ CẤU HÌNH (DECORATOR 3 LỚP)
# ==============================================================================
def thu_lai_khi_loi(so_lan: int = 3) -> Callable[..., Any]:
    """Decorator 3 lớp: Lớp 1 nhận tham số, Lớp 2 nhận func, Lớp 3 wrapper."""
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
                        raise
        return wrapper
    return decorator


# ==============================================================================
# 4. XẾP CHỒNG NHIỀU DECORATOR (STACKING DECORATORS)
# ==============================================================================
def in_hoa(func: Callable[..., str]) -> Callable[..., str]:
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> str:
        ket_qua = func(*args, **kwargs)
        return ket_qua.upper()
    return wrapper


def boc_the_html(tag: str) -> Callable[..., Any]:
    def decorator(func: Callable[..., str]) -> Callable[..., Any]:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> str:
            noi_dung = func(*args, **kwargs)
            return f"<{tag}>{noi_dung}</{tag}>"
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


# Xếp chồng 2 decorator:
# Thứ tự thực thi: boc_the_html("strong") chạy trước -> in_hoa chạy bọc ngoài cùng!
@in_hoa
@boc_the_html("strong")
def xin_chao(ten: str) -> str:
    return f"chào mừng {ten}"


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 05_02: CLOSURES VÀ DECORATORS NÂNG CAO")
    print("=" * 70)

    # 1. Demo Closure & nonlocal
    print("\n--- 1. CLOSURE (BAO ĐÓNG HÀM) VÀ TỪ KHÓA NONLOCAL ---")
    binh_phuong = tao_ham_tinh_luy_thua(2)
    lap_phuong = tao_ham_tinh_luy_thua(3)

    print("--- INPUT ---: Cơ số = 5")
    print("--- OUTPUT ---:")
    print(f"  * 5^2 (Bình phương): {binh_phuong(5)}")
    print(f"  * 5^3 (Lập phương) : {lap_phuong(5)}")

    print("\nBộ đếm độc lập duy trì trạng thái nhờ nonlocal:")
    dem_ve = tao_bo_dem(bat_dau=100)
    print(f"  * Vé phát số: #{dem_ve()}")
    print(f"  * Vé phát số: #{dem_ve()}")
    print(f"  * Vé phát số: #{dem_ve()}")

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

    # 4. Demo Xếp chồng Decorator
    print("\n--- 4. XẾP CHỒNG NHIỀU DECORATOR (STACKING) ---")
    print("--- INPUT ---: xin_chao('Python') được bọc bởi @in_hoa và @boc_the_html('strong')")
    loi_chao = xin_chao("Python")
    print(f"--- OUTPUT ---: {loi_chao}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()
