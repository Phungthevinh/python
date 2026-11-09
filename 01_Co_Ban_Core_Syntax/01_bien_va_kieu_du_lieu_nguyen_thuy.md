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

---

## 🧩 2. Các Kiểu Dữ Liệu Nguyên Thủy Cơ Bản Nhất

Trong Python, máy tính phân loại dữ liệu thành 4 nhóm chính mà bạn sẽ gặp mỗi ngày:

| Kiểu dữ liệu | Tên gọi Python | Ý nghĩa đời thực | Ví dụ minh họa |
| :--- | :---: | :--- | :--- |
| **Số nguyên** | `int` (Integer) | Số đếm không có phần thập phân | `1`, `42`, `-10`, `1000` |
| **Số thực** | `float` (Floating-point) | Số có dấu chấm thập phân | `3.14`, `0.5`, `-9.99` |
| **Chuỗi chữ** | `str` (String) | Các đoạn văn bản, đặt trong nháy `""` hoặc `''` | `"Xin chào"`, `"Python 3.15"` |
| **Đúng / Sai** | `bool` (Boolean) | Chỉ có 2 trạng thái: Đúng hoặc Sai | `True` (Đúng) hoặc `False` (Sai) |
| **Rỗng / Không có gì** | `NoneType` | Đại diện cho giá trị trống rỗng, chưa có | `None` |

---

## 🔄 3. Ép Kiểu (Type Casting) - Chuyển Đổi Qua Lại Giữa Các Kiểu

Đôi khi bạn nhận được dữ liệu dạng chữ nhưng lại muốn tính toán số học, bạn cần **ép kiểu**:
- `int("123")` ➔ Chuyển dòng chữ `"123"` thành số nguyên `123`.
- `float("3.14")` ➔ Chuyển dòng chữ `"3.14"` thành số thực `3.14`.
- `str(100)` ➔ Chuyển con số `100` thành dòng chữ `"100"`.

---

## 📥📤 4. Ví Dụ Thực Hành Minh Họa Chi Tiết

Hãy cùng xem đoạn code hoàn chỉnh sau:

```python
# File: 01_bien_va_kieu_du_lieu_nguyen_thuy.py

# --- INPUT (KHỞI TẠO CÁC BIẾN) ---
ten_san_pham = "Bàn phím cơ không dây"   # Kiểu str
so_luong = 2                            # Kiểu int
don_gia = 750.50                        # Kiểu float (750.5 nghìn đồng)
con_hang = True                         # Kiểu bool

print("--- INPUT (DỮ LIỆU ĐẦU VÀO) ---")
print(f"Sản phẩm : {ten_san_pham}")
print(f"Số lượng : {so_luong} chiếc")
print(f"Đơn giá  : {don_gia} k")
print(f"Còn hàng : {con_hang}")

# --- XỬ LÝ TÍNH TOÁN ---
thanh_tien = so_luong * don_gia

# --- OUTPUT (KẾT QUẢ ĐẦU RA) ---
print("\n--- OUTPUT (KẾT QUẢ XUẤT RA) ---")
print(f"Tổng hóa đơn: {thanh_tien} nghìn VND")
print(f"Kiểu dữ liệu của 'thanh_tien': {type(thanh_tien).__name__}")
```

### Kết quả hiển thị khi chạy:
```text
--- INPUT (DỮ LIỆU ĐẦU VÀO) ---
Sản phẩm : Bàn phím cơ không dây
Số lượng : 2 chiếc
Đơn giá  : 750.5 k
Còn hàng : True

--- OUTPUT (KẾT QUẢ XUẤT RA) ---
Tổng hóa đơn: 1501.0 nghìn VND
Kiểu dữ liệu của 'thanh_tien': float
```

---

## ⚠️ 5. Các Lỗi Người Mới Hay Mắc Phải

> [!CAUTION]
> **Lỗi 1: Đặt tên biến sai quy tắc**
> - ❌ `1so = 10` (Tên biến **không được** bắt đầu bằng chữ số).
> - ❌ `ten nguoi = "An"` (Tên biến **không được** chứa khoảng trắng).
> - ❌ `class = 5` (Không được trùng với từ khóa hệ thống của Python).
> - ✅ `so_1 = 10`, `ten_nguoi = "An"` (**Quy tắc chuẩn Python**: dùng chữ thường, ngăn cách bằng dấu gạch dưới `_`).

> [!WARNING]
> **Lỗi 2: Nhầm lẫn giữa dấu gán `=` và dấu so sánh `==`**
> - `a = 5`: Là lệnh gán (bỏ số 5 vào biến a).
> - `a == 5`: Là câu hỏi so sánh (biến a có đang bằng 5 không?).

---

## 📝 6. Bài Tập Nhỏ Cho Bạn

**Đề bài:** Hãy tạo 3 biến:
- `ho_ten = "Tên của bạn"`
- `chieu_cao_cm = 175`
- Hãy đổi chiều cao sang đơn vị mét (`chieu_cao_m`) và in ra màn hình thông báo: `"Bạn [tên] cao [x] mét."`

<details>
<summary>👉 Xem lời giải mẫu</summary>

```python
ho_ten = "Minh Anh"
chieu_cao_cm = 175

# Đổi cm sang m
chieu_cao_m = chieu_cao_cm / 100

print("--- INPUT ---")
print(f"Tên: {ho_ten}, Chiều cao: {chieu_cao_cm} cm")

print("--- OUTPUT ---")
print(f"Bạn {ho_ten} cao {chieu_cao_m} mét.")
```
</details>

