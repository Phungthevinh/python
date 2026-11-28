# ⚡ BÀI 04: ĐỒNG THỜI VỚI CONCURRENT.FUTURES & BỂ CHỨA CÔNG NHÂN (POOL EXECUTORS)

> **Góc nhìn người học**: Bạn hãy tưởng tượng mình là **chủ một nhà hàng tiệc cưới**. Hôm nay có 100 món ăn cần nấu. Nếu bạn tuyển 100 đầu bếp mới (tạo 100 thread thủ công), gian bếp sẽ chật cứng, họ chen lấn xô đẩy nhau làm sập cả gian bếp (cạn kiệt RAM và treo máy)! Cách làm thông minh của một đầu bếp trưởng là: **Mở một tổ đội gồm đúng 5 đầu bếp lành nghề (Thread Pool với 5 workers)**. 100 món ăn được xếp vào hàng đợi, đầu bếp nào nấu xong món này sẽ lập tức nhận tiếp món khác cho tới khi hết tiệc! Đó chính là triết lý của `concurrent.futures`!

---

## 1. Khái Niệm Là Gì & Tại Sao Nên Dùng `concurrent.futures`?

Ở bài học trước, bạn đã biết tạo luồng bằng `threading.Thread` và tiến trình bằng `multiprocessing.Process`. Tuy nhiên:
- Tự quản lý vòng đời từng Thread/Process rất vất vả (`t.start()`, `t.join()`).
- Rất khó lấy giá trị trả về (`return`) từ một hàm đang chạy trong Thread.
- Nếu hàm trong Thread bị văng lỗi (Exception), chương trình chính rất khó bắt được lỗi đó.

Thư viện chuẩn `concurrent.futures` (ra đời từ Python 3.2+) mang đến giao diện cấp cao thanh lịch nhất để giải quyết triệt để 3 vấn đề trên:
1. **Quản lý bể chứa tự động (Pool)**: Tái sử dụng số lượng luồng/tiến trình cố định, không sợ tràn bộ nhớ.
2. **Khái niệm `Future` (Phiếu hẹn kết quả)**: Giống như chiếc vé giữ xe hoặc thẻ rung ở quán trà sữa - khi đồ uống làm xong, thẻ rung lên và bạn lấy kết quả bằng `future.result()`.
3. **Bắt lỗi minh bạch**: Nếu luồng con xảy ra lỗi, lỗi đó sẽ được gói lại và ném ra ngay khi bạn gọi `future.result()` ở luồng chính!

---

## 2. Bảng Lựa Chọn Kỹ Thuật & Cú Pháp Then Chốt

### Khi nào dùng ThreadPool vs ProcessPool vs InterpreterPool?
| Tiêu chí | `ThreadPoolExecutor` | `ProcessPoolExecutor` | `InterpreterPoolExecutor` *(Python 3.14+, PEP 734)* |
| :--- | :--- | :--- | :--- |
| **Bản chất** | Đa luồng (chung 1 không gian RAM & 1 interpreter) | Đa tiến trình (mỗi worker là 1 tiến trình OS riêng) | Nhiều Sub-interpreter độc lập trong **cùng 1 tiến trình** |
| **Ảnh hưởng của GIL** | Bị khóa GIL chi phối (trừ bản Free-threaded) | Vượt qua GIL hoàn toàn (nhiều lõi CPU thật) | Mỗi sub-interpreter có **GIL riêng (PEP 684)** ➔ chạy song song đa nhân |
| **Thích hợp nhất cho** | **Tác vụ nghẽn I/O**: Tải web, gọi API, đọc ghi đĩa | **Tác vụ nghẽn CPU**: Xử lý ảnh, mã hóa, tính toán nặng | **Tác vụ CPU nhẹ hơn Process**, cách ly trạng thái tốt hơn Thread |
| **Chi phí khởi tạo** | Rất nhẹ, tạo nhanh | Nặng nhất (tốn RAM, chi phí pickle & spawn tiến trình) | Nhẹ hơn `ProcessPoolExecutor`, an toàn chia sẻ dữ liệu hơn Thread |

### Bảng phương thức cốt lõi:
| Phương thức | Ý nghĩa hoạt động | Trường hợp nên dùng |
| :--- | :--- | :--- |
| `executor.submit(fn, *args)` | Giao một việc cho công nhân, trả về ngay đối tượng `Future` | Khi muốn kiểm soát từng tác vụ độc lập |
| `executor.map(fn, iterable)` | Ánh xạ hàm lên toàn bộ danh sách, trả về generator kết quả theo đúng thứ tự | Khi muốn xử lý hàng loạt và cần kết quả giữ nguyên thứ tự ban đầu |
| `as_completed(futures)` | Trả về một iterator: việc nào **làm xong trước thì bắn ra trước** | Khi tải 10 trang web và muốn hiển thị ngay trang nào xong sớm nhất |
| `future.result(timeout=None)` | Chờ và lấy kết quả trả về của hàm; ném ra ngoại lệ nếu hàm bị lỗi | Luôn bọc trong `try/except` để xử lý lỗi mạng/tính toán |
| `future.done()` | Kiểm tra nhanh xem tác vụ đã hoàn thành chưa (trả về `True`/`False`) | Kiểm tra trạng thái không đồng bộ |

---

## 3. Ví Dụ Thực Tế Kèm Input & Output Chi Tiết

Mã nguồn thực thi hoàn chỉnh nằm tại `04_concurrent_futures_thread_pool.py`.

### 3.1. Dùng `ThreadPoolExecutor` và `as_completed` để tải web đa luồng
```python
from concurrent.futures import ThreadPoolExecutor, as_completed
import time

def tai_trang(url: str):
    time.sleep(0.1) # Giả lập chờ mạng
    if "loi" in url:
        raise ConnectionResetError("Mạng bị đứt!")
    return f"Đã tải thành công: {url}"

urls = ["web1.com", "web_loi.com", "web2.com"]

with ThreadPoolExecutor(max_workers=2) as executor:
    # Gửi việc và lưu phiếu hẹn Future vào từ điển
    ban_do = {executor.submit(tai_trang, u): u for u in urls}

    for f in as_completed(ban_do):
        u = ban_do[f]
        try:
            kq = f.result()
            print("✅", kq)
        except Exception as err:
            print(f"❌ Lỗi khi tải {u}: {err}")
```
**Output tương ứng:**
```text
✅ Đã tải thành công: web1.com
✅ Đã tải thành công: web2.com
❌ Lỗi khi tải web_loi.com: Mạng bị đứt!
```

### 3.2. Chạy tính toán nặng đa nhân CPU với `ProcessPoolExecutor`
```python
from concurrent.futures import ProcessPoolExecutor

def tinh_tong_binh_phuong(n: int) -> int:
    return sum(i * i for i in range(1, n + 1))

# BẮT BUỘC có if __name__ == '__main__': trên Windows
if __name__ == '__main__':
    cac_moc = [2_000_000, 3_000_000, 4_000_000]
    with ProcessPoolExecutor() as executor:
        # map() tự động chia việc ra tất cả các nhân CPU có sẵn của máy
        ket_qua = list(executor.map(tinh_tong_binh_phuong, cac_moc))
    print("Kết quả:", ket_qua)
```

---

## 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Quên `if __name__ == '__main__':` khi dùng ProcessPool trên Windows
Trên hệ điều hành Windows, Python tạo tiến trình con bằng cách nạp lại tệp script chính. Nếu không có dòng kiểm tra `if __name__ == '__main__':`, tiến trình con sẽ tiếp tục chạy lại lệnh tạo `ProcessPoolExecutor` và sinh ra tiến trình cháu ➔ chắt ➔ chút chít tạo thành "vụ nổ đệ quy" làm treo toàn bộ máy tính!

### ⚠️ Bẫy 2: Đặt `max_workers` quá lớn trong ThreadPool
Nhiều bạn nghĩ: *"Có 1000 đường link thì đặt `max_workers=1000` cho chạy cho nhanh"*.
- Mỗi thread tiêu tốn bộ nhớ ngăn xếp (Stack memory). Việc tạo hàng ngàn thread sẽ làm cạn kiệt RAM và làm bộ điều phối CPU của hệ điều hành bị quá tải chuyển đổi ngữ cảnh (Context Switching).
- **Quy tắc gợi ý**:
  - Tác vụ I/O: Thường đặt `max_workers = min(32, os.cpu_count() + 4)`.
  - Tác vụ CPU: Đặt `max_workers = os.cpu_count()` (bằng đúng số nhân thực của CPU).

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Tải song song danh sách ảnh và lưu thời gian tiết kiệm
Viết chương trình mô phỏng tải 6 bức ảnh (mỗi ảnh mất 0.2 giây).
1. Đo thời gian tải tuần tự từng ảnh bằng vòng lặp `for`.
2. Đo thời gian tải song song bằng `ThreadPoolExecutor(max_workers=3)`.
3. So sánh xem chạy đa luồng nhanh hơn gấp mấy lần.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
import time
from concurrent.futures import ThreadPoolExecutor

def tai_anh(ten_anh: str):
    time.sleep(0.2)
    return f"Xong {ten_anh}"

ds_anh = [f"anh_{i}.jpg" for i in range(1, 7)]

# 1. Tuần tự
t0 = time.perf_counter()
for a in ds_anh:
    tai_anh(a)
tg_tuan_tu = time.perf_counter() - t0

# 2. Song song với 3 luồng
t1 = time.perf_counter()
with ThreadPoolExecutor(max_workers=3) as executor:
    list(executor.map(tai_anh, ds_anh))
tg_song_song = time.perf_counter() - t1

print(f"Thời gian tuần tự : {tg_tuan_tu:.2f}s")  # ~1.2s
print(f"Thời gian song song: {tg_song_song:.2f}s") # ~0.4s
print(f"-> Nhanh hơn gấp {tg_tuan_tu / tg_song_song:.1f} lần!")
```
</details>

---

### 📝 Bài tập 2: Quét cổng mạng (Port Scanner) song song
Viết hàm `kiem_tra_cong(ip: str, port: int)` mô phỏng việc kiểm tra cổng mạng mở hay đóng. Sử dụng `ThreadPoolExecutor` để quét đồng thời danh sách các cổng thông dụng: `[21, 22, 80, 443, 3306, 8080]`.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
import socket
from concurrent.futures import ThreadPoolExecutor, as_completed

def quet_port(ip: str, port: int) -> tuple[int, bool]:
    # Sử dụng socket kiểm tra kết nối với timeout ngắn 0.5s
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    ket_qua = s.connect_ex((ip, port))
    s.close()
    return port, ket_qua == 0 # 0 nghĩa là cổng đang MỞ

ip_muc_tieu = "127.0.0.1"
cac_port = [21, 22, 80, 443, 3306, 8080]

with ThreadPoolExecutor(max_workers=5) as executor:
    futures = [executor.submit(quet_port, ip_muc_tieu, p) for p in cac_port]
    for f in as_completed(futures):
        p, dang_mo = f.result()
        trang_thai = "🟢 ĐANG MỞ" if dang_mo else "🔴 ĐÓNG"
        print(f"Cổng {p:<5}: {trang_thai}")
```
</details>

---

### 📝 Bài tập 3: Xử lý timeout cho tác vụ phản hồi chậm
Khi gọi các dịch vụ bên ngoài, có những tác vụ bị "treo" vĩnh viễn. Hãy dùng tham số `timeout` trong `future.result(timeout=...)` để bắt ngoại lệ `TimeoutError` và bỏ qua tác vụ bị đơ đó.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 3</summary>

```python
import time
from concurrent.futures import ThreadPoolExecutor
# Lưu ý: Từ Python 3.11+, concurrent.futures.TimeoutError là bí danh của built-in TimeoutError

def tac_vu_lau():
    time.sleep(3.0) # Ngủ 3 giây
    return "Xong việc!"

with ThreadPoolExecutor() as executor:
    f = executor.submit(tac_vu_lau)
    print("Đang chờ kết quả với hạn chót 1 giây...")
    try:
        kq = f.result(timeout=1.0) # Chỉ kiên nhẫn đợi tối đa 1.0 giây
        print(kq)
    except TimeoutError:
        print("⚠️ Hết thời gian chờ (Timeout)! Tác vụ phản hồi quá chậm, bỏ qua.")
```
</details>

