"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 06_Bat_Dong_Bo_Va_Da_Nhiem
Bài học: 03_lap_trinh_bat_dong_bo_asyncio.py
Tags: #asyncio #coroutine #async_await #taskgroup #to_thread #timeout #event_loop
Cấp độ: Nâng cao (Giải thích từng bước cho người mới chuyển tiếp)
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu sâu bản chất `async` / `await`, Coroutine Object và Event Loop dưới nắp capo.
2. Phân biệt Non-blocking (`asyncio.sleep`) vs Blocking (`time.sleep`).
3. Chuyển đổi mã đồng bộ blocking sang luồng phụ với `asyncio.to_thread`.
4. Áp dụng Lập trình cấu trúc đồng thời (Structured Concurrency) với `asyncio.TaskGroup`.
5. Kiểm soát thời gian chờ an toàn bằng Context Manager `asyncio.timeout`.
"""

import asyncio
import time


# ==============================================================================
# 1. COROUTINE GỌI API MÔ PHỎNG (NON-BLOCKING)
# ==============================================================================
async def goi_api_dich_vu(ten_dich_vu: str, do_tre: float) -> str:
    """Khi gặp `await`, hàm tự nguyện nhường CPU cho các tác vụ khác chạy."""
    print(f"  [START] Đang gửi yêu cầu tới {ten_dich_vu}...")
    await asyncio.sleep(do_tre)  # Tạm dừng không làm nghẽn Event Loop
    print(f"  [DONE]  Nhận phản hồi từ {ten_dich_vu}!")
    return f"Dữ liệu từ {ten_dich_vu} (OK)"


# ==============================================================================
# 2. HÀM ĐỒNG BỘ CHẶN LUỒNG (BLOCKING FUNCTION)
# ==============================================================================
def ham_dong_bo_chay_lau(ten: str) -> str:
    """Hàm đồng bộ truyền thống dùng time.sleep (giả lập đọc ổ đĩa hoặc thư viện cũ)."""
    time.sleep(0.15)
    return f"Đã hoàn thành tác vụ đồng bộ: {ten}"


# ==============================================================================
# 3. STRUCTURED CONCURRENCY VỚI TASKGROUP
# ==============================================================================
async def chay_song_song_taskgroup() -> list[str]:
    ket_qua = []
    # asyncio.TaskGroup (Python 3.11+) tự động quản lý vòng đời tác vụ
    async with asyncio.TaskGroup() as tg:
        task1 = tg.create_task(goi_api_dich_vu("Dịch vụ Thanh Toán", 0.2))
        task2 = tg.create_task(goi_api_dich_vu("Dịch vụ Kho Hàng", 0.1))
        task3 = tg.create_task(goi_api_dich_vu("Dịch vụ Vận Chuyển", 0.15))

    ket_qua.append(task1.result())
    ket_qua.append(task2.result())
    ket_qua.append(task3.result())
    return ket_qua


# ==============================================================================
# 4. KIỂM SOÁT TIMEOUT HIỆN ĐẠI
# ==============================================================================
async def demo_timeout() -> str:
    try:
        async with asyncio.timeout(0.15):
            return await goi_api_dich_vu("API Chậm", 0.5)
    except TimeoutError:
        return "Yêu cầu bị ngắt vì vượt quá giới hạn thời gian (Timeout 0.15s)!"


async def main_async() -> None:
    print("=" * 70)
    print("📘 BÀI 06_03: LẬP TRÌNH BẤT ĐỒNG BỘ HIỆN ĐẠI VỚI ASYNCIO")
    print("=" * 70)

    # 1. Bản chất Coroutine Object
    print("\n--- 1. BẢN CHẤT CỦA COROUTINE VÀ EVENT LOOP ---")
    co_obj = goi_api_dich_vu("Demo", 0.01)
    print(f"--- INPUT ---: Gọi hàm 'goi_api_dich_vu' mà KHÔNG có await")
    print(f"--- OUTPUT ---: Đối tượng nhận được: {type(co_obj).__name__} ({co_obj})")
    print("  -> Coroutine chỉ thực sự chạy khi được `await` hoặc đưa vào Event Loop!")
    await co_obj  # Chạy nốt để dọn dẹp

    # 2. Chạy đa tác vụ với TaskGroup
    print("\n--- 2. STRUCTURED CONCURRENCY VỚI ASYNCIO.TASKGROUP ---")
    print("--- INPUT ---: 3 API với độ trễ [0.2s, 0.1s, 0.15s]")
    bat_dau = time.perf_counter()
    ket_qua = await chay_song_song_taskgroup()
    tong_thoi_gian = time.perf_counter() - bat_dau

    print("--- OUTPUT ---:")
    for item in ket_qua:
        print(f"  * {item}")
    print(f"  ⏱️ Tổng thời gian: {tong_thoi_gian:.3f} giây (bằng đúng dịch vụ chậm nhất: ~0.2s)")

    # 3. Chạy hàm đồng bộ blocking mà không nghẽn Event Loop bằng asyncio.to_thread
    print("\n--- 3. CHẠY HÀM BLOCKING VỚI ASYNCIO.TO_THREAD ---")
    print("--- INPUT ---: Chuyển hàm time.sleep() sang thread phụ để không nghẽn Event Loop")
    t0 = time.perf_counter()
    res_thread = await asyncio.to_thread(ham_dong_bo_chay_lau, "Tải file lớn")
    t1 = time.perf_counter()
    print(f"--- OUTPUT ---: {res_thread} (Mất {t1 - t0:.3f}s)")

    # 4. Xử lý timeout
    print("\n--- 4. QUẢN LÝ THỜI GIAN CHỜ VỚI ASYNCIO.TIMEOUT ---")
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
