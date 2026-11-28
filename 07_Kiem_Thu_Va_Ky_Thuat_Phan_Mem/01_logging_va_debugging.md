# 📘 BÀI 01: HỆ THỐNG GHI NHẬT KÝ (LOGGING) VÀ GỠ LỖI (DEBUGGING)

---

## 🎯 Góc Nhìn Người Học: Hộp Đen Máy Bay & Chiếc Camera An Ninh

Khi mới học lập trình, phản xạ đầu tiên của bạn mỗi khi code bị lỗi là chèn một loạt lệnh `print()`:
```python
print(">>> Chạy tới dòng 25 rồi")
print(">>> Giá trị user =", user)
```

**Tại sao phải ngừng ngay việc dùng `print()` trong các dự án thực tế?**
1. **Không có dòng thời gian (Timestamp)**: Bạn không biết lỗi xảy ra lúc 3 giờ sáng hay 10 giờ trưa.
2. **Không phân cấp mức độ**: Không phân biệt được đâu là tin nhắn thông báo bình thường và đâu là lỗi sập nguồn database.
3. **Không lưu vào ổ đĩa**: Khi tắt terminal, toàn bộ lịch sử `print()` biến mất vĩnh viễn!
4. **Ác mộng dọn rác**: Khi bàn giao code cho khách hàng, bạn phải đi lùng sục từng file để xóa thủ công hàng trăm dòng `print()`.

**Hệ thống `logging`** giải quyết trọn vẹn: Nó giống như **hộp đen máy bay** và **camera an ninh 24/7**: tự động gắn giờ phút giây, phân loại mức độ nghiêm trọng, vừa hiện ra màn hình vừa tự động ghi vào ổ cứng xoay vòng!

---

## 1. Năm Cấp Độ Log Tiêu Chuẩn Trong Python

| Cấp độ | Giá trị số | Khi nào nên dùng? | Ví dụ thực tế |
| :---: | :---: | :--- | :--- |
| **`DEBUG`** | 10 | Thông tin chi tiết tỉ mỉ chỉ dành cho lập trình viên soi lỗi | `"Đang gửi câu lệnh SQL: SELECT * FROM users..."` |
| **`INFO`** | 20 | Thông báo các mốc sự kiện quan trọng trong dòng chảy bình thường | `"Người dùng nguyen_van_a vừa đăng nhập thành công"` |
| **`WARNING`** | 30 | Cảnh báo điều bất thường, hệ thống vẫn chạy được nhưng cần lưu ý | `"Dung lượng ổ cứng máy chủ còn dưới 10%"` |
| **`ERROR`** | 40 | Lỗi nghiêm trọng khiến một tính năng bị hỏng, cần can thiệp | `"Thanh toán thất bại: Không thể kết nối cổng MoMo"` |
| **`CRITICAL`** | 50 | Thảm họa sập toàn bộ hệ thống | `"Ổ cứng máy chủ database bị cháy, hệ thống ngừng chạy!"` |

---

## 2. Kiến Trúc 4 Trụ Cột Của Thư Viện `logging`

```mermaid
flowchart LR
    L["Logger\n(Bộ ghi nhận)"] --> F1["Filter\n(Bộ lọc)"]
    F1 --> H1["StreamHandler\n(Màn hình Terminal)"]
    F1 --> H2["RotatingFileHandler\n(File log xoay vòng)"]
    H1 --> Form1["Formatter\n(Định dạng chữ & ngày giờ)"]
    H2 --> Form2["Formatter\n(Định dạng chữ & ngày giờ)"]
```

1. **Logger**: Cổng tiếp nhận thông điệp log từ code của bạn (`logger.info(...)`).
2. **Handler**: Cửa ngõ quyết định thông điệp sẽ được gửi đi đâu (màn hình console, file text, gửi email, hay gửi về server Slack).
3. **Formatter**: Định dạng cách thông điệp hiển thị (ví dụ: `%(asctime)s [%(levelname)s] (%(name)s): %(message)s`).
4. **Filter**: Bộ lọc tùy chỉnh nâng cao (ví dụ: chỉ cho phép log từ IP nhất định).

---

## 3. Kỹ Thuật Sống Còn: `RotatingFileHandler` (Tránh Tràn Ổ Đĩa)

Nếu bạn dùng `FileHandler` thông thường, sau vài tháng chạy trên máy chủ, file `app.log` có thể phình to lên 50 GB làm đầy ổ cứng và sập cả hệ điều hành!  
➔ **Luôn luôn sử dụng `RotatingFileHandler`**:
- `maxBytes=5_000_000`: Khi file đạt dung lượng 5 MB, hệ thống tự động đổi tên thành `app.log.1` và tạo file mới.
- `backupCount=3`: Chỉ giữ tối đa 3 file sao lưu gần nhất. Các file cũ hơn sẽ tự động bị xóa!

```python
from logging.handlers import RotatingFileHandler

file_handler = RotatingFileHandler(
    "logs/app.log",
    maxBytes=5_000_000, # 5 MB
    backupCount=3,       # Giữ tối đa 3 bản lưu
    encoding="utf-8"
)
```

---

## 4. Tự Động Bắt Lỗi Kèm Stack Trace Với `logger.exception()`

Khi bắt ngoại lệ bằng `try...except`, thay vì chỉ in chuỗi lỗi đơn điệu, hãy gọi `logger.exception()`:
```python
try:
    ket_qua = 10 / 0
except ZeroDivisionError:
    # Tự động trích xuất toàn bộ dòng gây lỗi và call-stack vào file log!
    logger.exception("Đã xảy ra sự cố tính toán!")
```

---

## 5. Quy Tắc Vàng Đặt Tên: `logging.getLogger(__name__)`

Đừng bao giờ đặt tên logger cố định kiểu `"my_app"`. Hãy luôn dùng:
```python
logger = logging.getLogger(__name__)
```
Nhờ vậy, tên của file/module chứa code sẽ tự động hiển thị trong dòng log, giúp bạn biết chính xác dòng code nào ở module nào vừa phát ra thông báo!

### Ví dụ INPUT / OUTPUT (từ `01_logging_va_debugging.py`)
```text
--- INPUT ---: Xử lý 3 đơn hàng: DH-001 (1,500,000), DH-002 (-500,000), DH-003 (120,000,000)
--- OUTPUT ---:
2026-11-28 20:12:00 [INFO    ] (DonHangService): Bắt đầu tiếp nhận đơn hàng #DH-001 với giá trị 1,500,000 VND.
2026-11-28 20:12:00 [ERROR   ] (DonHangService): Đơn hàng #DH-002 thất bại: Số tiền không hợp lệ (-500000)!
2026-11-28 20:12:00 [WARNING ] (DonHangService): Đơn hàng #DH-003 có giá trị lớn bất thường. Cần xác minh.
```

---

## 6. Cạm Bẫy Phổ Biến & Cách Phòng Tránh

### ⚠️ Bẫy 1: Dùng f-string trong `logger.debug()` khi đã tắt DEBUG
```python
# ❌ Kém tối ưu: Python luôn định dạng chuỗi trước khi gọi hàm, kể cả khi level=INFO
logger.debug(f"Dữ liệu lớn: {du_lieu_khong_lo}")

# ✅ Tối ưu (Lazy formatting): Chỉ định dạng chuỗi khi cấp độ DEBUG thực sự được bật
logger.debug("Dữ liệu lớn: %s", du_lieu_khong_lo)
```

### ⚠️ Bẫy 2: Gắn trùng lặp Handler khiến mỗi dòng log in ra 2–3 lần
Nếu gọi `logger.addHandler(...)` nhiều lần trên cùng một tên logger mà không kiểm tra `if not logger.handlers:`, mỗi sự kiện sẽ bị ghi lặp lại nhiều lần.

### ⚠️ Bẫy 3: Quên đóng `FileHandler` trên Windows
Khi dùng `FileHandler`/`RotatingFileHandler` với file tạm, Windows sẽ khóa file đang mở; hãy gọi `handler.close()` và `logger.removeHandler(handler)` trước khi xóa thư mục log.

---

## 7. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Cấu hình Logger ghi log vào 2 file riêng biệt
Cấu hình một logger sao cho:
- Mọi log từ cấp độ `INFO` trở lên được ghi vào file `app_info.log`.
- Riêng log từ cấp độ `ERROR` trở lên được ghi thêm vào file `app_errors.log`.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
import logging

logger = logging.getLogger("HeThong")
logger.setLevel(logging.INFO)

formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")

# Handler 1: Info và Warning
h_info = logging.FileHandler("app_info.log", encoding="utf-8")
h_info.setLevel(logging.INFO)
h_info.setFormatter(formatter)
logger.addHandler(h_info)

# Handler 2: Chỉ Error và Critical
h_err = logging.FileHandler("app_errors.log", encoding="utf-8")
h_err.setLevel(logging.ERROR)
h_err.setFormatter(formatter)
logger.addHandler(h_err)

logger.info("Khởi động hệ thống thành công")  # Ghi vào app_info.log
logger.error("Không thể kết nối Database!")     # Ghi vào CẢ 2 file!
```
</details>
