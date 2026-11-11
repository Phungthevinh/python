"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 06_Bat_Dong_Bo_Va_Da_Nhiem
Bài học: 02_free_threaded_python_no_gil.py
Tags: #pep703 #free_threaded #no_gil #gil #multithreading #performance #thread_safety
Cấp độ: Nâng cao (Giải thích từng bước cho người mới chuyển tiếp)
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu lịch sử và vai trò của Global Interpreter Lock (GIL) trong CPython.
2. Nắm vững tính năng bước ngoặt Free-Threaded Python (PEP 703).
3. Sử dụng hàm `sys._is_gil_enabled()` để kiểm tra trạng thái khóa GIL.
4. Hiểu tại sao bỏ GIL vẫn BẮT BUỘC phải dùng Lock để bảo vệ dữ liệu ứng dụng.
5. Đo đạc hiệu năng CPU-Bound đa luồng với ThreadPoolExecutor.
"""

import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor


def kiem_tra_trang_thai_gil() -> bool | None:
    """
    Kiểm tra xem bản build Python hiện tại có hỗ trợ tắt GIL (PEP 703) hay không.
    Từ Python 3.13+, hàm sys._is_gil_enabled() được cung cấp.
    """
    if hasattr(sys, "_is_gil_enabled"):
        return sys._is_gil_enabled()
    return None  # Các bản Python cũ hơn không có hàm này (GIL luôn bật)


def tac_vu_tinh_toan_nang(so_luong: int) -> int:
    """Tác vụ tính toán CPU-Bound thuần túy."""
    tong = 0
    for i in range(so_luong):
        tong += i * i
    return tong


# Minh họa Thread-safety: Dù có GIL hay không có GIL, tầng ứng dụng vẫn cần Lock
bien_dem_chung = 0
khoa = threading.Lock()


def tang_dem_co_khoa() -> None:
    global bien_dem_chung
    for _ in range(5000):
        with khoa:
            bien_dem_chung += 1


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 06_02: KỶ NGUYÊN FREE-THREADED PYTHON (PEP 703 - NO GIL)")
    print("=" * 70)

    # 1. Kiểm tra trạng thái GIL
    print("\n--- 1. KIỂM TRA TRẠNG THÁI GIL TRÊN RUNTIME HIỆN TẠI ---")
    trang_thai_gil = kiem_tra_trang_thai_gil()
    print("--- INPUT ---: Kiểm tra qua sys._is_gil_enabled()")
    print("--- OUTPUT ---:")
    print(f"  * Phiên bản Python hiện tại: {sys.version.split()[0]}")
    if trang_thai_gil is None:
        print("  * Môi trường Python không hỗ trợ API kiểm tra GIL (Python < 3.13).")
    elif trang_thai_gil:
        print("  * Trạng thái GIL: BẬT (Standard GIL Mode).")
        print("    -> Bạn có thể tắt bằng lệnh: python -X gil=0 script.py (trên bản build 3.13t+)")
    else:
        print("  * 🚀 Trạng thái GIL: ĐÃ TẮT (Free-Threaded CPython)! Đa luồng chạy song song đa nhân.")

    # 2. Đo đạc đa luồng tính toán CPU
    print("\n--- 2. THỰC THI TÁC VỤ CPU TRÊN ĐA LUỒNG ---")
    cac_khoi_tinh = [2_000_000] * 4

    print(f"--- INPUT ---: 4 khối tính toán {cac_khoi_tinh} trên ThreadPoolExecutor")
    bat_dau = time.perf_counter()
    with ThreadPoolExecutor(max_workers=4) as executor:
        ket_qua = list(executor.map(tac_vu_tinh_toan_nang, cac_khoi_tinh))
    thoi_gian = time.perf_counter() - bat_dau

    print("--- OUTPUT ---:")
    print(f"  * Tính toán thành công {len(ket_qua)} khối.")
    print(f"  * Thời gian hoàn thành: {thoi_gian:.3f} giây.")

    # 3. Minh họa Thread-safety
    print("\n--- 3. NGUYÊN TẮC VÀNG: BỎ GIL KHÔNG CÓ NGHĨA LÀ BỎ LOCK! ---")
    print("--- INPUT ---: 4 luồng cùng cập nhật biến đếm chung")
    threads = [threading.Thread(target=tang_dem_co_khoa) for _ in range(4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print(f"--- OUTPUT ---: Kết quả biến đếm có Lock: {bien_dem_chung:,} (Đúng chuẩn 20,000)")
    print("  => Khóa GIL chỉ bảo vệ nội bộ CPython; logic ứng dụng vẫn bắt buộc phải có Lock!")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()
