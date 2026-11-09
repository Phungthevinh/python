# 📘 BÀI 02: TOÁN TỬ VÀ BIỂU THỨC - CƠ CHẾ BỘ NHỚ VÀ ĐÁNH GIÁ NGẮN MẠCH

---

## 🎯 Giới Thiệu Trọng Tâm Bài Học
Trong bài này, chúng ta sẽ đi sâu vào các cơ chế toán tử mà người mới học thường mắc bẫy:
1. **Toán tử số học và sự khác biệt giữa phép chia thực `/` và chia nguyên `//`**.
2. **So sánh liên hoàn (Chained Comparison) chuẩn toán học trong Python**.
3. **Cơ chế đánh giá ngắn mạch (Short-Circuit Evaluation) của `and` & `or`**.
4. **Bản chất bộ nhớ: Phân biệt `==` (So sánh giá trị) và `is` (So sánh địa chỉ RAM)**.
5. **Toán tử Walrus `:=` (Assignment Expression) và cách vận hành**.

---

## ➗ 1. Các Phép Toán Số Học: Phân Biệt Chia Thực `/` và Chia Sàn `//`

```python
x, y = 17, 5
```

| Phép toán | Ký hiệu | Ví dụ | Kết quả | Bản chất bên dưới |
| :--- | :---: | :---: | :---: | :--- |
| **Chia thực** | `/` | `17 / 5` | `3.4` | **Luôn luôn trả về số thực (float)**, ngay cả khi chia hết như `10 / 2 = 5.0`! |
| **Chia lấy nguyên (Floor div)** | `//` | `17 // 5` | `3` | Làm tròn xuống số nguyên sàn gần nhất (chặt bỏ phần thập phân). |
| **Chia lấy dư (Modulo)** | `%` | `17 % 5` | `2` | Lấy phần dư của phép chia: $17 = 5 \times 3 + 2$. |
| **Lũy thừa (Mũ)** | `**` | `2 ** 4` | `16` | $2^4 = 2 \times 2 \times 2 \times 2 = 16$. |

---

## ⚖️ 2. So Sánh Liên Hoàn (Chained Comparisons) Trong Python

Trong hầu hết các ngôn ngữ lập trình khác (C, C++, Java), để kiểm tra xem điểm thi có nằm trong khoảng từ 0 đến 100 hay không, bạn phải viết:
```c
// C / Java: Bắt buộc phải dùng toán tử &&
if (diem >= 0 && diem <= 100)
```

Nhưng trong **Python**, bạn được viết tự nhiên như công thức toán học cấp 2:
```python
if 0 <= diem <= 100:
    print("Điểm số hợp lệ!")
```
Python sẽ tự động dịch biểu thức này thành: `(0 <= diem) and (diem <= 100)`.

---

## ⚡ 3. Cơ Chế Đánh Giá Ngắn Mạch (Short-Circuit Evaluation)

Khi Python kiểm tra các biểu thức có `and` hoặc `or`, nó sẽ **dừng tính toán ngay khi đã biết chắc kết quả**:

### 3.1. Đối với `or` (Chỉ cần 1 vế Đúng là cả cụm Đúng):
Nếu vế đầu tiên là `True`, Python sẽ **bỏ qua vế thứ hai hoàn toàn**!
```python
ten_nguoi_dung = ""  # Chuỗi rỗng được Python coi là Sai (Falsy)

# Ứng dụng gán giá trị mặc định kinh điển:
ten_hien_thi = ten_nguoi_dung or "Khách vô danh"
# Vì ten_nguoi_dung là Falsy -> Python nhảy sang lấy vế sau "Khách vô danh"!
print(ten_hien_thi)  # In ra: Khách vô danh
```

### 3.2. Đối với `and` (Chỉ cần 1 vế Sai là cả cụm Sai):
Nếu vế đầu tiên là `False`, Python **lập tức dừng lại**, không thèm chạy vế phía sau. Điều này giúp ngăn ngừa lỗi rất hiệu quả:
```python
danh_sach = []
# Nếu danh_sach rỗng, len(danh_sach) > 0 là False -> Vế sau danh_sach[0] không bao giờ bị gọi
# Nhờ vậy chương trình KHÔNG bị lỗi IndexError!
if len(danh_sach) > 0 and danh_sach[0] == 10:
    print("Có phần tử 10")
```

---

## 🔍 4. Bản Chất Bộ Nhớ: `==` Khác Gì Với `is`?

Đây là câu hỏi xuất hiện trong 90% các buổi phỏng vấn tuyển dụng Python:

- **Toán tử `==` (Equality)**: So sánh xem **NỘI DUNG (GIÁ TRỊ)** của hai biến có giống nhau không.
- **Toán tử `is` (Identity)**: So sánh xem **ĐỊA CHỈ VÙNG NHỚ (ID)** của hai biến có phải là cùng một vật thể duy nhất trong thanh RAM hay không.

```text
[Hình ảnh đời thực]
- Bạn A mua 1 chiếc iPhone 15 màu đen.
- Bạn B cũng mua 1 chiếc iPhone 15 màu đen.
-> a == b: TRUE  (Vì cùng là iPhone 15 màu đen, tính năng giống nhau).
-> a is b: FALSE (Vì đây là 2 chiếc điện thoại riêng biệt, cầm trên 2 tay khác nhau!).
```

```python
danh_sach_a = [1, 2, 3]
danh_sach_b = [1, 2, 3]

print(danh_sach_a == danh_sach_b)  # In ra: True (Nội dung bên trong đều là [1, 2, 3])
print(danh_sach_a is danh_sach_b)  # In ra: False (Nằm ở 2 ô nhớ RAM hoàn toàn khác nhau!)

print(id(danh_sach_a))  # Ví dụ địa chỉ: 1402394829104
print(id(danh_sach_b))  # Ví dụ địa chỉ: 1402394830256 (Khác nhau!)
```

> [!WARNING]
> **Quy tắc vàng khi so sánh với `None`:**  
> Luôn luôn dùng toán tử `is None` hoặc `is not None` thay vì `== None`.

---

## 🦭 5. Toán Tử Walrus `:=` (Assignment Expression - PEP 572)

Toán tử `:=` cho phép bạn **vừa gán giá trị vào biến vừa lấy giá trị đó để kiểm tra điều kiện ngay lập tức**:

```python
du_lieu = [10, 20, 30, 40, 50, 60]

# Thay vì viết:
# n = len(du_lieu)
# if n > 5:
#     print(f"Danh sách dài ({n} phần tử)")

# Ta viết gọn trong 1 dòng với Walrus :=
if (n := len(du_lieu)) > 5:
    print(f"Danh sách dài ({n} phần tử), hợp lệ để phân tích!")
```

---

## 📥📤 6. Mã Nguồn Mẫu Chạy Thử Hoàn Chỉnh

```python
# File: 02_toan_tu_va_bieu_thuc.py

def demo_toan_tu_so_hoc() -> None:
    print("\n--- 1. CÁC PHÉP TOÁN SỐ HỌC (ARITHMETIC OPERATORS) ---")
    x, y = 17, 5
    print("--- INPUT ---: x = 17, y = 5")
    print("--- OUTPUT ---:")
    print(f"  * Cộng       (x + y)  : {x + y}")
    print(f"  * Trừ        (x - y)  : {x - y}")
    print(f"  * Nhân       (x * y)  : {x * y}")
    print(f"  * Chia thực  (x / y)  : {x / y} (Trả về float)")
    print(f"  * Chia sàn   (x // y) : {x // y} (Lấy phần nguyên)")
    print(f"  * Chia dư    (x % y)  : {x % y} (Phần dư phép chia)")
    print(f"  * Lũy thừa   (x ** y) : {x ** y}")


def demo_logic_va_so_sanh() -> None:
    print("\n--- 2. SO SÁNH LIÊN HOÀN VÀ TOÁN TỬ LOGIC ---")
    diem_so = 85
    print(f"--- INPUT ---: diem_so = {diem_so}")
    print("--- OUTPUT ---:")
    # So sánh liên hoàn
    hop_le = 0 <= diem_so <= 100
    print(f"  * Kiểm tra 0 <= diem_so <= 100 : {hop_le}")

    # Đánh giá ngắn mạch
    ten = ""
    ten_hien_thi = ten or "Khách vô danh"
    print(f"  * Giá trị mặc định với 'or'    : '{ten_hien_thi}'")


def demo_toan_tu_walrus() -> None:
    print("\n--- 3. TOÁN TỬ WALRUS (:=) ---")
    danh_sach_so = [4, 8, 15, 16, 23, 42]
    print(f"--- INPUT ---: danh_sach_so = {danh_sach_so}")
    print("--- OUTPUT ---:")
    if (n := len(danh_sach_so)) > 5:
        print(f"  * Danh sách dài ({n} phần tử), hợp lệ để phân tích!")


def demo_dinh_danh_bo_nho() -> None:
    print("\n--- 4. PHÂN BIỆT == (GIÁ TRỊ) VÀ IS (VÙNG NHỚ) ---")
    ds_a = [1, 2, 3]
    ds_b = [1, 2, 3]
    print(f"--- INPUT ---: ds_a = {ds_a}, ds_b = {ds_b}")
    print("--- OUTPUT ---:")
    print(f"  * ds_a == ds_b (So sánh GIÁ TRỊ)    : {ds_a == ds_b}")
    print(f"  * ds_a is ds_b (So sánh ĐỊA CHỈ NHỚ): {ds_a is ds_b}")
    print(f"  * id(ds_a) = {id(ds_a)} | id(ds_b) = {id(ds_b)}")


if __name__ == "__main__":
    print("=" * 70)
    print("📘 DEMO BÀI 02: TOÁN TỬ VÀ BIỂU THỨC TRONG PYTHON")
    print("=" * 70)
    demo_toan_tu_so_hoc()
    demo_logic_va_so_sanh()
    demo_toan_tu_walrus()
    demo_dinh_danh_bo_nho()
    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)
```
