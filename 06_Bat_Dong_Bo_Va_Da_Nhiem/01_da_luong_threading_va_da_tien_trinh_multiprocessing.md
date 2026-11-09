# 📘 BÀI 01: ĐA LUỒNG (THREADING) VÀ ĐA TIẾN TRÌNH (MULTIPROCESSING)

---

## 💡 1. Khái Niệm Đời Thực: Nhà Bếp Có 1 Đầu Bếp Hay 4 Đầu Bếp?

Để hiểu về Đa nhiệm, hãy tưởng tượng một căn bếp nhà hàng:
- **Tác vụ tuần tự (Synchronous)**: Một đầu bếp nấu món 1, đứng đợi thức ăn chín xong xuôi rồi mới bắt đầu nấu món 2. Rất mất thời gian!
- **Đa luồng (Threading - Đồng thời)**: Vẫn là **1 đầu bếp duy nhất**, nhưng trong lúc đặt nồi canh lên bếp đun (chờ nước sôi - tương tự việc chờ mạng tải dữ liệu), đầu bếp tranh thủ quay sang thái thịt, nhặt rau.
- **Đa tiến trình (Multiprocessing - Song song thực sự)**: Nhà hàng thuê hẳn **4 đầu bếp độc lập**, mỗi người một bếp riêng, làm việc đồng thời cùng một lúc!

---

## 🧭 2. Khi Nào Dùng Cái Nào?

1. **Tác vụ nghẽn I/O (I/O-Bound)**:
   - Các công việc phải chờ đợi: Tải file từ mạng, đọc ghi ổ cứng, gửi email.
   - ➔ **Dùng `ThreadPoolExecutor` (Đa luồng)**.
2. **Tác vụ nặng tính toán (CPU-Bound)**:
   - Xử lý ảnh, huấn luyện AI, tính toán số học triệu phép tính.
   - ➔ **Dùng `ProcessPoolExecutor` (Đa tiến trình)** để tận dụng tối đa tất cả các nhân của chip CPU!

---

## 🔒 3. Khóa Bảo Vệ (Lock) - Tránh Tranh Chấp Dữ Liệu (Race Condition)

Hãy tưởng tượng bạn và người nhà cùng cầm 2 thẻ ngân hàng rút tiền từ 1 tài khoản ở 2 cây ATM khác nhau đúng cùng 1 giây:
- Nếu không có **Khóa (`threading.Lock`)**, cả 2 giao dịch đều tưởng tài khoản còn tiền và cùng rút được!
- Khóa giúp đảm bảo: **Tại một thời điểm, chỉ có DUY NHẤT một luồng được phép truy cập và sửa đổi biến chung**.

---

## 📥📤 4. Ví Dụ Chạy Thử Hoàn Chỉnh

```python
# File: 01_da_luong_threading_va_da_tien_trinh_multiprocessing.py
import time
from concurrent.futures import ThreadPoolExecutor

def tai_trang_web(url_id: int) -> str:
    # Mô phỏng độ trễ mạng mất 0.2 giây
    time.sleep(0.2)
    return f"Đã tải xong dữ liệu trang #{url_id}!"


# --- INPUT ---
danh_sach_trang = [1, 2, 3, 4, 5]
print("--- INPUT ---: Cần tải 5 trang web khác nhau")

# --- OUTPUT ---
print("\n--- OUTPUT ---: Tải song song với ThreadPoolExecutor (max_workers=5)")
bat_dau = time.perf_counter()

with ThreadPoolExecutor(max_workers=5) as executor:
    ket_qua = list(executor.map(tai_trang_web, danh_sach_trang))

thoi_gian = time.perf_counter() - bat_dau

for thong_bao in ket_qua:
    print(f"  * {thong_bao}")

print(f"\n⏱️ Tổng thời gian: {thoi_gian:.3f} giây (thay vì 1.0 giây nếu tải lần lượt từng trang)!")
```

### Kết quả trên màn hình:
```text
--- INPUT ---: Cần tải 5 trang web khác nhau

--- OUTPUT ---: Tải song song với ThreadPoolExecutor (max_workers=5)
  * Đã tải xong dữ liệu trang #1!
  * Đã tải xong dữ liệu trang #2!
  * Đã tải xong dữ liệu trang #3!
  * Đã tải xong dữ liệu trang #4!
  * Đã tải xong dữ liệu trang #5!

⏱️ Tổng thời gian: 0.215 giây (thay vì 1.0 giây nếu tải lần lượt từng trang)!
```

