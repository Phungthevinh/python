# 📘 BÀI 01: HỆ THỐNG GHI NHẬT KÝ (LOGGING) VÀ GỠ LỖI (DEBUGGING)

---

## 💡 1. Tại Sao Phải Ngừng Dùng Lệnh `print()` Để Bắt Lỗi?

Khi mới học lập trình, phản xạ đầu tiên của bạn mỗi khi code bị lỗi là chèn một loạt lệnh:
```python
print("Chạy tới đây rồi!")
print("Giá trị x =", x)
```
**Nhược điểm chết người của `print()` trong thực tế:**
1. **Không có thời gian**: Bạn không biết lỗi xảy ra lúc nửa đêm hay sáng sớm.
2. **Không có mức độ nghiêm trọng**: Không phân biệt được đâu là tin nhắn thông thường và đâu là lỗi hệ thống sập nguồn.
3. **Phải xóa thủ công**: Khi bàn giao cho khách hàng hoặc đưa lên máy chủ, bạn phải đi tìm từng dòng `print()` để xóa rất mất công!

Thư viện **`logging`** giải quyết trọn vẹn: Có gắn giờ phút giây, phân loại mức độ rõ ràng, và có thể bật/tắt toàn bộ chỉ bằng 1 dòng cấu hình!

---

## 🚦 2. Năm Cấp Độ Log Tiêu Chuẩn

| Cấp độ | Tên gọi | Ý nghĩa đời thực |
| :---: | :---: | :--- |
| **1** | `DEBUG` | Thông tin chi tiết tỉ mỉ để lập trình viên gỡ lỗi |
| **2** | `INFO` | Thông báo trạng thái bình thường (ví dụ: "Người dùng A đăng nhập") |
| **3** | `WARNING` | Cảnh báo điều bất thường nhưng hệ thống vẫn chạy được (ví dụ: Ổ cứng sắp đầy 85%) |
| **4** | `ERROR` | Lỗi nghiêm trọng khiến một tính năng bị hỏng (ví dụ: Không kết nối được Database) |
| **5** | `CRITICAL` | Lỗi cực kỳ nghiêm trọng làm toàn bộ hệ thống sập nguồn |

---

## 📥📤 3. Ví Dụ Chạy Thử Hoàn Chỉnh

```python
# File: 01_logging_va_debugging.py
import logging
import sys

# Cấu hình định dạng log chuyên nghiệp
logger = logging.getLogger("BanHangApp")
logger.setLevel(logging.DEBUG)

if not logger.handlers:
    handler = logging.StreamHandler(sys.stdout)
    dinh_dang = logging.Formatter(
        fmt="%(asctime)s [%(levelname)-8s] %(message)s",
        datefmt="%H:%M:%S"
    )
    handler.setFormatter(dinh_dang)
    logger.addHandler(handler)


def thanh_toan(so_tien: float):
    logger.info(f"Bắt đầu xử lý thanh toán {so_tien:,.0f} VND...")
    
    if so_tien <= 0:
        logger.error(f"Thanh toán thất bại: Số tiền {so_tien} không hợp lệ!")
        return
        
    if so_tien >= 50_000_000:
        logger.warning("CẢNH BÁO: Giao dịch số tiền lớn, cần xác thực 2 bước qua OTP!")
        
    logger.info("Giao dịch đã được ghi nhận thành công vào sổ cái.")


# --- INPUT ---
print("--- INPUT ---: Thực hiện 3 giao dịch kiểm thử:")

# --- OUTPUT ---
print("\n--- OUTPUT (LOG HỆ THỐNG) ---:")
thanh_toan(500_000)      # Giao dịch thường (INFO)
thanh_toan(-100_000)     # Giao dịch lỗi (ERROR)
thanh_toan(70_000_000)   # Giao dịch số tiền lớn (WARNING)
```

### Kết quả trên màn hình:
```text
--- INPUT ---: Thực hiện 3 giao dịch kiểm thử:

--- OUTPUT (LOG HỆ THỐNG) ---:
21:30:15 [INFO    ] Bắt đầu xử lý thanh toán 500,000 VND...
21:30:15 [INFO    ] Giao dịch đã được ghi nhận thành công vào sổ cái.
21:30:15 [INFO    ] Bắt đầu xử lý thanh toán -100,000 VND...
21:30:15 [ERROR   ] Thanh toán thất bại: Số tiền -100000 không hợp lệ!
21:30:15 [INFO    ] Bắt đầu xử lý thanh toán 70,000,000 VND...
21:30:15 [WARNING ] CẢNH BÁO: Giao dịch số tiền lớn, cần xác thực 2 bước qua OTP!
21:30:15 [INFO    ] Giao dịch đã được ghi nhận thành công vào sổ cái.
```

