# 📘 BÀI 03: LẬP TRÌNH BẤT ĐỒNG BỘ HIỆN ĐẠI (ASYNCIO & ASYNC / AWAIT)

---

## 💡 1. Khái Niệm Đời Thực: Chiếc Máy Rung Báo Lấy Thức Ăn Nhanh

Hãy tưởng tượng bạn vào một quán trà sữa:
- **Cách làm đồng bộ truyền thống**: Bạn đứng ngay trước quầy thu ngân đợi 10 phút đến khi pha xong ly trà sữa thì người tiếp theo mới được vào gọi món. Cả hàng người phía sau phải đứng chờ bạn!
- **Cách làm bất đồng bộ (Async / Await)**: 
  - Bạn gọi món xong, nhân viên đưa cho bạn một **chiếc máy rung cầm tay (Buzzer)**.
  - Bạn cầm máy rung quay về bàn ngồi lướt điện thoại hoặc làm việc khác. Nhân viên tiếp tục phục vụ người phía sau (**Event Loop** không bao giờ bị nghẽn!).
  - Khi ly trà sữa làm xong, máy rung reo lên (**`await` hoàn tất**), bạn bước ra lấy nước!

Lập trình bất đồng bộ giúp máy chủ có thể phục vụ **hàng chục nghìn người dùng cùng lúc** mà không bị sập hay chậm trễ!

---

## ⚡ 2. Cú Pháp Cơ Bản: `async def` và `await`

- **`async def`**: Khai báo hàm là một Coroutine (hàm có thể tạm dừng).
- **`await`**: Điểm tạm dừng để nhường quyền điều khiển cho các tác vụ khác chạy trong lúc chờ đợi.

```python
import asyncio

async def nau_mi():
    print("🍜 Bắt đầu nấu mì...")
    await asyncio.sleep(2)  # Đợi 2 giây không làm nghẽn luồng
    print("🍜 Mì đã chín ngon lành!")
```

---

## 👥 3. Structured Concurrency Với `asyncio.TaskGroup()`

Từ Python 3.11 trở đi và chuẩn hóa trên Python 3.15, bạn không nên dùng `asyncio.gather()` cũ nữa mà hãy dùng **`asyncio.TaskGroup()`**:
- Quản lý vòng đời của nhiều tác vụ an toàn.
- Nếu một tác vụ bị lỗi, `TaskGroup` sẽ **tự động hủy các tác vụ còn lại**, ngăn ngừa rò rỉ bộ nhớ!

---

## 📥📤 4. Ví Dụ Chạy Thử Hoàn Chỉnh

```python
# File: 03_lap_trinh_bat_dong_bo_asyncio.py
import asyncio
import time

async def goi_dich_vu(ten: str, do_tre_giay: float) -> str:
    print(f"  [BẮT ĐẦU] Gửi yêu cầu tới {ten}...")
    await asyncio.sleep(do_tre_giay)
    print(f"  [XONG]    Đã nhận kết quả từ {ten}!")
    return f"{ten}: Thành công"


async def main():
    print("--- INPUT ---: Gọi đồng thời 3 dịch vụ mất 0.2s, 0.1s và 0.15s")
    bat_dau = time.perf_counter()

    # Sử dụng TaskGroup chạy song song cả 3 dịch vụ
    async with asyncio.TaskGroup() as tg:
        task1 = tg.create_task(goi_dich_vu("Dịch vụ Thanh toán", 0.2))
        task2 = tg.create_task(goi_dich_vu("Dịch vụ Kho hàng", 0.1))
        task3 = tg.create_task(goi_dich_vu("Dịch vụ Giao nhận", 0.15))

    tong_thoi_gian = time.perf_counter() - bat_dau

    print("\n--- OUTPUT ---:")
    print(f"  * {task1.result()}")
    print(f"  * {task2.result()}")
    print(f"  * {task3.result()}")
    print(f"  ⏱️ Tổng thời gian: {tong_thoi_gian:.3f} giây (chỉ bằng thời gian của dịch vụ chậm nhất)!")


if __name__ == "__main__":
    asyncio.run(main())
```

### Kết quả trên màn hình:
```text
--- INPUT ---: Gọi đồng thời 3 dịch vụ mất 0.2s, 0.1s và 0.15s
  [BẮT ĐẦU] Gửi yêu cầu tới Dịch vụ Thanh toán...
  [BẮT ĐẦU] Gửi yêu cầu tới Dịch vụ Kho hàng...
  [BẮT ĐẦU] Gửi yêu cầu tới Dịch vụ Giao nhận...
  [XONG]    Đã nhận kết quả từ Dịch vụ Kho hàng!
  [XONG]    Đã nhận kết quả từ Dịch vụ Giao nhận!
  [XONG]    Đã nhận kết quả từ Dịch vụ Thanh toán!

--- OUTPUT ---:
  * Dịch vụ Thanh toán: Thành công
  * Dịch vụ Kho hàng: Thành công
  * Dịch vụ Giao nhận: Thành công
  ⏱️ Tổng thời gian: 0.208 giây (chỉ bằng thời gian của dịch vụ chậm nhất)!
```

