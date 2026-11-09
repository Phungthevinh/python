# 📘 BÀI 02: KỶ NGUYÊN FREE-THREADED PYTHON (PEP 703 - BỎ KHÓA GIL)

---

## 💡 1. Khóa GIL Là Gì? (Viên Cảnh Sát Giao Thông Của Python Suốt 30 Năm)

Suốt hơn 30 năm lịch sử của Python (từ bản 1.0 đến bản 3.12), có một khái niệm luôn làm đau đầu các lập trình viên hiệu năng cao: **GIL (Global Interpreter Lock)**.
- **Hình ảnh dễ hiểu**: GIL giống như một **viên cảnh sát giao thông đứng ở ngã tư**. Dù chip máy tính của bạn có tới 16 hay 32 nhân CPU, viên cảnh sát này chỉ cho phép **đúng 1 luồng Python được thực thi tại một thời điểm**!
- Vì vậy, với các tác vụ nặng tính toán CPU, việc tạo nhiều luồng trong Python cũ **không hề giúp chương trình chạy nhanh hơn**!

---

## 🚀 2. Bước Ngoặt Lịch Sử: Free-Threaded Python (PEP 703)

Bắt đầu từ phiên bản Python 3.13 và hoàn thiện vững chắc trên **Python 3.14 và 3.15**:
- Python chính thức cung cấp chế độ **Free-Threaded (Không có khóa GIL)**!
- Lần đầu tiên, các luồng Python có thể **chạy song song thực sự trên tất cả các nhân của chip CPU**, giúp tốc độ xử lý dữ liệu và AI tăng vọt gấp nhiều lần!

---

## 🔍 3. Cách Kiểm Tra Xem Môi Trường Của Bạn Có Bật GIL Không

Trong Python 3.13+, bạn có thể dùng hàm `sys._is_gil_enabled()`:

```python
import sys

if hasattr(sys, "_is_gil_enabled"):
    trang_thai = sys._is_gil_enabled()
    print(f"Trạng thái khóa GIL: {trang_thai}")
```

---

## 📥📤 4. Ví Dụ Chạy Thử Hoàn Chỉnh

```python
# File: 02_free_threaded_python_no_gil.py
import sys
import time
from concurrent.futures import ThreadPoolExecutor

def kiem_tra_gil():
    if hasattr(sys, "_is_gil_enabled"):
        co_gil = sys._is_gil_enabled()
        return "BẬT (Standard GIL)" if co_gil else "TẮT (Free-threaded Python 🚀)"
    return "Môi trường cũ (GIL luôn bật)"


def tinh_tong_binh_phuong(n: int) -> int:
    return sum(i * i for i in range(n))


# --- INPUT ---
print("--- INPUT ---: Kiểm tra trạng thái runtime của Python")
trang_thai_gil = kiem_tra_gil()

# --- OUTPUT ---
print("\n--- OUTPUT ---:")
print(f"  * Phiên bản Python: {sys.version.split()[0]}")
print(f"  * Trạng thái GIL   : {trang_thai_gil}")

# Chạy thử 4 luồng tính toán
khoi_luong = [2_000_000] * 4
bat_dau = time.perf_counter()
with ThreadPoolExecutor(max_workers=4) as ex:
    list(ex.map(tinh_tong_binh_phuong, khoi_luong))
thoi_gian = time.perf_counter() - bat_dau

print(f"  ⏱️ Hoàn thành 4 khối tính toán trong: {thoi_gian:.3f} giây.")
```

### Kết quả trên màn hình:
```text
--- INPUT ---: Kiểm tra trạng thái runtime của Python

--- OUTPUT ---:
  * Phiên bản Python: 3.15.2
  * Trạng thái GIL   : BẬT (Standard GIL)
  ⏱️ Hoàn thành 4 khối tính toán trong: 0.280 giây.
```

