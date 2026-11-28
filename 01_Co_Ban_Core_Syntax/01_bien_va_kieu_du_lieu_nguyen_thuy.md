# 📘 BÀI 01: BIẾN VÀ CÁC KIỂU DỮ LIỆU NGUYÊN THỦY (CHO NGƯỜI MỚI HỌC)

---

## 💡 1. Biến Là Gì? (Hình Ảnh Chiếc Hộp Gắn Nhãn)

Hãy tưởng tượng trong phòng bạn có rất nhiều món đồ. Để không bị nhầm lẫn, bạn bỏ đồ vào một chiếc hộp và dán nhãn bên ngoài:
- Nhãn dán có tên là **`tuoi`**, bên trong hộp đựng số **`20`**.
- Nhãn dán có tên là **`ten`**, bên trong hộp đựng dòng chữ **`"An"`**.

Trong lập trình:
- **Biến (Variable)** chính là cái tên nhãn dán đó.
- Dấu bằng `=` mang ý nghĩa là **lệnh gán** (bỏ giá trị bên phải vào chiếc hộp có tên ở bên trái).

```python
# Cú pháp gán biến: tên_biến = giá_trị
tuoi = 20
ten = "Nguyễn Văn An"
```

### Kỹ thuật gán nhiều biến & Đảo giá trị (Swapping) đặc sản Python:
Python cho phép bạn gán nhiều biến cùng một lúc trên một dòng cực kỳ tiện lợi:
```python
# Gán nhiều biến cùng lúc
x, y, z = 1, 2, 3

# Gán cùng một giá trị cho nhiều biến
a = b = c = 0

# Đảo giá trị 2 biến cực nhanh mà KHÔNG CẦN biến tạm (temp):
x, y = y, x  # x nhận giá trị cũ của y, y nhận giá trị cũ của x!
```

---

## 🧩 2. Các Kiểu Dữ Liệu Nguyên Thủy Cơ Bản Nhất

Trong Python, máy tính phân loại dữ liệu thành các nhóm chính mà bạn sẽ gặp mỗi ngày:

| Kiểu dữ liệu | Tên gọi Python | Ý nghĩa đời thực | Ví dụ minh họa |
| :--- | :---: | :--- | :--- |
| **Số nguyên** | `int` (Integer) | Số đếm không có phần thập phân | `1`, `42`, `-10`, `1_000_000` *(dấu `_` giúp dễ đọc số lớn)* |
| **Số thực** | `float` (Floating-point) | Số có dấu chấm thập phân | `3.14`, `0.5`, `-9.99` |
| **Chuỗi chữ** | `str` (String) | Các đoạn văn bản, đặt trong nháy `""` hoặc `''` | `"Xin chào"`, `"Python 3.15"` |
| **Đúng / Sai** | `bool` (Boolean) | Chỉ có 2 trạng thái: Đúng hoặc Sai | `True` (Đúng) hoặc `False` (Sai) |
| **Rỗng / Không có gì** | `NoneType` | Đại diện cho giá trị trống rỗng, chưa có | `None` |

---

## ⚖️ 3. Chân Trị: Khái Niệm Truthy Và Falsy Trong Python

Trong Python, mọi giá trị đều có thể được tự động chuyển đổi sang kiểu Đúng/Sai (`bool`) khi đứng trong câu lệnh điều kiện:

### Những giá trị được coi là SAI (Falsy):
1. Số `0`, `0.0`
2. Chuỗi rỗng `""`
3. Giá trị `None`
4. Bộ sưu tập rỗng: danh sách rỗng `[]`, bộ rỗng `()`, từ điển rỗng `{}`, tập hợp rỗng `set()`
5. Giá trị logic `False`

### Những giá trị được coi là ĐÚNG (Truthy):
Tất cả các giá trị còn lại (số khác 0 như `1`, `-5`, chuỗi có chữ `"Python"`, danh sách có phần tử `[1, 2]`) đều là `True`.

```python
# Kiểm tra bằng hàm bool():
print(bool(0))       # False
print(bool(""))      # False
print(bool(None))    # False
print(bool("Hello")) # True
print(bool(42))      # True
```

---

## 🔄 4. Ép Kiểu (Type Casting) & Kiểm Tra Kiểu Dữ Liệu

### Ép kiểu qua lại giữa các kiểu:
Đôi khi bạn nhận được dữ liệu dạng chữ nhưng lại muốn tính toán số học, bạn cần **ép kiểu**:
- `int("123")` ➔ Chuyển dòng chữ `"123"` thành số nguyên `123`.
- `float("3.14")` ➔ Chuyển dòng chữ `"3.14"` thành số thực `3.14`.
- `str(100)` ➔ Chuyển con số `100` thành dòng chữ `"100"`.
- `int(9.99)` ➔ Chuyển sang số nguyên `9` (chặt bỏ phần thập phân).

### Kiểm tra kiểu: `type()` vs `isinstance()`
- `type(x)`: Trả về kiểu dữ liệu chính xác của `x`.
- `isinstance(x, kieu)`: Kiểm tra xem `x` có thuộc kiểu `kieu` hay không (Khuyên dùng trong thực tế):
```python
diem = 8.5
print(type(diem))                  # <class 'float'>
print(isinstance(diem, float))     # True
print(isinstance(diem, (int, float))) # True (có thể kiểm tra nhiều kiểu cùng lúc)
```

---

## 📥📤 5. Ví Dụ Thực Hành Minh Họa Chi Tiết

Hãy cùng xem đoạn code hoàn chỉnh sau:

```python
# File: 01_bien_va_kieu_du_lieu_nguyen_thuy.py

# --- INPUT (KHỞI TẠO CÁC BIẾN) ---
ten_san_pham = "Bàn phím cơ không dây"   # Kiểu str
so_luong = 2                            # Kiểu int
don_gia = 750.50                        # Kiểu float (750.5 nghìn đồng)
con_hang = True                         # Kiểu bool
so_tien_tiet_kiem = 1_500_000           # Dấu _ giúp người đọc dễ nhìn tiền triệu

print("--- INPUT (DỮ LIỆU ĐẦU VÀO) ---")
print(f"Sản phẩm : {ten_san_pham}")
print(f"Số lượng : {so_luong} chiếc")
print(f"Đơn giá  : {don_gia} k")
print(f"Còn hàng : {con_hang}")
print(f"Tiết kiệm: {so_tien_tiet_kiem:,} VND")

# --- XỬ LÝ TÍNH TOÁN ---
thanh_tien = so_luong * don_gia

# Đổi chỗ 2 biến mẫu
a, b = 10, 20
a, b = b, a

# --- OUTPUT (KẾT QUẢ ĐẦU RA) ---
print("\n--- OUTPUT (KẾT QUẢ XUẤT RA) ---")
print(f"Tổng hóa đơn: {thanh_tien} nghìn VND")
print(f"Kiểu dữ liệu của 'thanh_tien': {type(thanh_tien).__name__}")
print(f"Sau khi hoán đổi a và b: a = {a}, b = {b}")
```

### Kết quả hiển thị khi chạy:
```text
--- INPUT (DỮ LIỆU ĐẦU VÀO) ---
Sản phẩm : Bàn phím cơ không dây
Số lượng : 2 chiếc
Đơn giá  : 750.5 k
Còn hàng : True
Tiết kiệm: 1,500,000 VND

--- OUTPUT (KẾT QUẢ XUẤT RA) ---
Tổng hóa đơn: 1501.0 nghìn VND
Kiểu dữ liệu của 'thanh_tien': float
Sau khi hoán đổi a và b: a = 20, b = 10
```

---

## ⚠️ 6. Các Lỗi Người Mới Hay Mắc Phải

> [!CAUTION]
> **Lỗi 1: Đặt tên biến sai quy tắc**
> - ❌ `1so = 10` (Tên biến **không được** bắt đầu bằng chữ số).
> - ❌ `ten nguoi = "An"` (Tên biến **không được** chứa khoảng trắng).
> - ❌ `class = 5` (Không được trùng với từ khóa hệ thống của Python như `class`, `def`, `if`, `for`).
> - ✅ `so_1 = 10`, `ten_nguoi = "An"` (**Quy tắc chuẩn Python PEP 8**: dùng chữ thường, ngăn cách bằng dấu gạch dưới `_` dạng snake_case).

> [!WARNING]
> **Lỗi 2: Nhầm lẫn giữa dấu gán `=` và dấu so sánh `==`**
> - `a = 5`: Là lệnh gán (bỏ số 5 vào biến a).
> - `a == 5`: Là câu hỏi so sánh (biến a có đang bằng 5 không?).

> [!NOTE]
> **Lỗi 3: Ép kiểu chuỗi số thập phân trực tiếp sang số nguyên**
> ```python
> x = int("3.14")  # ❌ Bắn lỗi ValueError!
> # int() chỉ nhận chuỗi toàn chữ số. Nếu chuỗi có dấu chấm, phải ép sang float trước:
> x = int(float("3.14"))  # ✅ Kết quả x = 3
> ```

---

## 📝 7. Bài Tập Nhỏ Cho Bạn

### Đề bài:
1. Hãy tạo 3 biến:
   - `ho_ten = "Tên của bạn"`
   - `chieu_cao_cm = 175`
   - `can_nang_kg = 68.5`
2. Đổi chiều cao sang đơn vị mét (`chieu_cao_m = chieu_cao_cm / 100`).
3. Tính chỉ số khối cơ thể BMI theo công thức: `bmi = can_nang_kg / (chieu_cao_m ** 2)`.
4. In ra thông báo: `"Bạn [tên] cao [x] m, nặng [y] kg -> Chỉ số BMI: [bmi (làm tròn 2 chữ số thập phân)]"`.

<details>
<summary>👉 Xem lời giải mẫu</summary>

```python
ho_ten = "Minh Anh"
chieu_cao_cm = 175
can_nang_kg = 68.5

# Đổi cm sang m
chieu_cao_m = chieu_cao_cm / 100

# Tính BMI
bmi = can_nang_kg / (chieu_cao_m ** 2)

print("--- INPUT ---")
print(f"Họ tên: {ho_ten}, Chiều cao: {chieu_cao_cm} cm, Cân nặng: {can_nang_kg} kg")

print("\n--- OUTPUT ---")
print(f"Bạn {ho_ten} cao {chieu_cao_m} m, nặng {can_nang_kg} kg -> Chỉ số BMI: {bmi:.2f}")
```

**Output hiển thị:**
```text
--- INPUT ---
Họ tên: Minh Anh, Chiều cao: 175 cm, Cân nặng: 68.5 kg

--- OUTPUT ---
Bạn Minh Anh cao 1.75 m, nặng 68.5 kg -> Chỉ số BMI: 22.37
```
</details>
