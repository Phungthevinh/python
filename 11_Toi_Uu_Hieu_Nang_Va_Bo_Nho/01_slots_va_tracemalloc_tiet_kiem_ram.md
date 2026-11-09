# 📘 BÀI 01: TỐI ƯU HÓA BỘ NHỚ RAM VỚI `__slots__` VÀ `tracemalloc`

---

## 💡 1. Bí Mật Đằng Sau Các Đối Tượng Python: `__dict__`

Mặc định trong Python, mỗi khi bạn tạo ra một đối tượng từ Class:
```python
class NguoiDung:
    def __init__(self, ten, tuoi):
        self.ten = ten
        self.tuoi = tuoi
```
Python sẽ **bí mật tạo một Dictionary nội bộ (`__dict__`)** bên trong mỗi đối tượng để bạn có thể tùy tiện thêm bớt thuộc tính bất cứ lúc nào.  
- Dictionary rất linh hoạt, nhưng nó **cực kỳ tốn RAM**!
- Nếu bạn tạo 1 đối tượng, không sao cả. Nhưng nếu bạn tạo **1,000,000 đối tượng**, ứng dụng của bạn sẽ ngốn hàng Gigabyte RAM một cách vô ích!

---

## 🚀 2. Phép Màu Tiết Kiệm 60% RAM: `__slots__`

Nếu bạn biết chắc rằng đối tượng của mình chỉ có đúng các thuộc tính cố định (`ten`, `tuoi`), hãy khai báo **`__slots__`**:
```python
class NguoiDungToiUu:
    __slots__ = ("ten", "tuoi")  # Cố định thuộc tính, loại bỏ hoàn toàn __dict__!

    def __init__(self, ten, tuoi):
        self.ten = ten
        self.tuoi = tuoi
```
Chỉ đúng 1 dòng khai báo `__slots__`, đối tượng của bạn sẽ:
1. **Giảm 50% - 70% dung lượng RAM**!
2. Tốc độ đọc ghi thuộc tính nhanh hơn 20%!

---

## 📸 3. Thư Viện Chụp Ảnh Bộ Nhớ: `tracemalloc`

Python có sẵn thư viện **`tracemalloc`** giúp bạn:
- Bật máy ảnh chụp lại dung lượng RAM đang dùng (`tracemalloc.start()`).
- Đo chính xác xem dòng code nào đang ngốn bao nhiêu Megabyte RAM.
- Phát hiện rò rỉ bộ nhớ (Memory Leak) một cách dễ dàng.

---

## 📥📤 4. Ví Dụ Chạy Thử Hoàn Chỉnh

```python
# File: 01_slots_va_tracemalloc_tiet_kiem_ram.py
import tracemalloc

class Thuong:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class ToiUu:
    __slots__ = ("x", "y")
    def __init__(self, x, y):
        self.x = x
        self.y = y

# --- INPUT ---
so_luong = 50_000
print(f"--- INPUT ---: Khởi tạo {so_luong:,} đối tượng")

# --- OUTPUT ---
print("\n--- OUTPUT ---:")

# Đo lớp thường
tracemalloc.start()
ds_thuong = [Thuong(1, 2) for _ in range(so_luong)]
ram_thuong, _ = tracemalloc.get_traced_memory()
tracemalloc.stop()

# Đo lớp tối ưu
tracemalloc.start()
ds_toiuu = [ToiUu(1, 2) for _ in range(so_luong)]
ram_toiuu, _ = tracemalloc.get_traced_memory()
tracemalloc.stop()

print(f"  * Lớp thông thường tiêu tốn : {ram_thuong / 1024:.1f} KB RAM")
print(f"  * Lớp có __slots__ tiêu tốn  : {ram_toiuu / 1024:.1f} KB RAM")
tiet_kiem = (1 - ram_toiuu / ram_thuong) * 100
print(f"  🚀 Tiết kiệm được: {tiet_kiem:.1f}% RAM!")
```

### Kết quả trên màn hình:
```text
--- INPUT ---: Khởi tạo 50,000 đối tượng

--- OUTPUT ---:
  * Lớp thông thường tiêu tốn : 7234.5 KB RAM
  * Lớp có __slots__ tiêu tốn  : 2850.2 KB RAM
  🚀 Tiết kiệm được: 60.6% RAM!
```

