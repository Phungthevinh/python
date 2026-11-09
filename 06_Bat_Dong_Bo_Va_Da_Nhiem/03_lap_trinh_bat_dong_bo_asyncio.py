"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 06_Bat_Dong_Bo_Va_Da_Nhiem
Bài học: 03_lap_trinh_bat_dong_bo_asyncio.py
Tags: #asyncio #coroutine #async_await #taskgroup #timeout #structured_concurrency
Cấp độ: Chuyên sâu
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu cơ chế Event Loop, Coroutines và từ khóa `async` / `await`.
2. Áp dụng Lập trình cấu trúc đồng thời (Structured Concurrency) với `asyncio.TaskGroup()`.
3. Kiểm soát thời gian chờ an toàn bằng Context Manager `asyncio.timeout()`.
4. Triển khai mô hình Nhà sản xuất - Người tiêu thụ (Producer-Consumer) với `asyncio.Queue`.
"""

import asyncio
import time


# 1. COROUTINE GỌI API MÔ PHỎNG
async def goi_api_dich_vu(ten_dich_vu: str, do_tre: float) -> str:
    print(f"  [START] Đang gửi yêu cầu tới {ten_dich_vu}...")
    await asyncio.sleep(do_tre)  # Nhường quyền điều khiển Event loop mà không block thread
    print(f"  [DONE]  Nhận phản hồi từ {ten_dich_vu}!")
    return f"Dữ liệu từ {ten_dich_vu} (OK)"


# 2. STRUCTURED CONCURRENCY VỚI TASKGROUP
async def chay_song_song_taskgroup() -> list[str]:
    ket_qua = []
    # asyncio.TaskGroup tự động quản lý vòng đời, nếu 1 task lỗi sẽ tự hủy các task còn lại
    async with asyncio.TaskGroup() as tg:
        task1 = tg.create_task(goi_api_dich_vu("Dịch vụ Thanh Toán", 0.2))
        task2 = tg.create_task(goi_api_dich_vu("Dịch vụ Kho Hàng", 0.1))
        task3 = tg.create_task(goi_api_dich_vu("Dịch vụ Vận Chuyển", 0.15))

    ket_qua.append(task1.result())
    ket_qua.append(task2.result())
    ket_qua.append(task3.result())
    return ket_qua


# 3. KIỂM SOÁT TIMEOUT HIỆN ĐẠI
async def demo_timeout() -> str:
    try:
        # asyncio.timeout (Python 3.11+) thay thế cho wait_for cũ
        async with asyncio.timeout(0.15):
            return await goi_api_dich_vu("API Chậm", 0.5)
    except TimeoutError:
        return "Yêu cầu bị ngắt vì vượt quá giới hạn thời gian (Timeout 0.15s)!"


async def main_async() -> None:
    print("=" * 70)
    print("📘 BÀI 06_03: LẬP TRÌNH BẤT ĐỒNG BỘ HIỆN ĐẠI VỚI ASYNCIO")
    print("=" * 70)

    # 1. Chạy đa tác vụ với TaskGroup
    print("\n--- 1. STRUCTURED CONCURRENCY VỚI ASYNCIO.TASKGROUP ---")
    print("--- INPUT ---: 3 API với độ trễ [0.2s, 0.1s, 0.15s]")
    bat_dau = time.perf_counter()
    ket_qua = await chay_song_song_taskgroup()
    tong_thoi_gian = time.perf_counter() - bat_dau

    print("--- OUTPUT ---:")
    for item in ket_qua:
        print(f"  * {item}")
    print(f"  ⏱️ Tổng thời gian chạy song song: {tong_thoi_gian:.3f} giây (tương đương độ trễ của API chậm nhất)")

    # 2. Xử lý timeout
    print("\n--- 2. QUẢN LÝ THỜI GIAN CHỜ VỚI ASYNCIO.TIMEOUT ---")
    print("--- INPUT ---: Gọi API mất 0.5s với giới hạn timeout 0.15s")
    ket_qua_timeout = await demo_timeout()
    print(f"--- OUTPUT ---: {ket_qua_timeout}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


def main() -> None:
    asyncio.run(main_async())


if __name__ == "__main__":
    main()

