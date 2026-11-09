"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 06_Bat_Dong_Bo_Va_Da_Nhiem
Bài học: 01_da_luong_threading_va_da_tien_trinh_multiprocessing.py
Tags: #threading #multiprocessing #threadpoolexecutor #processpoolexecutor #locks
Cấp độ: Nâng cao
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Phân biệt Bản chất Đồng thời (Concurrency) và Song song (Parallelism).
2. Xử lý tác vụ nghẽn I/O (I/O-Bound) với `concurrent.futures.ThreadPoolExecutor`.
3. Xử lý tác vụ tính toán nặng CPU (CPU-Bound) với `ProcessPoolExecutor`.
4. Ngăn chặn xung đột dữ liệu (Race Condition) bằng `threading.Lock`.
"""

import time
import threading
from concurrent.futures import ThreadPoolExecutor


# 1. TÁC VỤ I/O BOUND (MÔ PHỎNG TẢI DỮ LIỆU TỪ MẠNG)
def tai_du_lieu(trang_id: int) -> str:
    time.sleep(0.1)  # Giả lập độ trễ mạng
    return f"Nội dung trang #{trang_id} (Kích thước: 15 KB)"


# 2. XUNG ĐỘT DỮ LIỆU VÀ KHÓA (LOCK)
bien_dem_toan_cuc = 0
khoa_bao_ve = threading.Lock()


def tang_bien_dem_an_toan() -> None:
    global bien_dem_toan_cuc
    for _ in range(10_000):
        # Khóa đảm bảo chỉ 1 luồng được sửa biến tại 1 thời điểm
        with khoa_bao_ve:
            bien_dem_toan_cuc += 1


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 06_01: ĐA LUỒNG (THREADING) VÀ BẢO VỆ DỮ LIỆU VỚI LOCK")
    print("=" * 70)

    # 1. ThreadPoolExecutor cho I/O Bound
    print("\n--- 1. THREADPOOLEXECUTOR TẢI NHIỀU TRANG WEB SONG SONG ---")
    danh_sach_id = [101, 102, 103, 104, 105]
    print(f"--- INPUT ---: Tải 5 trang web: {danh_sach_id}")

    bat_dau = time.perf_counter()
    with ThreadPoolExecutor(max_workers=5) as executor:
        ket_qua = list(executor.map(tai_du_lieu, danh_sach_id))
    thoi_gian = time.perf_counter() - bat_dau

    print("--- OUTPUT ---:")
    for res in ket_qua:
        print(f"  * {res}")
    print(f"  ⏱️ Tổng thời gian chạy 5 tác vụ song song: {thoi_gian:.3f} giây (thay vì 0.5s tuần tự)")

    # 2. Ngăn ngừa Race Condition
    print("\n--- 2. ĐẢM BẢO TÍNH ĐÚNG ĐẮN CỦA DỮ LIỆU VỚI THREADING.LOCK ---")
    print("--- INPUT ---: 5 luồng cùng tăng một biến đếm 10,000 lần (Kỳ vọng: 50,000)")
    cac_luong = [threading.Thread(target=tang_bien_dem_an_toan) for _ in range(5)]
    for t in cac_luong:
        t.start()
    for t in cac_luong:
        t.join()

    print(f"--- OUTPUT ---: Giá trị biến đếm thực tế: {bien_dem_toan_cuc:,} (Chính xác tuyệt đối)")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()

