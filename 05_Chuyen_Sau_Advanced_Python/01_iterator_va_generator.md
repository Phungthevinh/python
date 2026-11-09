# 📘 BÀI 01: ITERATOR VÀ GENERATOR (XỬ LÝ DỮ LIỆU KHỦNG VỚI BỘ NHỚ SIÊU TIẾT KIỆM)

---

## 💡 1. Bài Toán Thực Tế: Xử Lý 1 Tỷ Dòng Dữ Liệu Trên Laptop 8GB RAM

Giả sử bạn có một file log dữ liệu nặng **20 GB**, hoặc một danh sách gồm **100 triệu phần tử**:
- Nếu bạn dùng `List`: Python sẽ cố nạp toàn bộ 100 triệu phần tử đó vào thanh RAM. Máy tính của bạn sẽ lập tức bị đơ cứng và báo lỗi **`MemoryError: Out of memory`**!
- **Giải pháp thần kỳ: Generator & từ khóa `yield`!**
  - Thay vì múc cả một thùng nước to đùng đổ vào RAM (List), Generator hoạt động giống như một **chiếc vòi nước chảy từng giọt**.
  - Khi nào bạn cần số tiếp theo, vòi nước mới nhỏ ra đúng 1 giọt. Xử lý xong giọt đó, máy tính vứt đi rồi mới lấy giọt tiếp theo!
  - Bộ nhớ RAM tiêu thụ luôn luôn là **gần bằng 0 (O(1))** dù bạn có xử lý 100 tỷ phần tử đi chăng nữa!

---

## 💧 2. Từ Khóa `yield` Khác Gì Với `return`?

- **`return`**: Trả về kết quả một lần duy nhất rồi hàm **chết luôn** (kết thúc hoàn toàn).
- **`yield`**: Đưa ra một giá trị, sau đó **tạm dừng (Pause)** hàm lại, ghi nhớ vị trí con trỏ đang đứng. Lần sau khi được gọi tiếp, hàm sẽ **thức dậy và chạy tiếp từ vị trí vừa dừng**!

```python
# Hàm Generator sinh số:
def voi_nuoc_sinh_so(gioi_han: int):
    so = 1
    while so <= gioi_han:
        yield so       # Nhỏ ra số hiện tại và tạm dừng lại
        so += 1        # Lần sau thức dậy tăng số lên 1
```

---

## 📥📤 3. Ví Dụ Chạy Thử Hoàn Chỉnh: So Sánh Mức Tiêu Hao RAM

```python
# File: 01_iterator_va_generator.py
import sys

def tao_danh_sach_list(n: int) -> list[int]:
    """Tạo toàn bộ danh sách lưu vào RAM."""
    return [i for i in range(n)]

def tao_generator(n: int):
    """Sinh từng số một khi được yêu cầu (Lazy evaluation)."""
    for i in range(n):
        yield i


# --- INPUT ---
so_phan_tu = 1_000_000
print(f"--- INPUT ---: So sánh chi phí lưu trữ {so_phan_tu:,} số nguyên")

# --- XỬ LÝ ĐO ĐẠC RAM ---
du_lieu_list = tao_danh_sach_list(so_phan_tu)
du_lieu_gen = tao_generator(so_phan_tu)

ram_list = sys.getsizeof(du_lieu_list)
ram_gen = sys.getsizeof(du_lieu_gen)

# --- OUTPUT ---
print("\n--- OUTPUT ---:")
print(f"  * Danh sách List chiếm dụng : {ram_list:>10,} bytes (Nặng ~8 MB RAM)")
print(f"  * Generator chỉ chiếm dụng  : {ram_gen:>10,} bytes (Chỉ ~200 bytes)")
print("  => Generator nhẹ hơn hàng nghìn lần và không bao giờ làm tràn RAM!")
```

### Kết quả in ra màn hình:
```text
--- INPUT ---: So sánh chi phí lưu trữ 1,000,000 số nguyên

--- OUTPUT ---:
  * Danh sách List chiếm dụng :  8,448,728 bytes (Nặng ~8 MB RAM)
  * Generator chỉ chiếm dụng  :        208 bytes (Chỉ ~200 bytes)
  => Generator nhẹ hơn hàng nghìn lần và không bao giờ làm tràn RAM!
```

