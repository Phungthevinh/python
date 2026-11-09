# 📘 BÀI 04: LẬP TRÌNH HÀM VỚI ITERTOOLS VÀ FUNCTOOLS

---

## 💡 1. Tại Sao Cần Module `functools` và `itertools`?

Trong lập trình, có những bài toán lặp đi lặp lại:
1. **Tính toán đệ quy quá chậm**: Cùng một phép tính bị tính lại hàng triệu lần. Decorator **`@functools.cache`** giải quyết bằng cách **lưu lại kết quả vào bộ nhớ đệm (Memoization)**, biến chương trình chạy mất 10 phút thành 1 mili-giây!
2. **Cố định trước tham số hàm**: Với **`functools.partial`**, bạn tạo ra một hàm mới chuyên biệt từ một hàm tổng quát.
3. **Phối hợp dữ liệu tổ hợp**: Ghép các danh sách, tạo tích Descartes với **`itertools`**.

---

## ⚡ 2. Phép Màu Của `@functools.cache`

Hãy xem bài toán tính số Fibonacci:
- Không có `@cache`: Tính `fib(40)` mất vài chục giây vì phải tính đi tính lại các nhánh con.
- Có `@cache`: Python nhớ kết quả của từng nhánh, tính `fib(100)` chỉ trong nháy mắt!

```python
import functools

@functools.cache
def fibonacci(n: int) -> int:
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
```

---

## 📥📤 3. Ví Dụ Chạy Thử Hoàn Chỉnh

```python
# File: 04_functional_programming_itertools_functools.py
import functools
import itertools

# 1. Cố định tham số với partial
def tinh_gia_sau_thue(gia: float, vat: float) -> float:
    return gia * (1 + vat)

# Tạo sẵn hàm tính thuế VAT 10%
tinh_vat_10 = functools.partial(tinh_gia_sau_thue, vat=0.10)

# 2. Tạo tích phối hợp với itertools.product
ao_sizes = ["S", "M", "L"]
mau_sac = ["Trắng", "Đen"]

# --- INPUT ---
don_hang_usd = 200.0
print("--- INPUT ---")
print(f"Giá sản phẩm gốc : ${don_hang_usd}")
print(f"Kích cỡ áo       : {ao_sizes}")
print(f"Màu sắc áo       : {mau_sac}")

# --- OUTPUT ---
print("\n--- OUTPUT ---")
print(f"Giá sau thuế 10% : ${tinh_vat_10(don_hang_usd):.2f}")

phoi_do = list(itertools.product(ao_sizes, mau_sac))
print(f"Tất cả {len(phoi_do)} phiên bản áo có thể chọn:")
for size, mau in phoi_do:
    print(f"  * Size {size} - Màu {mau}")
```

### Kết quả trên màn hình:
```text
--- INPUT ---
Giá sản phẩm gốc : $200.0
Kích cỡ áo       : ['S', 'M', 'L']
Màu sắc áo       : ['Trắng', 'Đen']

--- OUTPUT ---
Giá sau thuế 10% : $220.00
Tất cả 6 phiên bản áo có thể chọn:
  * Size S - Màu Trắng
  * Size S - Màu Đen
  * Size M - Màu Trắng
  * Size M - Màu Đen
  * Size L - Màu Trắng
  * Size L - Màu Đen
```

