# 📘 BÀI 01: ĐA LUỒNG (THREADING) VÀ ĐA TIẾN TRÌNH (MULTIPROCESSING)

---

## 🎯 Góc Nhìn Người Học: Nhà Bếp Có 1 Đầu Bếp Hay 4 Đầu Bếp?

Khi ứng dụng của bạn cần làm nhiều việc cùng một lúc, bạn sẽ phải đối mặt với bài toán điều phối công việc:
- **Tuần tự (Synchronous)**: 1 đầu bếp nấu xong món 1, đứng đợi canh sôi rồi mới bắt đầu nhặt rau làm món 2. Khách hàng đợi rất lâu!
- **Đồng thời với Đa luồng (Threading - Concurrency)**: Vẫn là **1 đầu bếp duy nhất**, nhưng trong lúc đặt nồi canh lên bếp đun (chờ nước sôi - tương đương độ trễ mạng hoặc ổ cứng), đầu bếp quay sang thái thịt, nhặt rau. Mắt xích nào rảnh là làm việc khác ngay!
- **Song song với Đa tiến trình (Multiprocessing - Parallelism)**: Nhà hàng thuê hẳn **4 đầu bếp độc lập**, mỗi người một bếp riêng, cùng cầm chảo xào nấu trên 4 bếp lửa tại cùng một tích tắc!

---

## 1. Bảng So Sánh Toàn Diện: Threading vs Multiprocessing vs Asyncio

| Tiêu chí | `threading` (Đa luồng) | `multiprocessing` (Đa tiến trình) | `asyncio` (Bất đồng bộ) |
| :--- | :--- | :--- | :--- |
| **Bản chất** | Nhiều luồng chạy chung 1 không gian RAM | Nhiều tiến trình độc lập, mỗi cái có RAM riêng | 1 luồng duy nhất, dùng Event Loop luân chuyển |
| **Ảnh hưởng của GIL** | Bị giới hạn bởi GIL (trong CPython chuẩn) | Vượt qua GIL hoàn toàn (chạy trên nhiều nhân CPU) | Chạy đơn luồng, không bị ảnh hưởng bởi GIL |
| **Mục đích tối ưu** | **Tác vụ nghẽn I/O**: Tải web, đọc ghi file | **Tác vụ nặng CPU**: AI, xử lý ảnh, tính toán số | **Tác vụ mạng I/O quy mô lớn**: Chat, API 10k req/s |
| **Chi phí bộ nhớ** | Nhẹ (~vài KB cho mỗi thread stack) | Nặng hơn (~vài chục MB cho mỗi process) | Cực kỳ nhẹ (~vài trăm bytes cho mỗi coroutine) |
| **Chia sẻ dữ liệu** | Rất dễ (dùng chung biến, cần Lock) | Khó hơn (cần Queue, Pipe hoặc Shared Memory) | Dễ (chung trong luồng, không cần Lock) |

---

## 2. Race Condition & Khóa Bảo Vệ (`threading.Lock`)

### Tại sao lại xảy ra xung đột dữ liệu (Race Condition)?
Nhiều bạn nghĩ câu lệnh `dem += 1` diễn ra trong một chớp mắt duy nhất. Thực tế trong mã máy bytecode của Python, nó chia làm 3 bước:
1. Đọc giá trị hiện tại của biến `dem` vào thanh ghi.
2. Cộng 1 vào giá trị đó.
3. Ghi đè kết quả mới trở lại bộ nhớ RAM.

Nếu luồng A đang ở bước 2, hệ điều hành tạm dừng luồng A và cho luồng B nhảy vào chạy cả 3 bước, thì khi luồng A thức dậy, nó sẽ ghi đè giá trị cũ lên giá trị của luồng B ➔ **Kết quả bị thất thoát!**

### Giải pháp với `threading.Lock`:
```python
import threading

bien_dem = 0
khoa = threading.Lock()

def tang_dem():
    global bien_dem
    for _ in range(10000):
        with khoa: # Đảm bảo chỉ DUY NHẤT 1 luồng được vào khối này tại một thời điểm
            bien_dem += 1
```

---

## 3. Đa Tiến Trình & Quy Tắc Vàng `if __name__ == '__main__':`

Trên hệ điều hành Windows, Python không hỗ trợ cơ chế `fork` như Linux mà sử dụng cơ chế `spawn`:
- Tiến trình con được tạo bằng cách khởi chạy lại một thông dịch viên Python mới và **nạp lại toàn bộ tệp script từ đầu**.
- Nếu bạn không bọc mã nguồn chính trong khối `if __name__ == '__main__':`, tiến trình con sẽ lại chạy lệnh tạo tiến trình cháu ➔ chắt ➔ chút ➔ chít, gây ra hiện tượng bùng nổ vô tận làm treo máy!

```python
import multiprocessing

def tinh_toan(n):
    return sum(i * i for i in range(n))

# BẮT BUỘC TRÊN WINDOWS:
if __name__ == "__main__":
    p = multiprocessing.Process(target=tinh_toan, args=(1_000_000,))
    p.start()
    p.join()
```

### Ví dụ INPUT / OUTPUT (từ `01_da_luong_threading_va_da_tien_trinh_multiprocessing.py`)
```text
--- INPUT ---: Tải 5 trang web: [101, 102, 103, 104, 105] với ThreadPoolExecutor(max_workers=5)
--- OUTPUT ---:
  * Nội dung trang #101 (Kích thước: 15 KB)
  ...
  ⏱️ Tổng thời gian chạy: ~0.102 giây (thay vì 0.5s tuần tự)

--- INPUT ---: 5 luồng cùng tăng biến đếm 10,000 lần với threading.Lock
--- OUTPUT ---: Giá trị biến đếm thực tế: 50,000 (Chính xác tuyệt đối)
```

---

## 4. Cạm Bẫy Phổ Biến & Cách Phòng Tránh

### ⚠️ Bẫy 1: Dùng Threading cho các thuật toán tính toán nặng
Nhiều bạn thắc mắc: *"Tại sao em tạo 8 threads để tính số nguyên tố mà thời gian chạy lại lâu hơn cả chạy 1 luồng đơn lẻ?"*.  
➔ **Lý do**: Vì khóa GIL trong CPython chuẩn buộc các thread phải thay phiên nhau chạy trên đúng 1 nhân CPU, cộng thêm chi phí chuyển đổi ngữ cảnh (Context Switching) khiến nó chạy chậm hơn! Với CPU-bound, hãy dùng **`multiprocessing`**, **`InterpreterPoolExecutor` (Python 3.14+)**, hoặc bản build **Free-threaded Python** (thử nghiệm từ 3.13, **được hỗ trợ chính thức từ Python 3.14 theo PEP 779**).

### ⚠️ Bẫy 2: Deadlock (Khóa chết đôi bên)
Xảy ra khi Luồng A đang giữ Khóa 1 và chờ Khóa 2, trong khi Luồng B đang giữ Khóa 2 và chờ Khóa 1. Cả 2 luồng đứng đợi nhau mãi mãi khiến chương trình bị đóng băng.  
➔ **Cách tránh**: Luôn luôn yêu cầu các khóa theo một thứ tự cố định nhất quán.

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Tải song song 4 file dữ liệu bằng ThreadPoolExecutor
Mô phỏng tải 4 file ảnh (mỗi file mất 0.1 giây). So sánh thời gian chạy tuần tự vs chạy song song bằng `ThreadPoolExecutor(max_workers=4)`.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
import time
from concurrent.futures import ThreadPoolExecutor

def tai_anh(ten: str):
    time.sleep(0.1)
    return f"Đã tải {ten}"

danh_sach = [f"anh_{i}.png" for i in range(1, 5)]

# 1. Tuần tự
t0 = time.perf_counter()
for a in danh_sach:
    tai_anh(a)
tg_tuan_tu = time.perf_counter() - t0

# 2. Song song
t1 = time.perf_counter()
with ThreadPoolExecutor(max_workers=4) as ex:
    list(ex.map(tai_anh, danh_sach))
tg_song_song = time.perf_counter() - t1

print(f"Tuần tự  : {tg_tuan_tu:.2f}s (~0.4s)")
print(f"Song song: {tg_song_song:.2f}s (~0.1s)")
```
</details>

---

### 📝 Bài tập 2: Truyền dữ liệu giữa 2 tiến trình bằng Queue
Tạo 2 tiến trình: Tiến trình A đóng vai trò Nhà sản xuất (sinh ra các số từ 1 đến 5 và đẩy vào `multiprocessing.Queue`), Tiến trình B đóng vai trò Người tiêu thụ (lấy các số từ Queue ra và in bình phương của chúng).

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
import multiprocessing
import time

def nha_san_xuat(q):
    for i in range(1, 6):
        q.put(i)
        time.sleep(0.05)
    q.put(None)  # Tín hiệu kết thúc

def nguoi_tieu_thu(q):
    while True:
        item = q.get()
        if item is None:
            break
        print(f"Tiêu thụ: {item}^2 = {item ** 2}")

if __name__ == "__main__":
    hang_doi = multiprocessing.Queue()
    p1 = multiprocessing.Process(target=nha_san_xuat, args=(hang_doi,))
    p2 = multiprocessing.Process(target=nguoi_tieu_thu, args=(hang_doi,))

    p1.start()
    p2.start()
    p1.join()
    p2.join()
```
</details>
