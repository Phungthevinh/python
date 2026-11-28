# 🔍 BÀI 05: CONTEXTVARS, TRACEBACK, WARNINGS VÀ KỸ THUẬT DEBUGGING CHUYÊN SÂU

> **Góc nhìn người học**: Bạn hãy tưởng tượng mình là **bác sĩ trưởng một phòng cấp cứu**. Một lúc có 10 bệnh nhân chuyển đến (các request web chạy song song). Bạn không thể dán chung hồ sơ bệnh án của tất cả lên bảng thông báo chung (biến global) vì sẽ nhầm thuốc gây chết người! Mỗi bệnh nhân phải có một **chiếc vòng đeo tay bệnh án riêng biệt tự động theo sát họ qua từng phòng xét nghiệm** (`contextvars`). Và khi có ca biến chứng bất ngờ, bạn cần chiếc camera ghi hình toàn bộ quá trình từ lúc nhập viện đến lúc sốc phản vệ (`traceback`) để cứu chữa chính xác!

---

## 1. Khái Niệm Là Gì & Tại Sao Cần Kỹ Thuật Này?

Trong các ứng dụng web phức tạp (FastAPI, Flask, Django) hoặc hệ thống xử lý hàng loạt:
1. **Sự thất bại của Biến toàn cục (Global)**: Khi 1000 người dùng gửi yêu cầu cùng lúc, nếu bạn lưu `user_id` vào biến toàn cục, luồng của người này sẽ ghi đè lên luồng của người kia. Thư viện `contextvars` ra đời (chuẩn từ Python 3.7+) để tạo ra **Biến ngữ cảnh độc lập cho từng Task Asyncio và Thread**!
2. **Gỡ lỗi trong bóng tối**: Khi chạy code trên server không có màn hình giao diện (VS Code hay PyCharm), lệnh `breakpoint()` tích hợp sẵn sẽ dừng chương trình ngay tại dòng code đó và mở ra bàn điều khiển `pdb` để bạn tra cứu giá trị biến từng bước một.
3. **Ghi log chuyên nghiệp với `traceback`**: Thay vì chỉ in lỗi sơ sài ra màn hình rồi sập chương trình, bạn có thể tóm gọn toàn bộ phả hệ dòng gây lỗi dạng chuỗi văn bản để gửi vào kênh Slack hoặc lưu vào cơ sở dữ liệu.
4. **Cảnh báo chuyển giao với `warnings`**: Bạn muốn nhắc nhở các lập trình viên khác rằng một hàm sắp bị khai tử (deprecated) mà không làm chương trình của họ bị ngắt quãng.

---

## 2. Bảng Cú Pháp & Các Lệnh Debugging Nòng Cốt

### Phím tắt gỡ lỗi bằng `breakpoint()` / `pdb`:
| Phím tắt trong pdb | Tên đầy đủ | Ý nghĩa hành động |
| :--- | :--- | :--- |
| `n` | `next` | Chạy tiếp dòng code kế tiếp (không nhảy vào bên trong hàm con) |
| `s` | `step` | Nhảy vào bên trong thân hàm con đang gọi |
| `c` | `continue` | Chạy tiếp cho tới điểm dừng `breakpoint()` kế tiếp hoặc hết chương trình |
| `p ten_bien` | `print` | In ra giá trị hiện tại của biến `ten_bien` |
| `l` | `list` | Xem 11 dòng code xung quanh vị trí con trỏ đang dừng |
| `q` | `quit` | Thoát ngay lập tức khỏi trình gỡ lỗi và dừng chương trình |

### Bảng công cụ hỗ trợ gỡ lỗi và ngữ cảnh:
| Cú pháp / Thư viện | Mục đích sử dụng | Lưu ý quan trọng |
| :--- | :--- | :--- |
| `var = contextvars.ContextVar("ten", default=...)` | Khai báo biến ngữ cảnh an toàn cho Asyncio | Đọc bằng `.get()`, gán bằng `.set(val)` |
| `traceback.format_exc()` | Trích xuất toàn bộ cây vết lỗi (Traceback) thành chuỗi `str` | Luôn gọi bên trong khối `except:` |
| `warnings.warn(msg, DeprecationWarning)` | Phát cảnh báo nhẹ nhàng cho nhà phát triển | Không làm chương trình sập như `raise` |
| `assert dieu_kien, "thông báo lỗi"` | Kiểm tra tiền đề logic trong quá trình viết code (Dev only) | ⚠️ Bị vô hiệu hóa hoàn toàn khi chạy cờ `python -O`! |

---

## 3. Ví Dụ Thực Tế Kèm Input & Output Chi Tiết

Mã nguồn thực thi độc lập nằm trong tệp `05_contextvars_va_debugging_nang_cao.py`.

### 3.1. Theo dõi Request ID trong ứng dụng Asyncio bằng `contextvars`
```python
import asyncio
import contextvars

# Khai báo biến ngữ cảnh toàn cục
ctx_req_id = contextvars.ContextVar("request_id")

async def ghi_log(noi_dung: str):
    # Tự động lấy đúng request_id của tác vụ đang chạy hiện tại
    print(f"[{ctx_req_id.get()}] {noi_dung}")

async def xu_ly(ma_don: str):
    ctx_req_id.set(ma_don)
    await ghi_log("Bắt đầu thanh toán...")
    await asyncio.sleep(0.01)
    await ghi_log("Thanh toán thành công!")

async def main():
    # Chạy song song 2 đơn hàng, log không bao giờ bị lẫn lộn!
    await asyncio.gather(xu_ly("DON_HANG_01"), xu_ly("DON_HANG_02"))

asyncio.run(main())
```
**Output tương ứng:**
```text
[DON_HANG_01] Bắt đầu thanh toán...
[DON_HANG_02] Bắt đầu thanh toán...
[DON_HANG_01] Thanh toán thành công!
[DON_HANG_02] Thanh toán thành công!
```

### 3.2. Chụp vết lỗi gửi về hệ thống giám sát
```python
import traceback

def ham_loi():
    return 1 / 0

try:
    ham_loi()
except ZeroDivisionError:
    vet_loi = traceback.format_exc()
    print("Vết lỗi trích xuất được:")
    print(vet_loi)
```

---

## 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Dùng lệnh `assert` để kiểm tra dữ liệu người dùng gửi lên
```python
# ❌ CỰC KỲ SAI VÀ NGUY HIỂM TRONG DỰ ÁN THỰC TẾ:
def nap_tien(so_tien: float):
    assert so_tien > 0, "Tiền nạp phải dương!" # Bẫy chết người!
```
- **Tại sao lại nguy hiểm?** Khi bạn triển khai dự án lên server production và chạy với cờ tối ưu: `python -O main.py` (hoặc `-OO`), Python sẽ **tự động cắt bỏ sạch toàn bộ các câu lệnh `assert` khỏi mã máy để tăng tốc**!
- Hậu quả: Dòng kiểm tra bị biến mất hoàn toàn, người dùng có thể nạp số tiền âm `-1,000,000` và rút sạch tiền của hệ thống!
- **Quy tắc vàng**:
  - Dùng `assert`: Chỉ để kiểm tra lỗi logic nội bộ của chính lập trình viên khi đang code/test.
  - Kiểm tra dữ liệu người dùng/API: Bắt buộc dùng `if ...: raise ValueError(...)`.

> [!TIP]
> **Gỡ lỗi & Profiling hiện đại trên Python 3.14 & 3.15**:
> - **Python 3.14 (PEP 768)**: Giao diện gỡ lỗi từ xa an toàn không ảnh hưởng hiệu năng (`sys.remote_exec`), cho phép trình gỡ lỗi gắn vào tiến trình đang chạy.
> - **Python 3.15 (PEP 799)**: Gói chuẩn `profiling.sampling` tích hợp **Tachyon** — bộ sampling profiler tần số cao với chi phí cực thấp, an toàn dùng trên môi trường production.

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Sử dụng `traceback` để tạo file nhật ký lỗi `crash.log`
Viết hàm `ghi_loi_vao_file(ten_file: str, ham_can_chay)`: nếu hàm chạy thành công thì in kết quả, nếu có bất kỳ ngoại lệ nào xảy ra thì bắt lại và ghi toàn bộ chuỗi `traceback.format_exc()` vào tệp tin `crash.log` kèm dấu thời gian.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
import traceback
from datetime import datetime

def ghi_loi_vao_file(ten_file_log: str, ham_can_chay, *args):
    try:
        return ham_can_chay(*args)
    except Exception:
        thoi_gian = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        vet_loi = traceback.format_exc()
        with open(ten_file_log, "a", encoding="utf-8") as f:
            f.write(f"\n{'='*50}\nTHỜI ĐIỂM: {thoi_gian}\n{vet_loi}")
        print(f"⚠️ Đã có sự cố xảy ra! Chi tiết lỗi được lưu tại '{ten_file_log}'.")

# Test thử hàm gây lỗi
def chia(a, b): return a / b

ghi_loi_vao_file("crash.log", chia, 10, 0)
```
</details>

---

### 📝 Bài tập 2: Tạo decorator cảnh báo hàm sắp lỗi thời (Deprecated)
Viết một decorator `@loi_thoi(ten_ham_moi: str)` để khi lập trình viên gọi hàm cũ, chương trình sẽ tự động phát ra một cảnh báo `warnings.warn` thuộc loại `DeprecationWarning` nhắc họ chuyển sang dùng hàm mới.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
import functools
import warnings

def loi_thoi(ten_ham_moi: str):
    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            warnings.warn(
                f"Hàm '{fn.__name__}' đã cũ và sắp bị gỡ bỏ! Hãy chuyển sang dùng '{ten_ham_moi}'.",
                category=DeprecationWarning,
                stacklevel=2
            )
            return fn(*args, **kwargs)
        return wrapper
    return decorator

@loi_thoi("tinh_tong_v2")
def tinh_tong_v1(a, b):
    return a + b

# Gọi thử nghiệm:
tinh_tong_v1(3, 4)
```
</details>

---

### 📝 Bài tập 3: Lưu trữ thông tin người dùng trong phiên đăng nhập với `contextvars`
Giả sử bạn xây dựng hệ thống xử lý tác vụ nền:
- Khai báo một `contextvars.ContextVar("current_user")`.
- Viết hàm `chay_voi_user(user_info: dict, coroutine)` sử dụng `contextvars.copy_context()` để đảm bảo tác vụ chạy đúng trong ngữ cảnh người dùng đó mà không làm ảnh hưởng tới ngữ cảnh bên ngoài.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 3</summary>

```python
import asyncio
import contextvars
from collections.abc import Coroutine
from typing import Any

nguoi_dung_hien_tai: contextvars.ContextVar[dict[str, str]] = contextvars.ContextVar(
    "current_user", default={"name": "Khách vãng lai"}
)

async def xem_thong_tin():
    u = nguoi_dung_hien_tai.get()
    print(f"Xin chào: {u['name']}")

async def chay_voi_user(user_info: dict[str, str], coro: Coroutine[Any, Any, Any]):
    # Sao chép ngữ cảnh hiện tại thành một bản độc lập
    ctx = contextvars.copy_context()
    # Gán biến người dùng chỉ bên trong bản sao ngữ cảnh đó
    ctx.run(nguoi_dung_hien_tai.set, user_info)
    # Chạy task con bên trong ngữ cảnh tách biệt (Python 3.11+ hỗ trợ tham số context=)
    task = asyncio.create_task(coro, context=ctx)
    return await task

async def main():
    await xem_thong_tin()  # Khách vãng lai

    await chay_voi_user({"name": "Nguyễn Văn An"}, xem_thong_tin())  # Nguyễn Văn An

    # Ngữ cảnh gốc hoàn toàn không bị thay đổi!
    await xem_thong_tin()  # Khách vãng lai

asyncio.run(main())
```
</details>

