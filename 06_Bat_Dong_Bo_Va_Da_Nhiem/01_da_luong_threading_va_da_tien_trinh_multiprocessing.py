"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 06_Bat_Dong_Bo_Va_Da_Nhiem
Bài học: 01_da_luong_threading_va_da_tien_trinh_multiprocessing.py
Tags: #threading #multiprocessing #locks #race_condition #concurrency #parallelism
Cấp độ: Nâng cao (Giải thích từng bước cho người mới chuyển tiếp)
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Phân biệt Bản chất Đồng thời (Concurrency) và Song song (Parallelism).
2. Xử lý tác vụ nghẽn I/O (I/O-Bound) với `ThreadPoolExecutor`.
3. Xử lý tác vụ nặng CPU (CPU-Bound) với `multiprocessing.Process`.
4. Hiểu bản chất Race Condition và ngăn chặn xung đột dữ liệu bằng `threading.Lock`.
5. Nắm vững quy tắc `if __name__ == '__main__':` khi làm việc với đa tiến trình.
"""

import multiprocessing
import os
import threading
import time
from concurrent.futures import ThreadPoolExecutor


# ==============================================================================
# 1. TÁC VỤ I/O BOUND (MÔ PHỎNG TẢI DỮ LIỆU TỪ MẠNG)
# ==============================================================================
def tai_du_lieu(trang_id: int) -> str:
    """Tác vụ nghẽn I/O: Dành phần lớn thời gian để chờ phản hồi từ mạng."""
    time.sleep(0.1)  # Giả lập độ trễ mạng
    return f"Nội dung trang #{trang_id} (Kích thước: 15 KB)"


# ==============================================================================
# 2. XUNG ĐỘT DỮ LIỆU (RACE CONDITION) VÀ KHÓA (THREADING.LOCK)
# ==============================================================================
bien_dem_toan_cuc = 0
khoa_bao_ve = threading.Lock()


def tang_bien_dem_an_toan() -> None:
    """
    Toán tử `bien_dem += 1` trong bytecode gồm 3 bước:
    1. Đọc giá trị biến dem
    2. Cộng 1
    3. Ghi đè vào biến dem
    Nếu không có Lock, các luồng sẽ xen kẽ giữa các bước này gây mất mát dữ liệu!
    """
    global bien_dem_toan_cuc
    for _ in range(10_000):
        with khoa_bao_ve:
            bien_dem_toan_cuc += 1


# ==============================================================================
# 3. TÁC VỤ CPU BOUND VỚI MULTIPROCESSING
# ==============================================================================
def tinh_toan_nang(n: int) -> None:
    """Tác vụ nặng CPU: Chạy trên một tiến trình riêng biệt với PID riêng."""
    pid = os.getpid()
    ket_qua = sum(i * i for i in range(n))
    print(f"  [PID {pid}] Đã tính xong tổng bình phương {n:,} số.")


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 06_01: ĐA LUỒNG (THREADING) VÀ ĐA TIẾN TRÌNH (MULTIPROCESSING)")
    print("=" * 70)

    # 1. ThreadPoolExecutor cho I/O Bound
    print("\n--- 1. THREADPOOLEXECUTOR TẢI NHIỀU TRANG WEB ĐỒNG THỜI ---")
    danh_sach_id = [101, 102, 103, 104, 105]
    print(f"--- INPUT ---: Tải 5 trang web: {danh_sach_id}")

    bat_dau = time.perf_counter()
    with ThreadPoolExecutor(max_workers=5) as executor:
        ket_qua = list(executor.map(tai_du_lieu, danh_sach_id))
    thoi_gian = time.perf_counter() - bat_dau

    print("--- OUTPUT ---:")
    for res in ket_qua:
        print(f"  * {res}")
    print(f"  ⏱️ Tổng thời gian chạy: {thoi_gian:.3f} giây (thay vì 0.5s tuần tự)")

    # 2. Ngăn ngừa Race Condition với Lock
    print("\n--- 2. ĐẢM BẢO TÍNH TOÀN VẸN DỮ LIỆU VỚI THREADING.LOCK ---")
    print("--- INPUT ---: 5 luồng cùng tăng biến đếm 10,000 lần (Kỳ vọng: 50,000)")
    cac_luong = [threading.Thread(target=tang_bien_dem_an_toan) for _ in range(5)]
    for t in cac_luong:
        t.start()
    for t in cac_luong:
        t.join()

    print(f"--- OUTPUT ---: Giá trị biến đếm thực tế: {bien_dem_toan_cuc:,} (Chính xác tuyệt đối)")

    # 3. Đa tiến trình multiprocessing độc lập
    print("\n--- 3. ĐA TIẾN TRÌNH MULTIPROCESSING TẬN DỤNG NHIỀU LÕI CPU ---")
    print(f"--- INPUT ---: Tiến trình chính PID={os.getpid()} khởi chạy 2 tiến trình con")
    print("--- OUTPUT ---:")
    p1 = multiprocessing.Process(target=tinh_toan_nang, args=(1_000_000,))
    p2 = multiprocessing.Process(target=tinh_toan_nang, args=(1_000_000,))

    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print("  -> Cả 2 tiến trình con đã hoàn tất độc lập!")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()
