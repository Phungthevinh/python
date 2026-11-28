"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN
Mô-đun: 06_Bat_Dong_Bo_Va_Da_Nhiem
Bài học: 04_concurrent_futures_thread_pool.py
Tags: #concurrent_futures #thread_pool #process_pool #submit #as_completed #future
Cấp độ: Nâng cao
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu Pool (bể chứa công nhân) và tại sao không nên tạo Thread/Process thủ công vô hạn.
2. Dùng ThreadPoolExecutor cho tác vụ nghẽn I/O (I/O-bound).
3. Dùng ProcessPoolExecutor cho tác vụ nghẽn CPU (CPU-bound).
4. Sử dụng executor.submit(), executor.map(), và as_completed() kèm bắt ngoại lệ.
"""

import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, as_completed


# ============================================================================
# TÁC VỤ 1: NGHẼN I/O (MÔ PHỎNG TẢI TRANG WEB HOẶC ĐỌC FILE)
# ============================================================================
def tai_du_lieu_tu_web(trang_id: int) -> tuple[int, str]:
    """Mô phỏng độ trễ mạng 0.1s."""
    time.sleep(0.1)
    if trang_id == 13:
        raise ConnectionError("Mất mạng khi tải trang 13!")
    return trang_id, f"Nội dung trang #{trang_id} đã tải xong"


# ============================================================================
# TÁC VỤ 2: NGHẼN CPU (TÍNH TOÁN NẶNG)
# ============================================================================
def tinh_tong_binh_phuong(n: int) -> int:
    """Tác vụ ngốn CPU: tính tổng bình phương của dãy số lớn"""
    return sum(i * i for i in range(1, n + 1))


# ============================================================================
# DEMO THREAD POOL VỚI SUBMIT VÀ AS_COMPLETED
# ============================================================================
def demo_thread_pool_as_completed():
    print("[PHẦN 1: THREAD POOL VỚI SUBMIT VÀ AS_COMPLETED]")
    danh_sach_trang = [1, 2, 5, 13, 8]  # Trang 13 sẽ cố tình gây lỗi mạng
    print(f"--- INPUT ---: danh_sach_trang = {danh_sach_trang}, max_workers = 3")
    print("--- OUTPUT ---:")

    # Bể chứa 3 công nhân luồng chạy song song
    with ThreadPoolExecutor(max_workers=3) as executor:
        # Gửi việc (submit) nhận lại các phiếu hẹn tương lai (Future)
        tu_dien_futures = {
            executor.submit(tai_du_lieu_tu_web, tid): tid
            for tid in danh_sach_trang
        }

        # as_completed: Tác vụ nào xong trước thì xử lý trước ngay lập tức!
        for future in as_completed(tu_dien_futures):
            trang_goc = tu_dien_futures[future]
            try:
                tid, noi_dung = future.result()
                print(f"  ✅ [Xong]: {noi_dung}")
            except Exception as e:
                print(f"  ❌ [Lỗi ở trang {trang_goc}]: {e}")


# ============================================================================
# DEMO THREAD POOL VỚI EXECUTOR.MAP()
# ============================================================================
def demo_thread_pool_map():
    print("\n[PHẦN 2: THREAD POOL VỚI EXECUTOR.MAP]")
    danh_sach = [10, 20, 30, 40]
    print(f"--- INPUT ---: danh_sach = {danh_sach}, nhân đôi với 4 luồng")

    def nhan_doi_co_cho(x: int) -> int:
        time.sleep(0.05)
        return x * 2

    bat_dau = time.perf_counter()
    with ThreadPoolExecutor(max_workers=4) as executor:
        # map() giữ nguyên thứ tự kết quả trả về như danh sách đầu vào
        ket_qua = list(executor.map(nhan_doi_co_cho, danh_sach))

    tong_tg = time.perf_counter() - bat_dau
    print("--- OUTPUT ---:")
    print(f"  Kết quả map() tuần tự: {ket_qua}")
    print(f"  Thời gian hoàn tất với 4 luồng: {tong_tg:.3f}s (thay vì 0.2s nếu chạy tuần tự)")


# ============================================================================
# DEMO PROCESS POOL CHO CPU-BOUND
# ============================================================================
def demo_process_pool():
    print("\n[PHẦN 3: PROCESS POOL CHO TÁC VỤ NGỐN CPU]")
    cac_so = [2_000_000, 3_000_000, 4_000_000, 5_000_000]
    print(f"--- INPUT ---: Tính tổng bình phương cho {cac_so}")

    bat_dau = time.perf_counter()
    with ProcessPoolExecutor() as executor:
        ket_qua = list(executor.map(tinh_tong_binh_phuong, cac_so))

    tong_tg = time.perf_counter() - bat_dau
    print("--- OUTPUT ---:")
    for so, tong in zip(cac_so, ket_qua):
        print(f"  Tổng bình phương từ 1 đến {so:,} = {tong:,}")
    print(f"  Tổng thời gian đa tiến trình: {tong_tg:.3f}s")


def main():
    print("=" * 70)
    print("BÀI 04: ĐỒNG THỜI VỚI CONCURRENT.FUTURES & POOL EXECUTORS")
    print("=" * 70)

    demo_thread_pool_as_completed()
    demo_thread_pool_map()
    demo_process_pool()

    print("\n" + "=" * 70)
    print("HOÀN TẤT BÀI 04 CONCURRENT.FUTURES!")
    print("=" * 70)


# BẮT BUỘC TRÊN WINDOWS ĐỂ PROCESS POOL KHÔNG BỊ TẠO TIẾN TRÌNH CON ĐỆ QUY VÔ TẬN
if __name__ == "__main__":
    main()
