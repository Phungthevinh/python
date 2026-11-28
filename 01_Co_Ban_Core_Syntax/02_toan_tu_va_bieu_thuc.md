# 📘 BÀI 02: TOÁN TỬ VÀ BIỂU THỨC - CƠ CHẾ BỘ NHỚ VÀ ĐÁNH GIÁ NGẮN MẠCH

---

## 💡 1. Khái Niệm Này Là Gì & Tại Sao Cần Nắm Vững?

### Ẩn dụ đời thực: Chiếc bàn phím máy tính bỏ túi & Cầu chì tự ngắt
- **Toán tử (Operators)**: Giống như các phím bấm `+`, `-`, `x`, `÷` trên bàn phím máy tính bỏ túi. Chúng là các ký hiệu hướng dẫn máy tính thực hiện các phép biến đổi dữ liệu.
- **Biểu thức (Expressions)**: Là sự kết hợp giữa các biến và toán tử để tạo ra một giá trị mới (ví dụ: `tong_tien = don_gia * so_luong - giam_gia`).
- **Đánh giá ngắn mạch (Short-circuit)**: Giống như chiếc **cầu chì tự ngắt điện trong nhà**. Nếu phát hiện sự cố nguy hiểm ở vế đầu tiên (như chia cho 0 hay danh sách rỗng), hệ thống lập tức ngắt cầu dao để bảo vệ chương trình không bị sập!

Trong bài này, chúng ta sẽ làm chủ:
1. Toán tử số học và sự khác biệt giữa phép chia thực `/` và chia nguyên `//`.
2. So sánh liên hoàn (Chained Comparison) tự nhiên như toán học.
3. Cơ chế đánh giá ngắn mạch (Short-Circuit Evaluation) của `and` & `or`.
4. Bản chất bộ nhớ: Phân biệt `==` (giá trị) và `is` (địa chỉ RAM).
5. Toán tử Walrus `:=` (Assignment Expression) hiện đại.

---

## ➗ 2. Bảng Cú Pháp Các Loại Toán Tử Trong Python

### 2.1. Các phép toán số học:
```python
x, y = 17, 5
```

| Phép toán | Ký hiệu | Ví dụ | Kết quả | Bản chất bên dưới |
| :--- | :---: | :---: | :---: | :--- |
| **Cộng** | `+` | `17 + 5` | `22` | Cộng hai số (với chuỗi/list là ghép nối). |
| **Trừ** | `-` | `17 - 5` | `12` | Hiệu hai số. |
| **Nhân** | `*` | `17 * 5` | `85` | Tích hai số (với chuỗi/list là lặp lại). |
| **Chia thực** | `/` | `17 / 5` | `3.4` | **Luôn luôn trả về số thực (float)**, ngay cả khi chia hết như `10 / 2 = 5.0`! |
| **Chia lấy nguyên (Floor div)** | `//` | `17 // 5` | `3` | Làm tròn xuống số nguyên sàn gần nhất (chặt bỏ phần thập phân). |
| **Chia lấy dư (Modulo)** | `%` | `17 % 5` | `2` | Lấy phần dư của phép chia: `17 = 5 * 3 + 2`. |
| **Lũy thừa (Mũ)** | `**` | `2 ** 4` | `16` | `2^4 = 2 * 2 * 2 * 2 = 16`. |

### 2.2. Toán tử So sánh (`==`, `!=`, `>`, `<`, `>=`, `<=`) & So sánh liên hoàn:

Các toán tử so sánh luôn trả về giá trị kiểu `bool` (`True` hoặc `False`):

| Phép so sánh | Ký hiệu | Ví dụ (`x = 17, y = 5`) | Kết quả | Ý nghĩa |
| :--- | :---: | :---: | :---: | :--- |
| **Bằng nhau** | `==` | `x == y` | `False` | Kiểm tra hai **giá trị** có bằng nhau không (khác với `=` là phép gán) |
| **Khác nhau** | `!=` | `x != y` | `True` | Kiểm tra hai **giá trị** có **không bằng nhau** (khác nhau) không |
| **Lớn hơn** | `>` | `x > y` | `True` | Vế trái lớn hơn vế phải |
| **Nhỏ hơn** | `<` | `x < y` | `False` | Vế trái nhỏ hơn vế phải |
| **Lớn hơn hoặc bằng** | `>=` | `x >= 17` | `True` | Vế trái lớn hơn hoặc bằng vế phải |
| **Nhỏ hơn hoặc bằng** | `<=` | `y <= 5` | `True` | Vế trái nhỏ hơn hoặc bằng vế phải |

#### So sánh liên hoàn (Chained Comparisons):
Trong Python, bạn được viết điều kiện kép tự nhiên như công thức toán học cấp 2:
```python
# Thay vì viết: if diem >= 0 and diem <= 100:
if 0 <= diem <= 100:
    print("Điểm số hợp lệ!")
```

### 2.3. Toán tử Logic (`and`, `or`, `not`) & Cơ chế đánh giá ngắn mạch (Short-Circuit):

| Toán tử | Ý nghĩa | Quy tắc hoạt động | Ví dụ | Kết quả |
| :--- | :--- | :--- | :--- | :---: |
| **`and`** (Và) | Đúng khi **TẤT CẢ** đều đúng | Trả về toán hạng **Falsy đầu tiên**, hoặc toán hạng cuối nếu tất cả đều Truthy | `True and False`<br>`"Admin" and "OK"` | `False`<br>`"OK"` |
| **`or`** (Hoặc) | Đúng khi **ÍT NHẤT 1** cái đúng | Trả về toán hạng **Truthy đầu tiên**, hoặc toán hạng cuối nếu tất cả đều Falsy | `True or False`<br>`"" or "Mặc định"` | `True`<br>`"Mặc định"` |
| **`not`** (Phủ định) | Đảo ngược chân trị | **Luôn trả về `bool`** (`True` hoặc `False`) | `not True`<br>`not ""` | `False`<br>`True` |

#### Cơ chế đánh giá ngắn mạch (Short-Circuit Evaluation):
- **`or`**: Nếu vế thứ nhất là Truthy (`True`), Python **bỏ qua vế thứ hai** và trả về giá trị của vế đầu ngay lập tức (thường dùng để gán giá trị mặc định):
  ```python
  ten_hien_thi = ten_nguoi_dung or "Khách vô danh"
  ```
- **`and`**: Nếu vế thứ nhất là Falsy (`False`), Python **lập tức dừng lại**, không chạy vế thứ hai. Giúp tránh lỗi truy cập phần tử mảng rỗng hoặc chia cho 0:
  ```python
  if len(danh_sach) > 0 and danh_sach[0] == 10:
      print("Có phần tử 10")
  ```
- **Gộp nhiều điều kiện gọn gàng với `all()` và `any()`**:
  ```python
  # Thay vì viết: if dk1 and dk2 and dk3:
  if all([tuoi >= 18, co_bang_lai, not da_uong_ruou]):
      print("Được phép lái xe!")

  # Thay vì viết: if la_admin or la_mod or la_chu_so_huu:
  if any([la_admin, la_mod, la_chu_so_huu]):
      print("Có quyền chỉnh sửa!")
  ```

### 2.4. Phân biệt `==` / `!=` (Equality) vs `is` / `is not` (Identity):
- `==` và `!=`: So sánh xem **NỘI DUNG (GIÁ TRỊ)** của hai biến có bằng nhau / khác nhau không.
- `is` và `is not`: So sánh xem **ĐỊA CHỈ VÙNG NHỚ (ID)** của hai biến có trỏ chung vào cùng một đối tượng trong RAM không.
> [!IMPORTANT]
> Luôn luôn dùng `is None` hoặc `is not None` thay vì `== None` hay `!= None`.

### 2.5. Toán tử Thành viên (`in`, `not in` - Membership Operators):
Dùng để kiểm tra xem một giá trị (hoặc chuỗi con) có tồn tại bên trong một chuỗi, danh sách, tập hợp hay từ điển hay không. Kết quả luôn trả về `bool` (`True` hoặc `False`).

| Toán tử | Ý nghĩa | Ví dụ | Kết quả |
| :--- | :--- | :--- | :---: |
| **`in`** | Có nằm trong | `"táo" in ["cam", "táo", "xoài"]`<br>`"Py" in "Python"` | `True`<br>`True` |
| **`not in`** | Không nằm trong | `"ổi" not in ["cam", "táo", "xoài"]`<br>`"Java" not in "Python"` | `True`<br>`True` |

**Lưu ý quan trọng khi dùng `in`:**
- Với **`dict`** (từ điển), `in` **chỉ kiểm tra theo khóa (`key`)**, không kiểm tra giá trị (`value`):
  ```python
  user = {"ten": "An", "tuoi": 20}
  "ten" in user   # True (vì "ten" là key)
  "An" in user    # False (vì "An" là value, muốn kiểm tra value dùng: "An" in user.values())
  ```
- **Mẹo thay thế `or` dài dòng**: Thay vì viết `if vai_tro == "admin" or vai_tro == "mod":`, hãy viết gọn là `if vai_tro in ("admin", "mod"):`.
- **Hiệu năng**: Kiểm tra `in` trên `set` hoặc `dict` nhanh tức thì ($O(1)$), còn trên `list` hoặc `tuple` Python phải duyệt từng phần tử ($O(n)$).

### 2.6. Toán tử Walrus `:=` (Assignment Expression - PEP 572):
Vừa gán giá trị vào biến vừa sử dụng giá trị đó trong biểu thức kiểm tra điều kiện ngay lập tức:
```python
if (n := len(danh_sach_so)) > 5:
    print(f"Danh sách dài ({n} phần tử), hợp lệ để phân tích!")
```

---

## 📥📤 3. Ví Dụ Thực Tế Kèm Input & Output Chi Tiết

Mã nguồn hoàn chỉnh nằm trong file `02_toan_tu_va_bieu_thuc.py`.

```python
# File: 02_toan_tu_va_bieu_thuc.py

# --- INPUT ---
x, y = 17, 5
diem_so = 85
danh_sach_so = [4, 8, 15, 16, 23, 42]
ds_a = [1, 2, 3]
ds_b = [1, 2, 3]

print("--- INPUT ---")
print(f"x = {x}, y = {y}, diem_so = {diem_so}")
print(f"ds_a = {ds_a}, ds_b = {ds_b}")

# --- XỬ LÝ VÀ OUTPUT ---
print("\n--- OUTPUT ---")
print(f"Chia thực  (17 / 5)  : {x / y}")
print(f"Chia nguyên(17 // 5) : {x // y}")
print(f"Chia dư    (17 % 5)  : {x % y}")
print(f"Kiểm tra 0 <= {diem_so} <= 100 : {0 <= diem_so <= 100}")

if (n := len(danh_sach_so)) > 5:
    print(f"Danh sách có {n} phần tử (lớn hơn 5).")

print(f"ds_a == ds_b (So sánh GIÁ TRỊ)    : {ds_a == ds_b}")
print(f"ds_a is ds_b (So sánh ĐỊA CHỈ NHỚ): {ds_a is ds_b}")
```

### Kết quả hiển thị:
```text
--- INPUT ---
x = 17, y = 5, diem_so = 85
ds_a = [1, 2, 3], ds_b = [1, 2, 3]

--- OUTPUT ---
Chia thực  (17 / 5)  : 3.4
Chia nguyên(17 // 5) : 3
Chia dư    (17 % 5)  : 2
Kiểm tra 0 <= 85 <= 100 : True
Danh sách có 6 phần tử (lớn hơn 5).
ds_a == ds_b (So sánh GIÁ TRỊ)    : True
ds_a is ds_b (So sánh ĐỊA CHỈ NHỚ): False
```

---

## ⚠️ 4. Cạm Bẫy & Lỗi Sai Người Mới Hay Mắc Phải

> [!CAUTION]
> **Cạm bẫy 1: Chia cho số 0 (ZeroDivisionError)**
> Bất kỳ phép chia nào cho số 0 (`/`, `//`, `%`) đều khiến chương trình sập ngay lập tức:
> ```python
> ket_qua = 10 / 0  # ❌ ZeroDivisionError: division by zero
> ```
> **Cách sửa:** Luôn kiểm tra số chia khác 0 trước khi thực hiện phép tính.

> [!WARNING]
> **Cạm bẫy 2: Thứ tự ưu tiên của toán tử (PEMDAS)**
> - Thứ tự thực thi chuẩn: Ngoặc tròn `()` ➔ Lũy thừa `**` ➔ Nhân/Chia `*`, `/`, `//`, `%` ➔ Cộng/Trừ `+`, `-` ➔ So sánh ➔ `not` ➔ `and` ➔ `or`.
> - Nếu viết `10 + 5 * 2`, kết quả là `20` chứ không phải `30`!  
> **Quy tắc vàng:** Khi không chắc chắn về độ ưu tiên, hãy luôn bọc biểu thức trong dấu ngoặc tròn `(10 + 5) * 2`.

> [!NOTE]
> **Cạm bẫy 3: Toán tử `and` và `or` trả về chính giá trị của toán hạng, không chỉ trả về True/False!**
> ```python
> x = "Python" or "Java"   # x nhận giá trị "Python" (vì "Python" là Truthy)
> y = "" or "Mặc định"     # y nhận giá trị "Mặc định" (vì "" là Falsy)
> z = "Admin" and "OK"     # z nhận giá trị "OK" (vì cả 2 đều Truthy)
> ```

> [!WARNING]
> **Cạm bẫy 4: Nhầm lẫn `if x == "A" or "B":` và nhầm `and`/`or` với `&`/`|`**
> - **Lỗi kinh điển**: Viết `if vai_tro == "admin" or "mod":` sẽ **LUÔN ĐÚNG**! Vì Python hiểu là `(vai_tro == "admin") or ("mod")`, mà `"mod"` là chuỗi khác rỗng (Truthy).
>   - **Cách sửa đúng**: `if vai_tro == "admin" or vai_tro == "mod":` hoặc gọn hơn `if vai_tro in ("admin", "mod"):`.
> - **Phân biệt `and`/`or` với `&`/`|`**: `and`, `or`, `not` là toán tử **logic** (kiểm tra điều kiện, có ngắn mạch). Còn `&`, `|` là toán tử **bitwise** (thao tác từng bit nhị phân hoặc phép giao/hợp trên `set`). Không dùng `&`/`|` thay cho `and`/`or` trong câu lệnh `if` thông thường!

---

## 📝 5. Bài Tập Thực Hành Tự Luyện

### Đề bài:
1. Cho số giây nguyên dương: `tong_so_giay = 3725`.
2. Hãy dùng các toán tử số học (`//`, `%`) để chuyển đổi số giây trên thành định dạng: `[giờ] giờ [phút] phút [giây] giây`.
3. Kiểm tra xem số giờ tính được có nằm trong khoảng từ `0` đến `24` không bằng phép so sánh liên hoàn.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
tong_so_giay = 3725

# 1 giờ có 3600 giây
gio = tong_so_giay // 3600
so_giay_con_lai = tong_so_giay % 3600

# 1 phút có 60 giây
phut = so_giay_con_lai // 60
giay = so_giay_con_lai % 60

print("--- INPUT ---")
print(f"Tổng số giây: {tong_so_giay}")

print("\n--- OUTPUT ---")
print(f"{gio} giờ {phut} phút {giay} giây")

# Kiểm tra so sánh liên hoàn
hop_le = 0 <= gio < 24
print(f"Số giờ hợp lệ trong ngày: {hop_le}")
```

**Output hiển thị:**
```text
--- INPUT ---
Tổng số giây: 3725

--- OUTPUT ---
1 giờ 2 phút 5 giây
Số giờ hợp lệ trong ngày: True
```
</details>
