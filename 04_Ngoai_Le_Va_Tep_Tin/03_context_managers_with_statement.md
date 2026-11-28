# 📘 BÀI 03: QUẢN LÝ TÀI NGUYÊN VÀ CÂU LỆNH `with` (CONTEXT MANAGERS) TOÀN TẬP

---

## 🎯 Giới Thiệu Trọng Tâm Bài Học
Trong bài này, bạn sẽ đào sâu vào cơ chế quản lý tài nguyên an toàn bậc nhất của Python:
1. **Tại sao cần câu lệnh `with`?** Vấn nạn Rò rỉ tài nguyên (Resource Leak) và hiện tượng cạn kiệt bộ nhớ/file handle khi quên đóng `.close()`.
2. **Giao thức Context Manager Protocol**: Bản chất ngầm bên dưới của bộ đôi phương thức `__enter__` và `__exit__`.
3. **Các sắc thái và cạm bẫy của câu lệnh `with` (Nuances & Pitfalls)**:
   - Biến sau từ khóa `as target` thực chất nhận giá trị gì?
   - Cơ chế dập tắt ngoại lệ (Exception Suppression): Khi nào `__exit__` trả về `True` vs `False`?
   - Cú pháp gom nhiều Context Manager bằng dấu ngoặc đơn `with (...)` chuẩn Python 3.10+.
4. **Tự tạo Context Manager chuyên nghiệp**:
   - Cách 1: Xây dựng bằng Class (`__enter__` và `__exit__`).
   - Cách 2: Xây dựng bằng Generator với `@contextmanager` và quy tắc vàng `try ... finally`.
5. **Bộ công cụ thực chiến từ module `contextlib`**:
   - `contextlib.suppress`: Xóa bỏ vĩnh viễn đoạn code `try ... except ... pass` xấu xí.
   - `contextlib.redirect_stdout`: Chuyển hướng đầu ra của lệnh `print` vào file hoặc bộ đệm chuỗi.
   - `contextlib.ExitStack`: Quản lý danh sách động nhiều tệp tin cùng lúc.

---

## 💡 1. Tại Sao Cần Câu Lệnh `with`? (Cánh Cửa Tự Động Đóng)

### 1.1. Ẩn dụ thực tế: Cửa Khóa Tự Động Trong Khách Sạn
Hãy tưởng tượng bạn bước vào phòng khách sạn cao cấp:
- **Khi quẹt thẻ bước vào**: Đèn tự động bật sáng, điều hòa khởi động.
- **Khi bạn bước ra khỏi phòng**: Cho dù bạn thong thả đi dạo, hay hoảng loạn tháo chạy vì chuông báo cháy, cánh cửa **luôn tự động sập chốt và toàn bộ hệ thống điện tự động ngắt an toàn**!

### 1.2. Nỗi đau khi KHÔNG dùng câu lệnh `with`:
Khi làm việc với các tài nguyên của hệ điều hành (Tệp tin trên ổ cứng, Kết nối cơ sở dữ liệu Database, Kết nối mạng Socket, Khóa an toàn luồng `threading.Lock`):
```python
# ❌ CÁCH VIẾT CỔ ĐIỂN CỰC KỲ DỄ GÂY LỖI:
f = open("du_lieu.txt", "w", encoding="utf-8")
f.write("Dữ liệu quan trọng")
# Nếu một dòng code ở giữa này bị sập nổ lỗi (ví dụ ZeroDivisionError, ValueError)...
# ...thì dòng lệnh f.close() ở dưới sẽ KHÔNG BAO GIỜ được chạy tới!
f.close()
```
*Hậu quả nghiêm trọng:*
- Tệp tin bị treo và bị khóa cứng (File lock), các ứng dụng khác không thể đọc/ghi được.
- Tiêu tốn File Descriptor của hệ điều hành, dẫn đến lỗi `OSError: [Errno 24] Too many open files` làm sập toàn bộ máy chủ web!

### 1.3. Vị cứu tinh `with`:
```python
# ✅ CÁCH VIẾT HIỆN ĐẠI BẢO ĐẢM AN TOÀN 100%:
with open("du_lieu.txt", "w", encoding="utf-8") as f:
    f.write("Dữ liệu quan trọng")
# Thoát ra khỏi khối thụt lề with (dù chạy xong bình thường hay bị nổ lỗi giữa chừng),
# Python đảm bảo tệp luôn luôn được đóng sạch sẽ!
```

---

## ⚙️ 2. Giải Mã Cơ Chế Ngầm: Giao Thức `__enter__` và `__exit__`

Khi bạn viết một khối lệnh `with`:
```python
with QuanLy() as bien:
    lam_viec()
```
Python âm thầm dịch đoạn code trên thành chu trình an toàn sau:
```text
mgr = QuanLy()
bien = mgr.__enter__()    # 1. Gọi __enter__(), kết quả trả về được gán vào 'bien'
co_loi = False
try:
    lam_viec()            # 2. Thực thi nội dung bên trong khối with
except BaseException as e:
    co_loi = True
    # 3. Nếu có lỗi (kể cả KeyboardInterrupt/SystemExit): Gọi __exit__(exc_type, exc_val, traceback)
    if not mgr.__exit__(type(e), e, e.__traceback__):
        raise             # Nếu __exit__ không trả về True -> Ném tiếp lỗi ra ngoài
finally:
    if not co_loi:
        # 4. Nếu êm đẹp: Gọi __exit__(None, None, None)
        mgr.__exit__(None, None, None)
```

---

## 🔍 3. Các Sắc Thái & Cạm Bẫy Quan Trọng Của Câu Lệnh `with`

### 3.1. Cạm bẫy: Biến sau `as target` thực chất nhận giá trị gì?
> [!IMPORTANT]
> Biến đặt sau từ khóa `as` **KHÔNG PHẢI là bản thân đối tượng Context Manager**, mà nhận **giá trị do hàm `__enter__()` trả về** (`return`)!
> - Với hàm `open()`, hàm `file.__enter__()` trả về `self` (chính đối tượng file đó).
> - Với khóa luồng `threading.Lock()`, hàm `lock.__enter__()` trả về `True`, nên người ta thường chỉ viết `with my_lock:` mà không cần chữ `as`.

### 3.2. Cơ chế Dập tắt Ngoại lệ (Exception Suppression):
Hàm `__exit__(self, exc_type, exc_val, exc_tb)` có quyền quyết định số phận của lỗi phát sinh trong khối `with`:
- **Nếu `__exit__` trả về `True`**: Python sẽ **dập tắt hoàn toàn lỗi đó**, coi như chưa từng có chuyện gì xảy ra, và chương trình tiếp tục chạy tiếp dòng code sau khối `with`.
- **Nếu `__exit__` trả về `False` hoặc `None`**: Lỗi sẽ tiếp tục văng lên các tầng trên để xử lý.

```python
class BoQuaLoiChiaChoKhong:
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is ZeroDivisionError:
            print("  ⚠️ Đã phát hiện lỗi chia cho 0 nhưng tôi đã dập tắt nó an toàn!")
            return True  # Nuốt lỗi thành công!
        return False     # Các lỗi khác vẫn để nổ bình thường
```

### 3.3. Cú pháp Gom Nhiều Context Manager Với Dấu Ngoặc Đơn (PEP 617):
Từ Python 3.10 trở lên, bạn có thể quản lý đồng thời nhiều tệp hoặc kết nối trong một câu lệnh `with` duy nhất bằng cách bọc chúng trong cặp ngoặc đơn `(...)`:

```python
with (
    open("nguon.txt", "r", encoding="utf-8") as f_doc,
    open("dich.txt", "w", encoding="utf-8") as f_ghi,
):
    f_ghi.write(f_doc.read().upper())
```

---

## 🛠️ 4. Hai Cách Xây Dựng Context Manager Riêng

### Cách 1: Xây dựng bằng Lớp (Class-based)
Dành cho các logic phức tạp, cần lưu trữ nhiều trạng thái đối tượng:

```python
import time

class BoDemThoiGian:
    def __init__(self, ten_tac_vu: str):
        self.ten_tac_vu = ten_tac_vu
        self.bat_dau = 0.0

    def __enter__(self):
        self.bat_dau = time.perf_counter()
        print(f"⏱️ Bắt đầu: {self.ten_tac_vu}")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        thoi_gian_ms = (time.perf_counter() - self.bat_dau) * 1000
        print(f"✅ Kết thúc: {self.ten_tac_vu} trong {thoi_gian_ms:.2f} ms")
        return False
```

### Cách 2: Xây dựng bằng Hàm với `@contextmanager` (Gọn nhẹ, tiện lợi)
Dành cho các tác vụ đóng/mở đơn giản. Bạn chỉ cần viết một hàm Generator có đúng 1 lệnh `yield`:

```python
from contextlib import contextmanager

@contextmanager
def quan_ly_ket_noi(dia_chi: str):
    # --- PHẦN 1: Setup tương đương __enter__ ---
    print(f"🔌 Thiết lập kết nối an toàn tới {dia_chi}...")
    ket_noi = f"SESSION_{dia_chi}_OK"
    try:
        # yield nhường quyền cho khối code bên trong with chạy:
        yield ket_noi
    finally:
        # --- PHẦN 2: Dọn dẹp tương đương __exit__ (luôn chạy dù có lỗi) ---
        print(f"🔒 Ngắt kết nối {dia_chi} an toàn.")
```

> [!WARNING]
> **Quy tắc vàng của `@contextmanager`**: Luôn luôn bọc lệnh `yield` trong khối `try ... finally`! Nếu bạn không dùng `try...finally`, khi đoạn code trong khối `with` gặp sự cố, các dòng code dọn dẹp phía sau `yield` sẽ bị bỏ qua hoàn toàn!

---

## 🧰 5. Các Tuyệt Chiêu Từ Module `contextlib`

### 5.1. `contextlib.suppress`: Dập tắt lỗi thanh lịch
Bạn muốn xóa một tệp tin nếu nó tồn tại, nếu không có thì thôi:
```python
# ❌ Cách viết thủ công cũ:
try:
    tep.unlink()
except FileNotFoundError:
    pass

# ✅ Cách viết đỉnh cao của Pythonic với suppress:
from contextlib import suppress

with suppress(FileNotFoundError):
    tep.unlink()
```

### 5.2. `contextlib.redirect_stdout`: Chuyển hướng xuất màn hình
Chuyển toàn bộ các lệnh `print()` vào một tệp văn bản hoặc biến chuỗi:
```python
from contextlib import redirect_stdout
import io

buffer = io.StringIO()
with redirect_stdout(buffer):
    print("Dòng chữ này không in ra terminal")
    print("Nó được bí mật hứng vào bộ đệm chuỗi!")

ket_qua = buffer.getvalue()
```

### 5.3. `contextlib.ExitStack`: Quản lý số lượng Context Manager động
Khi số lượng tệp cần mở cùng lúc chỉ biết lúc chạy (ví dụ một danh sách `ds_file` dài tùy ý), `ExitStack` giúp mở lần lượt và tự động đóng tất cả theo thứ tự ngược lại (LIFO) khi thoát khối `with`:
```python
from contextlib import ExitStack

with ExitStack() as stack:
    cac_file = [stack.enter_context(open(p, "r", encoding="utf-8")) for p in ds_file]
    noi_dung_gop = [f.read() for f in cac_file]
# Tất cả các file trong cac_file đều được đóng sạch khi rời khối with!
```

---

## 📥📤 6. Mã Nguồn Mẫu Chạy Thử Hoàn Chỉnh (Input / Output)

Mã nguồn thực thi đầy đủ nằm tại tệp [03_context_managers_with_statement.py](03_context_managers_with_statement.py).

### Kết quả hiển thị khi chạy `python 03_context_managers_with_statement.py`:
```text
--- 1. CONTEXT MANAGER DẠNG CLASS (BỘ ĐẾM THỜI GIAN) ---
  [START] Bắt đầu tác vụ: 'Tính toán số học lớn'...
  [END] Tác vụ 'Tính toán số học lớn' hoàn tất trong: ~2.9 ms
  Kết quả tính được: 124,999,750,000

--- 2. CƠ CHẾ DẬP TẮT LỖI (EXCEPTION SUPPRESSION) VỚI RETURN TRUE ---
  🛡️ [DẬP TẮT NGOẠI LỆ]: Đã phát hiện division by zero, dập tắt lỗi an toàn để code chạy tiếp!
  -> Dòng code này VẪN CHẠY BÌNH THƯỜNG nhờ __exit__ trả về True!

--- 3. CONTEXT MANAGER DẠNG HÀM (@CONTEXTMANAGER) ---
  🔌 Thiết lập kết nối an toàn tới [PaymentGateway]...
     * Đang xử lý giao dịch qua cổng: SESSION_PAYMENTGATEWAY_999
  🔒 Đã ngắt kết nối [PaymentGateway] và dọn dẹp bộ nhớ.

--- 4. GOM NHIỀU CONTEXT MANAGER VỚI CÚ PHÁP NGOẶC ĐƠN WITH (...) ---
  * Kết quả sao chép sang tệp đích: 'DỮ LIỆU QUAN TRỌNG CẦN SAO CHÉP'

--- 5. TIỆN ÍCH CONTEXTLIB.SUPPRESS ---
  -> Lỗi FileNotFoundError được bỏ qua an toàn mà không làm sập ứng dụng!

--- 6. TIỆN ÍCH CONTEXTLIB.REDIRECT_STDOUT ---
  * Dữ liệu đã hứng thành công từ lệnh print:
Dòng 1: Bí mật hệ thống
Dòng 2: Mã bảo mật OTP = 8899

--- 7. TIỆN ÍCH CONTEXTLIB.EXITSTACK (MỞ ĐỘNG NHIỀU TỆP) ---
  * Đọc đồng thời 3 tệp bằng ExitStack: ['Tệp 1', 'Tệp 2', 'Tệp 3']
  * Tất cả tệp đã đóng sau khi thoát with? True
```

---

## 📝 7. Bài Tập Thực Hành Tự Luyện

### Bài 1: Viết Context Manager đổi thư mục tạm thời bằng `@contextmanager`
Viết `@contextmanager def doi_thu_muc(duong_dan: Path)` tạm chuyển `os.chdir()` sang `duong_dan` và luôn trả lại thư mục ban đầu trong `finally`.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
import os
import tempfile
from contextlib import contextmanager
from pathlib import Path

@contextmanager
def doi_thu_muc(duong_dan: Path):
    cu = Path.cwd()
    os.chdir(duong_dan)
    try:
        yield Path.cwd()
    finally:
        os.chdir(cu)

with tempfile.TemporaryDirectory() as tmp:
    with doi_thu_muc(Path(tmp)) as hien_tai:
        print("Bên trong with:", hien_tai)
print("Sau khi thoát with:", Path.cwd())
```
</details>

### Bài 2: Class Context Manager ghi nhật ký bắt đầu / lỗi / hoàn tất
Viết lớp `TheoDoiTacVu(ten: str)` in thông báo khi vào `__enter__`, và trong `__exit__` in `"THẤT BẠI: <exc_val>"` nếu có lỗi hoặc `"THÀNH CÔNG"` nếu không có lỗi (không nuốt lỗi).

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
class TheoDoiTacVu:
    def __init__(self, ten: str) -> None:
        self.ten = ten

    def __enter__(self) -> TheoDoiTacVu:
        print(f"[START] {self.ten}")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> bool:
        if exc_type is not None:
            print(f"[FAIL] {self.ten}: {exc_val}")
        else:
            print(f"[OK] {self.ten}")
        return False

with TheoDoiTacVu("Sao lưu dữ liệu"):
    pass
```
</details>

### Bài 3: Gộp nội dung nhiều tệp bằng `ExitStack`
Cho 3 tệp văn bản trong thư mục tạm, dùng `contextlib.ExitStack` mở đồng thời cả 3 tệp để gộp nội dung rồi xác nhận tất cả đã được đóng (`f.closed`).

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
import tempfile
from contextlib import ExitStack
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    paths = [Path(tmp) / f"f{i}.txt" for i in range(1, 4)]
    for i, p in enumerate(paths, 1):
        p.write_text(f"Dòng {i}", encoding="utf-8")

    with ExitStack() as stack:
        handles = [stack.enter_context(open(p, encoding="utf-8")) for p in paths]
        print("Gộp:", " | ".join(h.read() for h in handles))
    print("Đóng hết chưa?", all(h.closed for h in handles))  # True
```
</details>
