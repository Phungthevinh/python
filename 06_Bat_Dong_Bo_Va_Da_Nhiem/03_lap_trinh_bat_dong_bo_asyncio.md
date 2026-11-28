# 📘 BÀI 03: LẬP TRÌNH BẤT ĐỒNG BỘ HIỆN ĐẠI (ASYNCIO & ASYNC / AWAIT)

---

## 🎯 Góc Nhìn Người Học: Chiếc Máy Rung Quán Trà Sữa & Người Điều Phối

Hãy tưởng tượng bạn bước vào một quầy trà sữa giờ cao điểm:
- **Cách làm Đồng Bộ (Synchronous)**: Bạn đứng ngay trước quầy, nhân viên bắt đầu đun nước, pha trà, dập nắp cốc trong 5 phút. Cả hàng dài 50 khách hàng phía sau phải **đứng im chờ đợi** bạn lấy cốc trà xong thì người tiếp theo mới được bước lên gọi món! Quán trà sữa sẽ sập vì khách bỏ đi hết!
- **Cách làm Bất Đồng Bộ (Asynchronous)**:
  1. Bạn order món và thanh toán trong 10 giây.
  2. Nhân viên phát cho bạn một **chiếc máy rung cầm tay (Buzzer - đại diện cho một Coroutine / Task)**.
  3. Bạn cầm máy rung quay về bàn ngồi lướt Facebook hoặc làm việc khác.
  4. Nhân viên lập tức phục vụ người tiếp theo trong hàng đợi (**Event Loop** không bao giờ bị nghẽn!).
  5. Khi cốc trà pha xong, máy rung phát tín hiệu (`await` hoàn tất), bạn tiến ra quầy nhận trà!

Chỉ với 1 nhân viên thu ngân duy nhất (1 Thread), quán có thể tiếp nhận hàng trăm đơn hàng cùng lúc mà không ai phải chờ ai!

---

## 1. Dưới Nắp Capo: `async` & `await` Hoạt Động Như Thế Nào?

```mermaid
sequenceDiagram
    participant Main as Event Loop (Bộ điều phối)
    participant TaskA as Tác vụ A (Tải ảnh)
    participant TaskB as Tác vụ B (Ghi DB)

    Main->>TaskA: 1. Khởi chạy Tác vụ A
    TaskA-->>Main: 2. Gặp "await asyncio.sleep(2)": Tự nguyện nhường quyền!
    Note over Main: Event Loop chuyển ngay sang việc khác
    Main->>TaskB: 3. Khởi chạy Tác vụ B trong lúc A chờ mạng
    TaskB-->>Main: 4. Hoàn tất Tác vụ B
    Note over Main: Hết 2 giây, dữ liệu A đã về!
    Main->>TaskA: 5. Đánh thức Tác vụ A chạy nốt
```

### 1.1. Coroutine Function vs Coroutine Object
Khi bạn viết:
```python
async def lay_du_lieu():
    return "Xong!"

kq = lay_du_lieu()
print(kq)  # <coroutine object lay_du_lieu at 0x...>
```
> [!IMPORTANT]
> **Gọi một hàm `async def` KHÔNG làm cho hàm đó chạy!** Nó chỉ tạo ra một đối tượng Coroutine.  
> Để nó thực sự chạy, bạn bắt buộc phải:
> 1. Dùng từ khóa **`await lay_du_lieu()`** (bên trong một coroutine khác), hoặc
> 2. Đưa nó vào Event Loop bằng **`asyncio.run(lay_du_lieu())`** hoặc **`asyncio.create_task(...)`**.

### 1.2. Đa nhiệm hợp tác (Cooperative Multitasking)
Trong Đa luồng (Threading), hệ điều hành cưỡng chế ngắt luồng bất kỳ lúc nào (Preemptive).  
Nhưng trong Asyncio:
- Tác vụ phải **tự nguyện nhường quyền điều khiển** bằng từ khóa **`await`**.
- Nếu bạn viết một hàm tính toán nặng hoặc gọi lệnh đồng bộ blocking như `time.sleep(10)` bên trong coroutine, bạn sẽ **khóa chặt Event Loop**, khiến toàn bộ các người dùng khác bị "đóng băng" theo!

---

## 2. Giải Cứu Mã Chặn Luồng Bằng `asyncio.to_thread`

Khi bạn buộc phải dùng một thư viện cũ chỉ hỗ trợ đồng bộ (như `requests`, hoặc đọc ghi file nặng `open().read()`):
- Tuyệt đối không gọi trực tiếp trong hàm `async def`.
- Hãy đẩy nó ra một luồng nền bằng **`asyncio.to_thread()`**:

```python
import asyncio
import time

def doc_file_nang():
    time.sleep(2)  # Giả lập đọc đĩa nặng
    return "Nội dung file"

async def main():
    # Đẩy sang thread riêng, Event Loop vẫn tự do phục vụ tác vụ khác!
    noi_dung = await asyncio.to_thread(doc_file_nang)
    print(noi_dung)
```

---

## 3. Quản Lý Tác Vụ Chuẩn Với `asyncio.TaskGroup()` (Python 3.11+)

Trước đây, lập trình viên thường dùng `asyncio.gather(*tasks)`. Nhưng `gather` có nhược điểm: nếu 1 task bị lỗi, các task còn lại vẫn chạy ngầm gây rò rỉ tài nguyên.

Từ Python 3.11 và chuẩn mực trên Python 3.15, hãy dùng **`asyncio.TaskGroup` (Structured Concurrency)**:

```python
async def chay_song_song():
    async with asyncio.TaskGroup() as tg:
        task1 = tg.create_task(goi_api_1())
        task2 = tg.create_task(goi_api_2())
        task3 = tg.create_task(goi_api_3())

    # Khi ra khỏi khối with, chắc chắn CẢ 3 TASK ĐÃ XONG!
    # Nếu bất kỳ task nào lỗi, TaskGroup tự động hủy các task còn lại!
    print(task1.result(), task2.result(), task3.result())
```

---

## 4. Quản Lý Thời Gian Chờ Với `asyncio.timeout()`

Thay vì hàm `asyncio.wait_for` cũ, Python 3.11+ cung cấp Context Manager `asyncio.timeout()` cực kỳ tường minh:

```python
try:
    async with asyncio.timeout(2.5):  # Giới hạn 2.5 giây
        ket_qua = await tai_du_lieu_tu_server()
except TimeoutError:
    print("Máy chủ phản hồi quá lâu, đã tự động ngắt kết nối!")
```

### 4.1. Ví Dụ INPUT / OUTPUT (từ `03_lap_trinh_bat_dong_bo_asyncio.py`)
```text
--- INPUT ---: 3 API với độ trễ [0.2s, 0.1s, 0.15s] chạy qua asyncio.TaskGroup()
--- OUTPUT ---:
  * Dữ liệu từ Dịch vụ Thanh Toán (OK)
  * Dữ liệu từ Dịch vụ Kho Hàng (OK)
  * Dữ liệu từ Dịch vụ Vận Chuyển (OK)
  ⏱️ Tổng thời gian: ~0.202 giây (bằng đúng dịch vụ chậm nhất: ~0.2s)

--- INPUT ---: Gọi API mất 0.5s với giới hạn asyncio.timeout(0.15)
--- OUTPUT ---: Yêu cầu bị ngắt vì vượt quá giới hạn thời gian (Timeout 0.15s)!
```

> [!TIP]
> **Gỡ lỗi Asyncio trên Python 3.14+**: Bạn có thể soi danh sách và cây Task đang chạy trong một tiến trình Python bất kỳ từ terminal mà không cần dừng ứng dụng bằng lệnh:
> `python -m asyncio ps <PID>` hoặc `python -m asyncio pstree <PID>`.

---

## 5. Cạm Bẫy Phổ Biến & Cách Phòng Tránh

### ⚠️ Bẫy 1: Quên từ khóa `await`
```python
async def tinh():
    return 10

async def main():
    x = tinh()     # ❌ Quên await: x là coroutine object, không phải số 10!
    y = await tinh() # ✅ Đúng: y = 10
```
- Python sẽ phát ra cảnh báo: `RuntimeWarning: coroutine 'tinh' was never awaited`.

### ⚠️ Bẫy 2: Dùng `time.sleep()` thay vì `asyncio.sleep()`
`time.sleep()` làm cả thông dịch viên bị đơ. Luôn dùng `await asyncio.sleep()` trong code async!

---

## 6. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Tải song song thông tin người dùng và đơn hàng
Viết chương trình Asyncio gọi đồng thời 2 API: `lay_thong_tin_user(user_id)` (mất 0.2s) và `lay_lich_su_don_hang(user_id)` (mất 0.3s) bằng `asyncio.TaskGroup`. In ra tổng thời gian thực thi (kỳ vọng chỉ ~0.3s thay vì 0.5s).

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
import asyncio
import time

async def lay_thong_tin_user(user_id: int):
    await asyncio.sleep(0.2)
    return {"id": user_id, "ten": "Nguyễn Văn A"}

async def lay_lich_su_don_hang(user_id: int):
    await asyncio.sleep(0.3)
    return [{"ma_don": "DH01", "gia": 250000}]

async def main():
    t0 = time.perf_counter()
    async with asyncio.TaskGroup() as tg:
        t_user = tg.create_task(lay_thong_tin_user(101))
        t_orders = tg.create_task(lay_lich_su_don_hang(101))

    t1 = time.perf_counter()
    print(f"User: {t_user.result()}")
    print(f"Đơn hàng: {t_orders.result()}")
    print(f"Tổng thời gian: {t1 - t0:.2f}s (~0.3s)!")

asyncio.run(main())
```
</details>
